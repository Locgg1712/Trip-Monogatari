/**
 * Single helper for all internal paths and public assets so GitHub Pages
 * subpath deployment (`/Trip-Monogatari/`) never breaks a link or image.
 */
export function getBasePath(): string {
  const raw =
    typeof import.meta !== 'undefined' ? import.meta.env?.BASE_URL : undefined;
  if (!raw || raw === '/') return '/Trip-Monogatari';
  return raw.endsWith('/') ? raw.slice(0, -1) : raw;
}

export function withBase(path: string): string {
  if (!path) return getBasePath() || '/';
  if (/^(https?:|mailto:|tel:|#|data:)/i.test(path)) return path;
  const base = getBasePath();
  const normalized = path.startsWith('/') ? path : `/${path}`;
  if (base && (normalized === base || normalized.startsWith(`${base}/`))) {
    return normalized;
  }
  return `${base}${normalized}`;
}

export function articleUrl(slug: string): string {
  const clean = slug.replace(/^\/+|\/+$/g, '');
  return withBase(`/wiki/${clean}/`);
}

export function categoryUrl(categoryId: string): string {
  const clean = categoryId.replace(/^\/+|\/+$/g, '');
  return withBase(`/category/${clean}/`);
}

export function slugify(input: string): string {
  return input
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/g, 'd')
    .replace(/Đ/g, 'D')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}
