import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';

const base = '/Trip-Monogatari';

// Markdown links do not pass through the Astro components' withBase helper.
function prefixContentUrls() {
  function visit(node) {
    if (node.type === 'element') {
      for (const attr of ['href', 'src']) {
        const url = node.properties?.[attr];
        if (typeof url === 'string' && url.startsWith('/') && !url.startsWith('//')
          && url !== base && !url.startsWith(base + '/')) {
          node.properties[attr] = base + url;
        }
      }
    }
    node.children?.forEach(visit);
  }
  return visit;
}

export default defineConfig({
  site: 'https://locgg1712.github.io',
  base,
  trailingSlash: 'ignore',
  integrations: [
    mdx(),
    sitemap(),
  ],
  build: {
    format: 'directory',
  },
  markdown: {
    rehypePlugins: [prefixContentUrls],
    shikiConfig: {
      theme: 'github-dark',
      wrap: true,
    },
  },
});
