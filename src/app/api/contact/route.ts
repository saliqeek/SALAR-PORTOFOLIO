/**
 * POST /api/contact
 * Hardened contact endpoint.
 *
 * Defence in depth:
 *   1. Origin check           — blocks cross-site form posts
 *   2. Zod schema validation  — rejects malformed / oversized payloads
 *   3. Honeypot               — silently absorbs naive bots
 *   4. Timing check           — sub-2s submissions are scripted
 *   5. Rate limit             — 3 requests / 10 min / IP (DB-backed, serverless-safe)
 *   6. Heuristic spam score   — link count, caps ratio, keyword hits
 *   7. IP hashing             — we never persist a raw IP (GDPR)
 *   8. Generic error replies  — no internal detail leaks to the client
 */
import { NextRequest, NextResponse } from 'next/server';
import { createHash } from 'node:crypto';
import { z } from 'zod';
import { prisma } from '@/lib/prisma';
import { sendMail } from '@/lib/mail';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

const ContactSchema = z.object({
  name: z.string().trim().min(2).max(80),
  email: z.string().trim().email().max(120),
  company: z.string().trim().max(80).optional().or(z.literal('')),
  budget: z.string().trim().max(40).optional(),
  type: z.string().trim().max(60).optional(),
  message: z.string().trim().min(12).max(2000),
  website: z.string().max(0).optional(),      // honeypot: MUST be empty
  renderedAt: z.number().int().positive().optional(),
});

const WINDOW_MS = 10 * 60 * 1000;
const MAX_REQUESTS = 3;

function hashIp(ip: string) {
  return createHash('sha256')
    .update(ip + (process.env.IP_HASH_SALT ?? ''))
    .digest('hex');
}

function clientIp(req: NextRequest) {
  const fwd = req.headers.get('x-forwarded-for');
  return fwd?.split(',')[0]?.trim() || req.headers.get('x-real-ip') || '0.0.0.0';
}

/** DB-backed limiter: correct across serverless instances, unlike in-memory maps. */
async function rateLimit(key: string) {
  const now = new Date();
  const existing = await prisma.rateLimit.findUnique({ where: { key } });

  if (!existing || existing.expiresAt < now) {
    await prisma.rateLimit.upsert({
      where: { key },
      create: { key, count: 1, expiresAt: new Date(now.getTime() + WINDOW_MS) },
      update: { count: 1, expiresAt: new Date(now.getTime() + WINDOW_MS) },
    });
    return { ok: true, remaining: MAX_REQUESTS - 1 };
  }
  if (existing.count >= MAX_REQUESTS) {
    return { ok: false, retryAfter: Math.ceil((existing.expiresAt.getTime() - now.getTime()) / 1000) };
  }
  await prisma.rateLimit.update({ where: { key }, data: { count: { increment: 1 } } });
  return { ok: true, remaining: MAX_REQUESTS - existing.count - 1 };
}

function spamScore(input: { message: string; name: string; email: string }) {
  let score = 0;
  const m = input.message;
  const links = (m.match(/https?:\/\//g) ?? []).length;
  if (links > 2) score += 0.35;
  if (links > 5) score += 0.35;

  const letters = m.replace(/[^a-zA-Z]/g, '');
  if (letters.length > 20) {
    const caps = (m.match(/[A-Z]/g) ?? []).length / letters.length;
    if (caps > 0.5) score += 0.25;
  }
  if (/\b(crypto|casino|seo services|backlink|viagra|loan approval)\b/i.test(m)) score += 0.5;
  if (/(.)\1{9,}/.test(m)) score += 0.2;
  if (input.name === input.name.toUpperCase() && input.name.length > 6) score += 0.1;
  return Math.min(1, score);
}

function safeOrigin(req: NextRequest) {
  const origin = req.headers.get('origin');
  if (!origin) return true;                       // same-origin fetch may omit it
  const allowed = [process.env.NEXT_PUBLIC_SITE_URL, 'http://localhost:3000'].filter(Boolean);
  return allowed.some((a) => origin === a);
}

export async function POST(req: NextRequest) {
  try {
    if (!safeOrigin(req)) {
      return NextResponse.json({ error: 'Invalid origin.' }, { status: 403 });
    }

    const body = await req.json().catch(() => null);
    if (!body) return NextResponse.json({ error: 'Malformed request.' }, { status: 400 });

    const parsed = ContactSchema.safeParse(body);
    if (!parsed.success) {
      return NextResponse.json(
        { error: 'Validation failed.', issues: parsed.error.flatten().fieldErrors },
        { status: 422 },
      );
    }
    const data = parsed.data;

    // Honeypot — respond 200 so bots don't learn they were caught.
    if (data.website) return NextResponse.json({ ok: true });

    // Humans take longer than 2s to write a real message.
    if (data.renderedAt && Date.now() - data.renderedAt < 2000) {
      return NextResponse.json({ ok: true });
    }

    const ip = clientIp(req);
    const ipHash = hashIp(ip);
    const limit = await rateLimit(`contact:${ipHash}`);
    if (!limit.ok) {
      return NextResponse.json(
        { error: 'Too many requests. Please try again shortly.' },
        { status: 429, headers: { 'Retry-After': String(limit.retryAfter ?? 600) } },
      );
    }

    const score = spamScore(data);

    const record = await prisma.message.create({
      data: {
        name: data.name,
        email: data.email,
        company: data.company || null,
        budget: data.budget,
        type: data.type,
        message: data.message,
        ipHash,
        userAgent: req.headers.get('user-agent')?.slice(0, 255),
        spamScore: score,
        status: score >= 0.7 ? 'SPAM' : 'NEW',
      },
    });

    if (score < 0.7) {
      await sendMail({
        to: process.env.CONTACT_TO ?? 'hello@salarhavizari.com',
        replyTo: data.email,
        subject: `New enquiry — ${data.name}${data.company ? ` (${data.company})` : ''}`,
        text: [
          `From: ${data.name} <${data.email}>`,
          data.company && `Company: ${data.company}`,
          data.budget && `Budget: ${data.budget}`,
          data.type && `Type: ${data.type}`,
          '',
          data.message,
        ].filter(Boolean).join('\n'),
      }).catch((e: unknown) => console.error('[contact] mail failed', e));   // never fail the user's request
    }

    return NextResponse.json({ ok: true, id: record.id }, { status: 201 });
  } catch (err) {
    console.error('[contact] unexpected', err);
    return NextResponse.json({ error: 'Something went wrong. Please email me directly.' }, { status: 500 });
  }
}
