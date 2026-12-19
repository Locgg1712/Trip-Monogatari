export interface CategoryDef {
  id: string;
  label: string;
  shortLabel: string;
  description: string;
  icon: string;
  parent?: string;
  order: number;
  featured?: boolean;
}

export const CATEGORIES: CategoryDef[] = [
  {
    id: 'getting-started',
    label: 'Bắt Đầu (Getting Started)',
    shortLabel: 'Bắt Đầu',
    description: 'Lộ trình tân thủ, yêu cầu hệ thống, cài đặt Paper 26.3 và kiến trúc dự án.',
    icon: 'compass',
    order: 1,
    featured: true,
  },
  {
    id: 'world',
    label: 'Thế Giới (World)',
    shortLabel: 'Thế Giới',
    description: 'Quần xã sinh vật (Terralith, Incendium, Stellarity × Nullscape, Spirit Realm) và công trình phiêu lưu.',
    icon: 'globe',
    order: 2,
    featured: true,
  },
  {
    id: 'biomes',
    label: 'Quần Xã (Biomes)',
    shortLabel: 'Biomes',
    description: 'Các vùng đất Overworld, Nether, The End và Spirit Realm.',
    icon: 'trees',
    parent: 'world',
    order: 21,
  },
  {
    id: 'structures',
    label: 'Công Trình (Structures)',
    shortLabel: 'Structures',
    description: 'Đấu trường La Mã Tremorzilla, Làng Ếch Đầm Lầy, Hầm Ngục & Thánh Địa Tứ Nguyên Tố.',
    icon: 'castle',
    parent: 'world',
    order: 22,
  },
  {
    id: 'items',
    label: 'Vật Phẩm (Items)',
    shortLabel: 'Vật Phẩm',
    description: 'Toàn bộ vũ khí, giáp WHQ V2, cổ vật, 16 Mắt Ender 3D, công cụ và vật phẩm sinh tồn.',
    icon: 'sword',
    order: 3,
    featured: true,
  },
  {
    id: 'weapons',
    label: 'Vũ Khí & Pháp Khí',
    shortLabel: 'Vũ Khí',
    description: '24 phần thưởng Boss V2, vũ khí WHQ và trang bị chiến đấu.',
    icon: 'swords',
    parent: 'items',
    order: 31,
  },
  {
    id: 'armor',
    label: 'Giáp Trụ (Armor)',
    shortLabel: 'Giáp Trụ',
    description: '3 bộ giáp Warden/Hell/Quartz V2, Scuba Gear và Mũ Lông Gấu Mèo.',
    icon: 'shield',
    parent: 'items',
    order: 32,
  },
  {
    id: 'tools',
    label: 'Công Cụ & Tiện Ích',
    shortLabel: 'Công Cụ',
    description: 'Cúp nguyên tố, La Bàn Thiên Nhiên, XP Tome, Ba Lô 3D và Cần Câu.',
    icon: 'pickaxe',
    parent: 'items',
    order: 33,
  },
  {
    id: 'accessories',
    label: 'Cổ Vật & Di Vật Curios',
    shortLabel: 'Cổ Vật',
    description: '16 Cổ Vật Trip Monogatari và 6 Di Vật Boss gắn vào 6 ô Curios.',
    icon: 'gem',
    parent: 'items',
    order: 34,
  },
  {
    id: 'materials',
    label: 'Nguyên Liệu & 16 Mắt Ender',
    shortLabel: 'Nguyên Liệu',
    description: '16 Mắt Ender 3D, Lõi WHQ, Smithing Template và nguyên liệu Wildlife.',
    icon: 'sparkles',
    parent: 'items',
    order: 35,
  },
  {
    id: 'consumables',
    label: 'Tiêu Hao & Bùa Hộ Mệnh',
    shortLabel: 'Tiêu Hao',
    description: 'Mũi tên đặc biệt Archer\'s Paradox và 3 Bùa Hộ Mệnh More Totems.',
    icon: 'flask',
    parent: 'items',
    order: 36,
  },
  {
    id: 'blocks',
    label: 'Khối & Bàn Tế (Blocks)',
    shortLabel: 'Khối',
    description: 'Bàn Tế Rèn 3D, Waystone Lodestone, Bệ Triệu Hồi Boss và Khung Cổng The End.',
    icon: 'box',
    order: 4,
    featured: true,
  },
  {
    id: 'entities',
    label: 'Sinh Vật & Boss (Entities)',
    shortLabel: 'Sinh Vật',
    description: '20 Boss 3D chạy 100% Datapack Boss Engine, Wildlife, Ribbits, Linh Thể và Rồng Ender.',
    icon: 'skull',
    order: 5,
    featured: true,
  },
  {
    id: 'bosses',
    label: '20 Boss 3D',
    shortLabel: 'Bosses',
    description: 'Danh mục 20 Boss Encounter (22 rig item_display) kèm phase, chiêu thức, chiến thuật và loot.',
    icon: 'crown',
    parent: 'entities',
    order: 51,
  },
  {
    id: 'mobs',
    label: 'Sinh Vật, Wildlife & Linh Thể',
    shortLabel: 'Mobs',
    description: 'Raccoon, Seagull, Crow, 5 nghề Ếch Ribbits, biến thể Creeper/Enderman, 4 Linh Thể & Hộ Vệ.',
    icon: 'paw',
    parent: 'entities',
    order: 52,
  },
  {
    id: 'combat',
    label: 'Chiến Đấu (Combat)',
    shortLabel: 'Chiến Đấu',
    description: 'Cơ chế Boss V3, Scaling đa người chơi, Phase Gate, Parry/Interrupt và xếp hạng vũ khí.',
    icon: 'flame',
    order: 6,
    featured: true,
  },
  {
    id: 'crafting',
    label: 'Chế Tạo & Công Thức (Recipes)',
    shortLabel: 'Công Thức',
    description: 'Công thức Bàn Chế Tạo 3×3, Bàn Tế Rèn 3D và nhân bản Smithing Template.',
    icon: 'hammer',
    order: 7,
    featured: true,
  },
  {
    id: 'mechanics',
    label: 'Cơ Chế Gameplay (Mechanics)',
    shortLabel: 'Cơ Chế',
    description: 'Tứ Nguyên Tố V3.0, 8 Tộc × 9 Nguyên Tố, 5 Nghề, Curios, Câu Cá V2, SOL và Mod Wave 1–2.',
    icon: 'cog',
    order: 8,
    featured: true,
  },
  {
    id: 'guides',
    label: 'Hướng Dẫn (Guides)',
    shortLabel: 'Hướng Dẫn',
    description: 'Hướng dẫn lộ trình chơi, cài đặt server Paper 26.3, săn Boss và thành tựu.',
    icon: 'book',
    order: 9,
    featured: true,
  },
  {
    id: 'technical',
    label: 'Kỹ Thuật & Lịch Sử (Technical)',
    shortLabel: 'Kỹ Thuật',
    description: 'Changelog, danh mục 31 Datapack, lệnh tham chiếu, kiến trúc Zero-Shader và quy chuẩn biên tập.',
    icon: 'code',
    order: 10,
    featured: true,
  },
];

export const CATEGORY_MAP = new Map<string, CategoryDef>(
  CATEGORIES.map((c) => [c.id, c])
);

export const VALID_CATEGORY_IDS = new Set(CATEGORIES.map((c) => c.id));

export function getCategory(id: string): CategoryDef | undefined {
  return CATEGORY_MAP.get(id);
}

export function getTopLevelCategories(): CategoryDef[] {
  return CATEGORIES.filter((c) => !c.parent).sort((a, b) => a.order - b.order);
}

export function getChildCategories(parentId: string): CategoryDef[] {
  return CATEGORIES.filter((c) => c.parent === parentId).sort((a, b) => a.order - b.order);
}
