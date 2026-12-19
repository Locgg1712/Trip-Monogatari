import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';

const CONTENT_DIR = path.resolve(process.cwd(), 'src/content');
const PUBLIC_DIR = path.resolve(process.cwd(), 'public');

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
const errors: string[] = [];

function checkAsset(rel: string, field: string, val: unknown) {
  if (typeof val !== 'string' || !val) return;
  if (/^https?:\/\//i.test(val)) return;
  if (/^[a-zA-Z]:\\|^\/Users\/|^\/home\//.test(val)) {
    errors.push(`[ABS-PATH] ${rel} (${field}): local absolute path "${val}" is forbidden`);
    return;
  }
  const clean = val.startsWith('/') ? val.slice(1) : val;
  const full = path.join(PUBLIC_DIR, clean);
  if (!fs.existsSync(full)) {
    errors.push(`[MISSING-ASSET] ${rel} (${field}): "${val}" not found at public/${clean}`);
  }
}

for (const file of files) {
  const rel = path.relative(CONTENT_DIR, file);
  const { data } = matter(fs.readFileSync(file, 'utf-8'));
  checkAsset(rel, 'icon', data.icon);
  checkAsset(rel, 'image', data.image);
  for (const [i, g] of (data.gallery ?? []).entries()) {
    checkAsset(rel, `gallery[${i}].src`, g?.src);
    if (!g?.alt) errors.push(`[MISSING-ALT] ${rel} (gallery[${i}]): alt text is required`);
  }
  for (const [i, cell] of (data.craftGrid ?? []).entries()) {
    if (cell?.icon) checkAsset(rel, `craftGrid[${i}].icon`, cell.icon);
  }
  for (const [i, cell] of (data.summonGrid ?? []).entries()) {
    if (cell?.icon) checkAsset(rel, `summonGrid[${i}].icon`, cell.icon);
  }
  for (const [i, cell] of (data.grid ?? []).entries()) {
    if (cell?.icon) checkAsset(rel, `grid[${i}].icon`, cell.icon);
  }
  for (const [i, l] of (data.lootTable ?? []).entries()) {
    if (l?.icon) checkAsset(rel, `lootTable[${i}].icon`, l.icon);
  }
  if (data.result?.icon) checkAsset(rel, 'result.icon', data.result.icon);
}

if (errors.length > 0) {
  console.error(`Asset validation FAILED with ${errors.length} error(s):`);
  for (const e of errors) console.error('  ' + e);
  process.exit(1);
}

console.log(`[OK] check-assets: All referenced assets across ${files.length} article(s) exist in public/.`);
