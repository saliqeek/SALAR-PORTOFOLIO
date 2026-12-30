import type { MetadataRoute } from 'next';
import { prisma } from '@/lib/prisma';

const BASE = process.env.NEXT_PUBLIC_SITE_URL ?? 'https://salarhavizari.com';
// Persian is the default locale; English lives under /en
const EN = `${BASE}/en`;

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  type Entry = { slug: string; updatedAt: Date };
  const [projects, posts] = await Promise.all([
    prisma.project.findMany({ where: { state: 'PUBLISHED' }, select: { slug: true, updatedAt: true } }),
    prisma.post.findMany({ where: { state: 'PUBLISHED' }, select: { slug: true, updatedAt: true } }),
  ]).catch((): [Entry[], Entry[]] => [[], []]);

  const staticRoutes: MetadataRoute.Sitemap = [
    { url: BASE, changeFrequency: 'monthly', priority: 1 },
    { url: `${BASE}/work`, changeFrequency: 'weekly', priority: 0.9 },
    { url: `${BASE}/blog`, changeFrequency: 'weekly', priority: 0.8 },
    { url: `${BASE}/services`, changeFrequency: 'monthly', priority: 0.8 },
    { url: `${BASE}/about`, changeFrequency: 'monthly', priority: 0.7 },
    { url: `${BASE}/contact`, changeFrequency: 'yearly', priority: 0.7 },
  ];

  const englishMirror: MetadataRoute.Sitemap = staticRoutes.map((r) => ({
    ...r,
    url: r.url === BASE ? EN : r.url.replace(BASE, EN),
    priority: (r.priority ?? 0.5) * 0.9,
  }));

  return [
    ...staticRoutes,
    ...englishMirror,
    ...(projects as Entry[]).map((p: Entry) => ({
      url: `${BASE}/work/${p.slug}`, lastModified: p.updatedAt,
      changeFrequency: 'monthly' as const, priority: 0.8,
    })),
    ...(posts as Entry[]).map((p: Entry) => ({
      url: `${BASE}/blog/${p.slug}`, lastModified: p.updatedAt,
      changeFrequency: 'monthly' as const, priority: 0.6,
    })),
  ];
}
