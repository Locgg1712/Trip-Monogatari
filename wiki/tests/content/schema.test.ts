import { describe, expect, it } from 'vitest';
import { articleSchema } from '../../src/lib/validation';

describe('articleSchema', () => {
  it('accepts a valid published boss entry', () => {
    const result = articleSchema.safeParse({
      id: 'boss-test',
      title: 'Test Boss',
      slug: 'bosses/test-boss',
      type: 'boss',
      description: 'A test boss entry.',
      category: ['entities', 'bosses'],
      tags: ['boss'],
      origin: 'trip-monogatari',
      gameVersions: ['26.3'],
      status: 'published',
      updatedAt: '2026-12-19',
      entityId: 'trip_monogatari:test_boss',
      bossTier: 'RAID_BOSS',
      bossTierLabel: 'Raid Boss',
      health: 1200,
    });
    expect(result.success).toBe(true);
  });

  it('rejects slugs with uppercase characters or spaces', () => {
    const result = articleSchema.safeParse({
      id: 'bad-slug',
      title: 'Bad Slug',
      slug: 'Items/Bad Slug',
      type: 'item',
      description: 'Invalid slug test.',
      category: ['items'],
      tags: [],
      gameVersions: ['26.3'],
      status: 'published',
      updatedAt: '2026-12-19',
      itemId: 'trip_monogatari:bad',
    });
    expect(result.success).toBe(false);
  });

  it('rejects missing required type-specific fields', () => {
    const result = articleSchema.safeParse({
      id: 'missing-hp',
      title: 'Boss Without HP',
      slug: 'bosses/missing-hp',
      type: 'boss',
      description: 'Missing health.',
      category: ['bosses'],
      tags: [],
      gameVersions: ['26.3'],
      status: 'published',
      updatedAt: '2026-12-19',
      entityId: 'trip_monogatari:x',
      bossTier: 'MINI_BOSS',
      bossTierLabel: 'Mini Boss',
    });
    expect(result.success).toBe(false);
  });
});
