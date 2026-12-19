import { describe, expect, it } from 'vitest';
import { slugify, withBase, articleUrl, categoryUrl } from '../../src/lib/url';

describe('url helpers', () => {
  it('prefixes internal routes and assets with base path', () => {
    expect(withBase('/assets/x.png')).toBe('/Trip-Monogatari/assets/x.png');
    expect(withBase('https://example.com/a')).toBe('https://example.com/a');
    expect(articleUrl('bosses/tremorzilla')).toBe('/Trip-Monogatari/wiki/bosses/tremorzilla/');
    expect(categoryUrl('bosses')).toBe('/Trip-Monogatari/category/bosses/');
  });

  it('slugifies Vietnamese titles to lowercase ASCII', () => {
    expect(slugify('Đại Kiếm Nhật Thực Sunbreak')).toBe('dai-kiem-nhat-thuc-sunbreak');
  });
});
