import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

const CONTENT_DIR = path.resolve(process.cwd(), 'src/content');
const OUT_FILE = path.resolve(process.cwd(), 'public/search-fallback.json');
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
const records = [];

for (const file of files) {
  const { data } = matter(fs.readFileSync(file, 'utf-8'));
  if (data.status === 'draft' || data.status === 'review') continue;
  const searchParts = [
    data.title,
    data.description,
    data.id,
    data.itemId,
    data.entityId,
    data.blockId,
    data.biomeId,
    data.structureId,
    ...(data.aliases ?? []),
    ...(data.tags ?? []),
    ...(data.category ?? []),
  ].filter(Boolean);
  records.push({
    title: data.title,
    url: `${BASE}/wiki/${data.slug}/`,
    excerpt: data.description,
    type: data.type,
    origin: data.origin,
    searchText: searchParts.join(' ').toLowerCase(),
  });
}

fs.mkdirSync(path.dirname(OUT_FILE), { recursive: true });
fs.writeFileSync(OUT_FILE, JSON.stringify(records, null, 0), 'utf-8');
console.log(`[OK] generate-index: Wrote ${records.length} entries to public/search-fallback.json`);
