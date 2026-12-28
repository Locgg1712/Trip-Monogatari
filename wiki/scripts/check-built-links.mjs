import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import config from '../astro.config.mjs';

const base = config.base;
let checked = 0;
for (const page of readdirSync('dist', { recursive: true })) {
  if (!page.endsWith('.html')) continue;
  const html = readFileSync(join('dist', page), 'utf8');
  for (const [, url] of html.matchAll(/\s(?:href|src)="(\/(?!\/)[^"]*)"/g)) {
    const path = url.split(/[?#]/)[0];
    const local = join('dist', decodeURIComponent(path.slice(base.length)));
    if ((path !== base && !path.startsWith(base + '/')) ||
        !(existsSync(local) || existsSync(join(local, 'index.html')))) {
      console.error(page, url);
      process.exitCode = 1;
    }
    checked++;
  }
}
if (!checked) throw new Error('No local URLs found');
console.log('Checked', checked, 'local URLs in built HTML');
