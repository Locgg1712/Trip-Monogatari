import { getCollection, type CollectionEntry } from 'astro:content';
import { getChildCategories } from '@/data/categories';
import type { ArticleType } from './validation';

export type WikiEntry = CollectionEntry<'wiki'>;

export function filterPublished(entries: WikiEntry[]): WikiEntry[] {
  return entries.filter(
    (e) => e.data.status === 'published' || e.data.status === 'deprecated'
  );
}

export async function getPublishedArticles(): Promise<WikiEntry[]> {
  const all = await getCollection('wiki');
  return filterPublished(all).sort((a, b) => a.data.title.localeCompare(b.data.title, 'vi'));
}

export async function getArticleBySlug(slug: string): Promise<WikiEntry | undefined> {
  const all = await getPublishedArticles();
  return all.find((e) => e.data.slug === slug);
}

export function getArticlesForCategory(entries: WikiEntry[], categoryId: string): WikiEntry[] {
  const childIds = getChildCategories(categoryId).map((c) => c.id);
  const matchSet = new Set([categoryId, ...childIds]);
  return entries.filter((e) => e.data.category.some((c) => matchSet.has(c)));
}

export function getArticlesByType(entries: WikiEntry[], type: ArticleType): WikiEntry[] {
  return entries.filter((e) => e.data.type === type);
}

export function getCategoryCounts(entries: WikiEntry[]): Map<string, number> {
  const counts = new Map<string, number>();
  for (const entry of entries) {
    for (const cat of entry.data.category) {
      counts.set(cat, (counts.get(cat) ?? 0) + 1);
    }
  }
  return counts;
}

export function getTypeLabel(type: ArticleType): string {
  const map: Record<ArticleType, string> = {
    item: 'Vật Phẩm',
    block: 'Khối / Bàn Tế',
    mob: 'Sinh Vật',
    boss: 'Boss 3D',
    biome: 'Quần Xã',
    structure: 'Công Trình',
    mechanic: 'Cơ Chế',
    guide: 'Hướng Dẫn',
    recipe: 'Công Thức',
  };
  return map[type];
}

export function getRarityLabel(rarity?: string): string | null {
  switch (rarity) {
    case 'common': return 'Common';
    case 'uncommon': return 'Uncommon';
    case 'rare': return 'Rare';
    case 'epic': return 'Epic';
    case 'legendary': return 'Legendary';
    default: return null;
  }
}

export function findById(entries: WikiEntry[], id: string): WikiEntry | undefined {
  return entries.find((e) => e.data.id === id);
}

export function getAdjacentArticles(
  entries: WikiEntry[],
  current: WikiEntry
): { prev: WikiEntry | null; next: WikiEntry | null } {
  const primaryCat = current.data.category[0];
  const sameGroup = entries
    .filter((e) => e.data.category[0] === primaryCat)
    .sort((a, b) => a.data.title.localeCompare(b.data.title, 'vi'));
  const idx = sameGroup.findIndex((e) => e.data.id === current.data.id);
  return {
    prev: idx > 0 ? sameGroup[idx - 1] : null,
    next: idx >= 0 && idx < sameGroup.length - 1 ? sameGroup[idx + 1] : null,
  };
}
