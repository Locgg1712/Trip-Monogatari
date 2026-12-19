import { describe, expect, it } from 'vitest';
import { resolveRelatedArticles, type ArticleLike } from '../../src/lib/relations';

const mk = (id: string, related: string[] = []): ArticleLike => ({
  data: {
    id,
    slug: `test/${id}`,
    title: id.toUpperCase(),
    type: 'item',
    description: `Desc ${id}`,
    category: ['items'],
    related,
  },
});

describe('resolveRelatedArticles', () => {
  it('resolves outgoing links and bidirectional backlinks without duplicates', () => {
    const a = mk('a', ['b', 'b', 'a', 'nonexistent']);
    const b = mk('b', ['c']);
    const c = mk('c', ['a']);
    const res = resolveRelatedArticles(a, [a, b, c]);
    expect(res.outgoing.map((x) => x.data.id)).toEqual(['b']);
    expect(res.backlinks.map((x) => x.data.id)).toEqual(['c']);
  });
});
