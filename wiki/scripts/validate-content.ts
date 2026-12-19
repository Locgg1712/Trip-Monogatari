import fs from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { articleSchema } from '../src/lib/validation';
import { VALID_CATEGORY_IDS } from '../src/data/categories';

const CONTENT_DIR = path.resolve(process.cwd(), 'src/content');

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
const ids = new Map<string, string>();
const slugs = new Map<string, string>();
const errors: string[] = [];

for (const file of files) {
  const rel = path.relative(CONTENT_DIR, file);
  const raw = fs.readFileSync(file, 'utf-8');
  const { data } = matter(raw);
  const parsed = articleSchema.safeParse(data);
  if (!parsed.success) {
    for (const issue of parsed.error.issues) {
      errors.push(`[SCHEMA] ${rel}: ${issue.path.join('.')} -> ${issue.message}`);
    }
    continue;
  }
  const d = parsed.data;
  if (ids.has(d.id)) {
    errors.push(`[DUP-ID] ${rel} duplicates id "${d.id}" from ${ids.get(d.id)}`);
  } else {
    ids.set(d.id, rel);
  }
  if (slugs.has(d.slug)) {
    errors.push(`[DUP-SLUG] ${rel} duplicates slug "${d.slug}" from ${slugs.get(d.slug)}`);
  } else {
    slugs.set(d.slug, rel);
  }
  for (const cat of d.category) {
    if (!VALID_CATEGORY_IDS.has(cat)) {
      errors.push(`[BAD-CATEGORY] ${rel}: unknown category "${cat}"`);
    }
  }
}

if (errors.length > 0) {
  console.error(`Content validation FAILED with ${errors.length} error(s):`);
  for (const e of errors) console.error('  ' + e);
  process.exit(1);
}

console.log(`[OK] validate-content: ${files.length} article(s) passed schema, ID, slug, and category checks.`);
