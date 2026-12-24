export interface NavLinkItem {
  label: string;
  href: string;
  match?: string;
}

export const MAIN_NAV: NavLinkItem[] = [
  { label: 'Trang Chủ', href: '/', match: '/' },
  { label: '20 Boss 3D', href: '/category/bosses/', match: '/category/bosses' },
  { label: 'Vật Phẩm', href: '/category/items/', match: '/category/items' },
  { label: 'Cơ Chế', href: '/category/mechanics/', match: '/category/mechanics' },
  { label: 'Công Thức', href: '/category/crafting/', match: '/category/crafting' },
  { label: 'Hướng Dẫn', href: '/category/guides/', match: '/category/guides' },
  { label: 'Kỹ Thuật', href: '/category/technical/', match: '/category/technical' },
];

export interface SidebarSection {
  id: string;
  title: string;
  categoryId: string;
  links: { label: string; href: string }[];
}

export const SIDEBAR_SECTIONS: SidebarSection[] = [
  {
    id: 'getting-started',
    title: 'Bắt Đầu',
    categoryId: 'getting-started',
    links: [
      { label: 'Lộ Trình Tân Thủ A–Z', href: '/wiki/guides/lo-trinh-tan-thu/' },
      { label: 'Cài Đặt Paper 26.3', href: '/wiki/guides/cai-dat-server-paper-26-3/' },
      { label: 'Kiến Trúc Zero-Shader', href: '/wiki/mechanics/datapack-first/' },
    ],
  },
  {
    id: 'entities',
    title: 'Sinh Vật & Boss',
    categoryId: 'entities',
    links: [
      { label: 'Tất Cả 20 Boss 3D', href: '/category/bosses/' },
      { label: 'Sinh Vật & Linh Thể', href: '/category/mobs/' },
      { label: 'Cơ Chế Chiến Đấu V3', href: '/wiki/mechanics/boss-v3/' },
    ],
  },
  {
    id: 'items',
    title: 'Vật Phẩm & Trang Bị',
    categoryId: 'items',
    links: [
      { label: 'Vũ Khí & Pháp Khí', href: '/category/weapons/' },
      { label: 'Giáp Trụ (WHQ & Scuba)', href: '/category/armor/' },
      { label: 'Cổ Vật & Di Vật Curios', href: '/category/accessories/' },
      { label: '16 Mắt Ender & Nguyên Liệu', href: '/category/materials/' },
      { label: 'Công Cụ & Tiện Ích', href: '/category/tools/' },
      { label: 'Tiêu Hao & Bùa Hộ Mệnh', href: '/category/consumables/' },
    ],
  },
  {
    id: 'world',
    title: 'Thế Giới & Khối',
    categoryId: 'world',
    links: [
      { label: 'Quần Xã (Biomes)', href: '/category/biomes/' },
      { label: 'Công Trình (Structures)', href: '/category/structures/' },
      { label: '5 Thánh Địa & 20 Đấu Trường', href: '/wiki/structures/spirit-realm-sanctums/' },
      { label: 'Khối & Bàn Tế (Blocks)', href: '/category/blocks/' },
    ],
  },
  {
    id: 'systems',
    title: 'Cơ Chế & Chế Tạo',
    categoryId: 'mechanics',
    links: [
      { label: 'Tứ Nguyên Tố V3.0', href: '/wiki/mechanics/four-elements/' },
      { label: '5 Chức Nghiệp Độc Lập', href: '/wiki/mechanics/5-classes/' },
      { label: '26 Phù Phép Mới', href: '/wiki/mechanics/26-enchants/' },
      { label: 'Sinh Tồn & Waystones', href: '/wiki/mechanics/survival-waystones/' },
      { label: 'WHQ V2 & Bàn Tế Rèn 3D', href: '/wiki/mechanics/whq-v2/' },
      { label: 'Câu Cá V2 & SOL', href: '/wiki/mechanics/fishing-v2-sol/' },
      { label: 'Tất Cả 36 Công Thức', href: '/category/crafting/' },
    ],
  },
  {
    id: 'technical',
    title: 'Kỹ Thuật & Cộng Đồng',
    categoryId: 'technical',
    links: [
      { label: 'Lịch Sử Phiên Bản', href: '/wiki/technical/changelog/' },
      { label: 'Danh Mục 31 Datapack', href: '/wiki/technical/danh-muc-31-datapack/' },
      { label: 'Bảng Lệnh Tham Chiếu', href: '/wiki/technical/bang-lenh-tham-chieu/' },
      { label: 'Quy Chuẩn Đóng Góp', href: '/wiki/technical/quy-chuan-bien-tap/' },
    ],
  },
];

export const POPULAR_SEARCHES = [
  'Luxtructosaurus',
  'Sunbreak',
  'Tremorzilla',
  'Warden',
  'Ender Eye',
  'Spirit Realm',
  'Ribbits',
  'Scuba',
];
