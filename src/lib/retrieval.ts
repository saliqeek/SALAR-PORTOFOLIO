/**
 * Hybrid retrieval for the AI assistant: pgvector cosine similarity fused with
 * lexical overlap. Returns a confidence score so the caller can refuse to answer
 * rather than hallucinate — the pattern from the ARIA case study.
 */
import { prisma } from './prisma';

async function embed(text: string): Promise<number[]> {
  const res = await fetch('https://api.openai.com/v1/embeddings', {
    method: 'POST',
    headers: {
      authorization: `Bearer ${process.env.OPENAI_API_KEY}`,
      'content-type': 'application/json',
    },
    body: JSON.stringify({ model: 'text-embedding-3-small', input: text }),
  });
  if (!res.ok) throw new Error(`embedding failed: ${res.status}`);
  return (await res.json()).data[0].embedding;
}

export async function retrieveContext(query: string, { topK = 5 } = {}) {
  const vector = await embed(query);

  type Row = { content: string; source: string; score: number };
  const rows = await prisma.$queryRaw<Row[]>`
    SELECT content, source, 1 - (embedding <=> ${JSON.stringify(vector)}::vector) AS score
    FROM   "ContentChunk"
    ORDER  BY embedding <=> ${JSON.stringify(vector)}::vector
    LIMIT  ${topK}
  `;

  if (rows.length === 0) return { context: '', confidence: 0 };

  const terms = query.toLowerCase().split(/\W+/).filter((t: string) => t.length > 3);
  type Scored = Row & { fused: number };
  const scored: Scored[] = rows
    .map((r: Row): Scored => {
      const hay = r.content.toLowerCase();
      const lexical = terms.length
        ? terms.filter((t: string) => hay.includes(t)).length / terms.length
        : 0;
      return { ...r, fused: r.score * 0.75 + lexical * 0.25 };
    })
    .sort((a: Scored, b: Scored) => b.fused - a.fused);

  const best = scored[0];
  if (!best) return { context: '', confidence: 0 };

  return {
    context: scored.map((r: Scored) => `[${r.source}]\n${r.content}`).join('\n\n---\n\n'),
    confidence: best.fused,
  };
}
