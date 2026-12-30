/**
 * Edge middleware — security headers, CSP with per-request nonce,
 * locale negotiation, and admin route protection.
 */
import { NextRequest, NextResponse } from 'next/server';
import { getToken } from 'next-auth/jwt';

const LOCALES = ['fa', 'en'] as const;
const DEFAULT_LOCALE = 'fa';   // Persian-first site

export const config = {
  matcher: ['/((?!_next/static|_next/image|favicon.ico|media|.*\\.(?:svg|png|jpg|webp|avif|woff2)$).*)'],
};

function negotiateLocale(req: NextRequest): string {
  const cookie = req.cookies.get('NEXT_LOCALE')?.value;
  if (cookie && LOCALES.includes(cookie as any)) return cookie;

  const header = req.headers.get('accept-language') ?? '';
  type Pref = { tag: string; q: number };
  const preferred: Pref[] = header
    .split(',')
    .map((part: string): Pref => {
      const [tag = '', q] = part.trim().split(';q=');
      return { tag: tag.split('-')[0] ?? '', q: q ? parseFloat(q) : 1 };
    })
    .sort((a: Pref, b: Pref) => b.q - a.q);

  return preferred.find((p: Pref) => LOCALES.includes(p.tag as (typeof LOCALES)[number]))?.tag
    ?? DEFAULT_LOCALE;
}

export async function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;

  // ── admin gate: authenticated + privileged role only
  if (pathname.startsWith('/admin')) {
    const token = await getToken({ req, secret: process.env.NEXTAUTH_SECRET });
    if (!token) {
      const url = new URL('/login', req.url);
      url.searchParams.set('callbackUrl', pathname);
      return NextResponse.redirect(url);
    }
    if (!['OWNER', 'EDITOR'].includes(token.role as string)) {
      return new NextResponse('Forbidden', { status: 403 });
    }
  }

  const nonce = Buffer.from(crypto.randomUUID()).toString('base64');
  const isDev = process.env.NODE_ENV === 'development';

  const csp = [
    `default-src 'self'`,
    // 'strict-dynamic' lets nonce'd scripts load their own chunks;
    // unsafe-eval only in dev for React refresh.
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic' ${isDev ? "'unsafe-eval'" : ''}`,
    `style-src 'self' 'unsafe-inline' https://fonts.googleapis.com`,
    `font-src 'self' https://fonts.gstatic.com data:`,
    `img-src 'self' data: blob: https://avatars.githubusercontent.com https://opengraph.githubassets.com`,
    `connect-src 'self' https://api.github.com https://api.openai.com${isDev ? ' ws://localhost:*' : ''}`,
    `frame-ancestors 'none'`,
    `base-uri 'self'`,
    `form-action 'self'`,
    `object-src 'none'`,
    `upgrade-insecure-requests`,
  ].join('; ');

  const headers = new Headers(req.headers);
  headers.set('x-nonce', nonce);
  headers.set('x-locale', negotiateLocale(req));

  const res = NextResponse.next({ request: { headers } });

  res.headers.set('Content-Security-Policy', csp);
  res.headers.set('X-Content-Type-Options', 'nosniff');
  res.headers.set('X-Frame-Options', 'DENY');
  res.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.headers.set('X-DNS-Prefetch-Control', 'on');
  res.headers.set('Strict-Transport-Security', 'max-age=63072000; includeSubDomains; preload');
  res.headers.set(
    'Permissions-Policy',
    'camera=(), microphone=(), geolocation=(), interest-cohort=(), payment=()',
  );
  res.headers.set('Cross-Origin-Opener-Policy', 'same-origin');

  return res;
}
