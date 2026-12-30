/** Edge-compatible fixed-window limiter backed by Upstash Redis (falls open on outage). */
const URL_BASE = process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.UPSTASH_REDIS_REST_TOKEN;

export async function rateLimitEdge(key: string, limit: number, windowMs: number): Promise<boolean> {
  if (!URL_BASE || !TOKEN) return true;             // not configured → don't block traffic
  try {
    const res = await fetch(`${URL_BASE}/pipeline`, {
      method: 'POST',
      headers: { authorization: `Bearer ${TOKEN}`, 'content-type': 'application/json' },
      body: JSON.stringify([
        ['INCR', key],
        ['PEXPIRE', key, String(windowMs), 'NX'],
      ]),
    });
    if (!res.ok) return true;
    const [incr] = await res.json();
    return Number(incr.result) <= limit;
  } catch {
    return true;                                     // availability over strictness
  }
}
