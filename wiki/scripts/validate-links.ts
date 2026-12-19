import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { VALID_CATEGORY_IDS } from '../src/data/categories';
import { MAIN_NAV, SIDEBAR_SECTIONS } from '../src/data/navigation';

const CONTENT_DIR = path.resolve(process.cwd(), 'src/content');
const BASE = '/Trip-Monogatari';

function walk(dir: string): string[] {
  const out: string[] = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walk(full));
    else if (/\.(md|mdx)$/i.test(entry.name)) out.push(full);
  }
  return out;
}

const files = walk(CONTENT_DIR);
const allIds = new Set<string>();
const allSlugs = new Set<string>();
const parsed = files.map((file) => {
  const rel = path.relative(CONTENT_DIR, file);
  const { data, content } = matter(fs.readFileSync(file, 'utf-8'));
  if (typeof data.id === 'string') allIds.add(data.id);
  if (typeof data.slug === 'string') allSlugs.add(data.slug);
  return { rel, data, content };
});

const errors: string[] = [];
const mdLinkRe = /\]\((\/[^)\s#]+)(?:#[^)]*)?\)/g;

for (const { rel, data, content } of parsed) {
  for (const rId of data.related ?? []) {
    if (!allIds.has(rId)) {
      errors.push(`[BROKEN-RELATED] ${rel}: related id "${rId}" does not exist`);
    }
  }
  for (const ing of data.ingredients ?? []) {
    if (ing.articleId && !allIds.has(ing.articleId)) {
      errors.push(`[BROKEN-RECIPE-ING] ${rel}: articleId "${ing.articleId}" does not exist`);
    }
  }

  let match: RegExpExecArray | null;
  mdLinkRe.lastIndex = 0;
  while ((match = mdLinkRe.exec(content)) !== null) {
    let url = match[1];
    if (url.startsWith(BASE)) url = url.slice(BASE.length);
    if (!url || url === '/' || url.startsWith('/search')) continue;
    const trimmed = url.replace(/^\/+|\/+$/g, '');
    if (trimmed.startsWith('wiki/')) {
      const slug = trimmed.slice('wiki/'.length);
      if (!allSlugs.has(slug)) {
        errors.push(`[BROKEN-LINK] ${rel}: link "${match[1]}" targets unknown slug "${slug}"`);
      }
    } else if (trimmed.startsWith('category/')) {
      const cat = trimmed.slice('category/'.length);
      if (!VALID_CATEGORY_IDS.has(cat)) {
        errors.push(`[BROKEN-CAT-LINK] ${rel}: link "${match[1]}" targets unknown category "${cat}"`);
      }
    }
  }
}

const navLinks = [
  ...MAIN_NAV.map((l) => ({ where: `MAIN_NAV:${l.label}`, href: l.href })),
  ...SIDEBAR_SECTIONS.flatMap((s) =>
    s.links.map((l) => ({ where: `SIDEBAR:${s.id}:${l.label}`, href: l.href }))
  ),
];
for (const { where, href } of navLinks) {
  const trimmed = href.replace(/^\/+|\/+$/g, '');
  if (!trimmed) continue;
  if (trimmed.startsWith('wiki/')) {
    const slug = trimmed.slice('wiki/'.length);
    if (!allSlugs.has(slug)) {
      errors.push(`[BROKEN-NAV] ${where}: link "${href}" targets unknown slug "${slug}"`);
    }
  } else if (trimmed.startsWith('category/')) {
    const cat = trimmed.slice('category/'.length);
    if (!VALID_CATEGORY_IDS.has(cat)) {
      errors.push(`[BROKEN-NAV-CAT] ${where}: link "${href}" targets unknown category "${cat}"`);
    }
  }
}

if (errors.length > 0) {
  console.error(`Link validation FAILED with ${errors.length} error(s):`);
  for (const e of errors) console.error('  ' + e);
  process.exit(1);
}

console.log(`[OK] validate-links: ${files.length} article(s) passed related ID and internal link checks.`);
