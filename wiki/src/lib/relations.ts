import type { ArticleData } from './validation';

export interface ArticleLike {
  data: Pick<ArticleData, 'id' | 'slug' | 'title' | 'type' | 'description' | 'icon' | 'pixelArt' | 'related' | 'category'>;
}

export interface RelatedResult<T extends ArticleLike> {
  outgoing: T[];
  backlinks: T[];
}

export function resolveRelatedArticles<T extends ArticleLike>(
  current: T,
  allArticles: T[]
): RelatedResult<T> {
  const byId = new Map<string, T>();
  for (const entry of allArticles) {
    byId.set(entry.data.id, entry);
  }

  const outgoingIds = new Set<string>();
  const outgoing: T[] = [];
  for (const relId of current.data.related ?? []) {
    if (relId === current.data.id || outgoingIds.has(relId)) continue;
    const match = byId.get(relId);
    if (match) {
      outgoingIds.add(relId);
      outgoing.push(match);
    }
  }

  const backlinks: T[] = [];
  for (const entry of allArticles) {
    if (entry.data.id === current.data.id) continue;
    if (outgoingIds.has(entry.data.id)) continue;
    if ((entry.data.related ?? []).includes(current.data.id)) {
      backlinks.push(entry);
    }
  }

  return { outgoing, backlinks };
}
