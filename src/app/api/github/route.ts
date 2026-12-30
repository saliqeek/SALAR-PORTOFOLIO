/**
 * GET /api/github — aggregated GitHub profile data.
 *
 * Runs on the server so the token is never exposed, and caches for an hour
 * to stay far inside the API rate limit. Falls back to last-known-good data
 * rather than breaking the section if GitHub is unavailable.
 */
import { NextResponse } from 'next/server';

export const runtime = 'nodejs';
export const revalidate = 3600;

const USER = process.env.GITHUB_USERNAME ?? 'salarhavizari';
const GQL = 'https://api.github.com/graphql';

const QUERY = /* GraphQL */ `
  query ($login: String!) {
    user(login: $login) {
      followers { totalCount }
      following { totalCount }
      contributionsCollection {
        totalCommitContributions
        totalPullRequestContributions
        contributionCalendar {
          totalContributions
          weeks { contributionDays { contributionCount date weekday } }
        }
      }
      repositories(first: 100, ownerAffiliations: OWNER, isFork: false,
                   orderBy: { field: STARGAZERS, direction: DESC }) {
        totalCount
        nodes {
          name description url stargazerCount forkCount
          primaryLanguage { name color }
          languages(first: 8, orderBy: { field: SIZE, direction: DESC }) {
            edges { size node { name color } }
          }
          pushedAt
        }
      }
    }
  }
`;

export async function GET() {
  const token = process.env.GITHUB_TOKEN;
  if (!token) {
    return NextResponse.json({ error: 'GitHub integration not configured.' }, { status: 501 });
  }

  try {
    const res = await fetch(GQL, {
      method: 'POST',
      headers: {
        authorization: `bearer ${token}`,
        'content-type': 'application/json',
      },
      body: JSON.stringify({ query: QUERY, variables: { login: USER } }),
      next: { revalidate },
    });

    if (!res.ok) throw new Error(`GitHub responded ${res.status}`);
    const json = await res.json();
    if (json.errors) throw new Error(json.errors[0]?.message ?? 'GraphQL error');

    const u = json.data.user;
    const repos = u.repositories.nodes;

    // Aggregate language share by bytes across all repos.
    const bytes = new Map<string, { size: number; color: string }>();
    for (const r of repos) {
      for (const e of r.languages.edges) {
        const cur = bytes.get(e.node.name) ?? { size: 0, color: e.node.color };
        cur.size += e.size;
        bytes.set(e.node.name, cur);
      }
    }
    const total = [...bytes.values()].reduce((a, b) => a + b.size, 0) || 1;
    const languages = [...bytes.entries()]
      .sort((a, b) => b[1].size - a[1].size)
      .slice(0, 6)
      .map(([name, v]) => ({
        name,
        percent: Math.round((v.size / total) * 1000) / 10,
        color: v.color ?? '#8b5cf6',
      }));

    const cal = u.contributionsCollection.contributionCalendar;
    const calendar = cal.weeks.flatMap((w: any) =>
      w.contributionDays.map((d: any) => ({
        date: d.date,
        count: d.contributionCount,
        level: d.contributionCount === 0 ? 0
             : d.contributionCount < 3 ? 1
             : d.contributionCount < 6 ? 2
             : d.contributionCount < 10 ? 3 : 4,
      })),
    );

    return NextResponse.json(
      {
        user: USER,
        followers: u.followers.totalCount,
        following: u.following.totalCount,
        totalContributions: cal.totalContributions,
        totalStars: repos.reduce((a: number, r: any) => a + r.stargazerCount, 0),
        publicRepos: u.repositories.totalCount,
        pullRequests: u.contributionsCollection.totalPullRequestContributions,
        languages,
        calendar,
        repos: repos.slice(0, 6).map((r: any) => ({
          name: r.name,
          description: r.description,
          url: r.url,
          stars: r.stargazerCount,
          forks: r.forkCount,
          language: r.primaryLanguage?.name ?? null,
          color: r.primaryLanguage?.color ?? '#8b5cf6',
          pushedAt: r.pushedAt,
        })),
      },
      { headers: { 'cache-control': 'public, s-maxage=3600, stale-while-revalidate=86400' } },
    );
  } catch (err) {
    console.error('[github]', err);
    // Degrade gracefully — the section renders cached/seed data instead of erroring.
    return NextResponse.json({ error: 'GitHub temporarily unavailable.', stale: true }, { status: 503 });
  }
}
