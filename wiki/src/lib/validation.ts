import { z } from 'zod';

export const ARTICLE_TYPES = [
  'item',
  'block',
  'mob',
  'boss',
  'biome',
  'structure',
  'mechanic',
  'guide',
  'recipe',
] as const;

export const ARTICLE_STATUSES = [
  'draft',
  'review',
  'published',
  'deprecated',
] as const;

export const ORIGIN_VALUES = [
  'trip-monogatari',
  'stellarity',
  'incendium',
  'terralith',
  'dnt',
  'structory',
  'katter',
  'vanilla',
] as const;

export const RARITY_VALUES = [
  'common',
  'uncommon',
  'rare',
  'epic',
  'legendary',
] as const;

export const SLUG_REGEX = /^[a-z0-9]+(?:-[a-z0-9]+)*(?:\/[a-z0-9]+(?:-[a-z0-9]+)*)*$/;

export const sourceSchema = z.object({
  title: z.string().min(1),
  url: z.string().optional(),
  type: z.enum(['official', 'in-game', 'source-code', 'community', 'testing', 'other']),
  accessedAt: z.string().optional(),
  note: z.string().optional(),
});

export const galleryItemSchema = z.object({
  src: z.string().min(1),
  caption: z.string().min(1),
  alt: z.string().min(1),
  kind: z.enum(['gameplay', 'render', 'concept', 'texture', 'model-preview']),
  source: z.string().optional(),
  version: z.string().optional(),
});

export const lootEntrySchema = z.object({
  itemId: z.string().min(1),
  label: z.string().optional(),
  count: z.string().optional(),
  chance: z.string().optional(),
  condition: z.string().optional(),
  note: z.string().optional(),
  icon: z.string().optional(),
});

export const craftCellSchema = z.object({
  id: z.string().min(1),
  name: z.string().min(1),
  icon: z.string().nullable().optional(),
  color: z.string().optional(),
  short: z.string().optional(),
  articleSlug: z.string().optional(),
});

export const baseArticleFields = {
  id: z.string().min(1),
  title: z.string().min(1),
  slug: z.string().regex(SLUG_REGEX, 'Slug must be lowercase ASCII with hyphens and optional slashes'),
  description: z.string().min(1),
  summary: z.string().optional(),
  category: z.array(z.string().min(1)).min(1),
  tags: z.array(z.string().min(1)).default([]),
  origin: z.enum(ORIGIN_VALUES).default('trip-monogatari'),
  aliases: z.array(z.string().min(1)).optional(),
  icon: z.string().optional(),
  image: z.string().optional(),
  pixelArt: z.boolean().optional(),
  gallery: z.array(galleryItemSchema).optional(),
  gameVersions: z.array(z.string().min(1)).min(1),
  projectVersions: z.array(z.string().min(1)).optional(),
  resourcePackVersions: z.array(z.string().min(1)).optional(),
  status: z.enum(ARTICLE_STATUSES).default('published'),
  verification: z.enum(['implemented', 'tested', 'reference', 'proposed']).optional(),
  related: z.array(z.string().min(1)).optional(),
  sources: z.array(sourceSchema).optional(),
  createdAt: z.string().optional(),
  updatedAt: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'updatedAt must use YYYY-MM-DD'),
  authors: z.array(z.string().min(1)).optional(),
  tier: z.string().optional(),
};

export const itemSchema = z.object({
  ...baseArticleFields,
  type: z.literal('item'),
  itemId: z.string().min(1),
  itemCategory: z.string().optional(),
  rarity: z.enum(RARITY_VALUES).optional(),
  curioSlot: z.string().optional(),
  baseMaterial: z.string().optional(),
  stackSize: z.number().int().positive().optional(),
  maxDurability: z.number().int().positive().optional(),
  cooldown: z.number().positive().optional(),
  stats: z.object({
    damage: z.number().optional(),
    attackSpeed: z.number().optional(),
    reach: z.number().optional(),
    armor: z.number().optional(),
    toughness: z.number().optional(),
    knockbackResistance: z.number().optional(),
    miningSpeed: z.number().optional(),
    luck: z.number().optional(),
  }).optional(),
  ability: z.object({
    name: z.string().min(1),
    trigger: z.string().optional(),
    description: z.string().min(1),
  }).optional(),
  flavor: z.string().optional(),
  obtaining: z.array(z.object({
    method: z.string().min(1),
    description: z.string().optional(),
    sourceId: z.string().optional(),
    chance: z.string().optional(),
  })).optional(),
  recipes: z.array(z.string().min(1)).optional(),
  dropsFrom: z.array(z.string().min(1)).optional(),
  usedIn: z.array(z.string().min(1)).optional(),
  craftGrid: z.array(craftCellSchema.nullable()).length(9).optional(),
  craftNote: z.string().optional(),
  craftStation: z.string().optional(),
});

export const blockSchema = z.object({
  ...baseArticleFields,
  type: z.literal('block'),
  blockId: z.string().min(1),
  hardness: z.number().optional(),
  resistance: z.number().optional(),
  luminance: z.number().optional(),
  tool: z.string().optional(),
  requiresTool: z.boolean().optional(),
  drops: z.array(lootEntrySchema).optional(),
  generation: z.array(z.string()).optional(),
  variants: z.array(z.string()).optional(),
});

export const mobSchema = z.object({
  ...baseArticleFields,
  type: z.literal('mob'),
  entityId: z.string().min(1),
  health: z.number().positive().optional(),
  armor: z.number().optional(),
  damage: z.number().optional(),
  movementSpeed: z.number().optional(),
  hostility: z.enum(['passive', 'neutral', 'hostile']).optional(),
  spawnLocations: z.array(z.string()).optional(),
  behavior: z.array(z.string()).optional(),
  abilities: z.array(z.string()).optional(),
  drops: z.array(lootEntrySchema).optional(),
  resistances: z.array(z.string()).optional(),
  weaknesses: z.array(z.string()).optional(),
  taming: z.string().optional(),
  rigInfo: z.string().optional(),
});

export const bossSchema = z.object({
  ...baseArticleFields,
  type: z.literal('boss'),
  entityId: z.string().min(1),
  modelId: z.string().optional(),
  bossTier: z.enum(['MINI_BOSS', 'DUNGEON_BOSS', 'RAID_BOSS', 'WORLD_BOSS']),
  bossTierLabel: z.string().min(1),
  health: z.number().positive(),
  damage: z.number().positive().optional(),
  armor: z.number().optional(),
  movementSpeed: z.number().optional(),
  knockbackResistance: z.number().optional(),
  fireImmune: z.boolean().optional(),
  arena: z.string().optional(),
  spawnMode: z.enum(['SANCTUARY_ALTAR', 'STRUCTURE_GUARDIAN', 'NATURAL']).optional(),
  summonMethod: z.string().optional(),
  summonRelic: z.string().optional(),
  summonRelicIcon: z.string().optional(),
  summonGrid: z.array(craftCellSchema.nullable()).length(9).optional(),
  trophy: z.string().optional(),
  eyeDropId: z.string().optional(),
  signatureWeaponId: z.string().optional(),
  v3Signature: z.string().optional(),
  phases: z.array(z.object({
    name: z.string().min(1),
    trigger: z.string().optional(),
    description: z.string().min(1),
    abilities: z.array(z.string()).optional(),
  })).optional(),
  attacks: z.array(z.object({
    name: z.string().min(1),
    id: z.string().optional(),
    type: z.string().optional(),
    damage: z.number().optional(),
    radius: z.number().optional(),
    cooldown: z.number().optional(),
    description: z.string().min(1),
    counter: z.string().optional(),
  })).optional(),
  lootTable: z.array(lootEntrySchema).optional(),
  rewards: z.array(z.string()).optional(),
  strategies: z.array(z.string()).optional(),
});

export const biomeSchema = z.object({
  ...baseArticleFields,
  type: z.literal('biome'),
  biomeId: z.string().min(1),
  dimension: z.string().min(1),
  biomeCount: z.string().optional(),
  temperature: z.number().optional(),
  precipitation: z.string().optional(),
  terrain: z.string().optional(),
  generation: z.array(z.string()).optional(),
  surfaceBlocks: z.array(z.string()).optional(),
  vegetation: z.array(z.string()).optional(),
  entities: z.array(z.string()).optional(),
  structures: z.array(z.string()).optional(),
});

export const structureSchema = z.object({
  ...baseArticleFields,
  type: z.literal('structure'),
  structureId: z.string().min(1),
  dimension: z.string().min(1),
  dimensions: z.string().optional(),
  biomes: z.array(z.string()).optional(),
  bosses: z.array(z.string()).optional(),
  mobs: z.array(z.string()).optional(),
  lootTable: z.array(lootEntrySchema).optional(),
});

export const mechanicSchema = z.object({
  ...baseArticleFields,
  type: z.literal('mechanic'),
  systemOwner: z.enum(['datapack', 'plugin-kernel', 'hybrid', 'external']).optional(),
  commands: z.array(z.object({
    command: z.string().min(1),
    role: z.string().optional(),
    description: z.string().min(1),
  })).optional(),
  keyStats: z.array(z.object({
    label: z.string().min(1),
    value: z.string().min(1),
  })).optional(),
});

export const guideSchema = z.object({
  ...baseArticleFields,
  type: z.literal('guide'),
  difficulty: z.enum(['beginner', 'intermediate', 'advanced', 'admin']).optional(),
  prerequisites: z.array(z.string()).optional(),
  keyStats: z.array(z.object({
    label: z.string().min(1),
    value: z.string().min(1),
  })).optional(),
});

export const recipeSchema = z.object({
  ...baseArticleFields,
  type: z.literal('recipe'),
  recipeId: z.string().min(1),
  recipeType: z.enum(['crafting', 'smelting', 'brewing', 'special']),
  station: z.string().min(1),
  isCustomStation: z.boolean().optional(),
  ingredients: z.array(z.object({
    itemId: z.string().min(1),
    label: z.string().min(1),
    count: z.number().int().positive(),
    articleId: z.string().optional(),
  })).min(1),
  result: z.object({
    itemId: z.string().min(1),
    label: z.string().min(1),
    count: z.number().int().positive(),
    icon: z.string().optional(),
    articleId: z.string().optional(),
  }),
  grid: z.array(craftCellSchema.nullable()).length(9).optional(),
  conditions: z.array(z.string()).optional(),
});

export const articleSchema = z.discriminatedUnion('type', [
  itemSchema,
  blockSchema,
  mobSchema,
  bossSchema,
  biomeSchema,
  structureSchema,
  mechanicSchema,
  guideSchema,
  recipeSchema,
]);

export type ArticleData = z.infer<typeof articleSchema>;
export type Source = z.infer<typeof sourceSchema>;
export type GalleryItem = z.infer<typeof galleryItemSchema>;
export type LootEntry = z.infer<typeof lootEntrySchema>;
export type CraftCell = z.infer<typeof craftCellSchema>;
export type OriginKey = (typeof ORIGIN_VALUES)[number];
export type ArticleType = (typeof ARTICLE_TYPES)[number];
export type ArticleStatus = (typeof ARTICLE_STATUSES)[number];
