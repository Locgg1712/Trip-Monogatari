import type { ArticleData, OriginKey } from './validation';

export interface OriginMeta {
  key: OriginKey;
  label: string;
  shortLabel: string;
  tone: string;
}

export const ORIGIN_META: Record<OriginKey, OriginMeta> = {
  'trip-monogatari': { key: 'trip-monogatari', label: 'Trip Monogatari (Datapack / Core)', shortLabel: 'Trip Monogatari', tone: 'purple' },
  stellarity: { key: 'stellarity', label: 'Stellarity 6.0.1 (The End)', shortLabel: 'Stellarity', tone: 'violet' },
  incendium: { key: 'incendium', label: 'Incendium (The Nether)', shortLabel: 'Incendium', tone: 'orange' },
  terralith: { key: 'terralith', label: 'Terralith (Overworld)', shortLabel: 'Terralith', tone: 'green' },
  dnt: { key: 'dnt', label: 'Dungeons & Taverns', shortLabel: 'D&T', tone: 'teal' },
  structory: { key: 'structory', label: 'Structory & Hopo', shortLabel: 'Structory', tone: 'sky' },
  katter: { key: 'katter', label: "Katter's Structures v2.9", shortLabel: 'Katter', tone: 'rose' },
  vanilla: { key: 'vanilla', label: 'Minecraft Vanilla 26.3', shortLabel: 'Vanilla', tone: 'slate' },
};

export function getOriginMeta(origin: OriginKey): OriginMeta {
  return ORIGIN_META[origin] ?? ORIGIN_META['trip-monogatari'];
}

export function formatVersionRange(versions?: string[]): string {
  if (!versions || versions.length === 0) return '';
  if (versions.length === 1) return versions[0];
  return `${versions[0]} – ${versions[versions.length - 1]}`;
}

export function isDeprecated(article: Pick<ArticleData, 'status'>): boolean {
  return article.status === 'deprecated';
}

export function verificationLabel(v?: ArticleData['verification']): string | null {
  switch (v) {
    case 'tested':
      return 'TESTED (Live)';
    case 'implemented':
      return 'IMPLEMENTED';
    case 'reference':
      return 'Reference';
    case 'proposed':
      return 'PROPOSED';
    default:
      return null;
  }
}
