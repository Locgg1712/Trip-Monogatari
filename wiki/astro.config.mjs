import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://locgg1712.github.io',
  base: '/Trip-Monogatari',
  trailingSlash: 'ignore',
  integrations: [
    mdx(),
    sitemap(),
  ],
  build: {
    format: 'directory',
  },
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
      wrap: true,
    },
  },
});
