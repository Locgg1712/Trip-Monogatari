# 🎁 Cẩm Nang 5: Vật Phẩm (`Items`) & Bảng Rơi Đồ (`DropTables`)

> [← Quay lại Mục lục](00_MUC_LUC_VA_FREE_VS_PREMIUM.md) · Tổng hợp đầy đủ mảng `物品/`: `物品.md`, `掉落.md`, `选项.md`, `原版属性.md`, `状态效果.md`, `附魔.md`.

---

## 1. Cấu Trúc Vật Phẩm Mythic (`物品.md` & `选项.md`)

Đặt trong `plugins/MythicMobs/Items/*.yml`. Hai khóa bắt buộc là **`<TenNoiBo>:`** (không khoảng trắng, không thuần số, tránh `:`) và **`Id:`** (phải viết đúng chữ hoa `Id`, không viết `ID`).

```yaml
ExampleBossSword:
  Id: NETHERITE_SWORD
  Display: '&6&lKiếm Thử Nghiệm'   # Hỗ trợ mã hex <#FFAA00> và <gradient:#A:#B>...</gradient>
  Model: 1001                        # CustomModelData (1.14+)
  Amount: 1
  Lore:
    - '&7Vũ khí ví dụ trong MythicMobs'
    - '&cSát thương: +{10-15}'        # Cho phép khoảng ngẫu nhiên {min-max}
  Enchantments:
    - DAMAGE_ALL:5                   # Tên Bukkit viết HOA (xem bảng mục 3)
    - DURABILITY:3
    - MENDING:1
  Attributes:
    MAINHAND:
      Damage: 12
      AttackSpeed: -2.4
  Hide:
    - ATTRIBUTES
    - UNBREAKABLE
  Options:
    Unbreakable: true
    HideFlags: true
    PreventStacking: true
    Placeable: false
```

### Lưu ý quan trọng trong `Options:` (`选项.md`)
- `AppendType: true` (mặc định): Gắn NBT `MYTHIC_ITEM` để phân biệt với đồ thường (không thể stack với đồ vanilla và không giao dịch dân làng được).
- Đầu người (`PLAYER_HEAD`): dùng `Options.Player: <Tên>` hoặc `Options.SkinTexture: <Base64Value>`.
- Đồ nhuộm màu (Giáp da / Banner): `Options.Color: 255,0,128` hoặc ngẫu nhiên `0to255 10to255 20to255`.
- Pháo hoa (`FIREWORK_ROCKET`): đặt mục `Firework:` ngang hàng `Options:` (`Colors`, `FadeColors`, `Flicker: true`, `Trail: true`).
- Thuộc tính Vanilla (`Attributes:` trong `原版属性.md`): Đặt dưới slot **VIẾT HOA**: `ALL`, `MAINHAND`, `OFFHAND`, `HEAD`, `CHEST`, `LEGS`, `FEET`. Các chỉ số: `AttackSpeed`, `Armor`, `ArmorToughness`, `Damage`, `Health`, `Luck`, `KnockbackResistance` (`99%`), `MovementSpeed`.

---

## 2. Danh Sách Hiệu Ứng Thuốc (`PotionEffects` trong `状态效果.md`)

Dùng cho `Id: potion` / `tipped_arrow` hoặc mechanic `potion{type=...;duration=60;level=1}`:

| Tên Bukkit (viết HOA) | Hiệu ứng | Ghi chú thông số |
|---|---|---|
| `SPEED` / `SLOW` | Tốc độ / Chậm chạp | `±20%` tốc chạy mỗi cấp |
| `FAST_DIGGING` / `SLOW_DIGGING` | Haste / Mining Fatigue | `±10%` tốc đánh, `±20%` tốc đào mỗi cấp |
| `INCREASE_DAMAGE` / `WEAKNESS` | Sức mạnh / Yếu đuối | `+3` / `-4` damage cận chiến mỗi cấp |
| `DAMAGE_RESISTANCE` | Kháng sát thương | **`-20%` sát thương nhận vào mỗi cấp** (`lv 4 = 100%` miễn!) |
| `REGENERATION` / `POISON` / `WITHER` | Hồi máu / Độc / Héo | Poison trừ tối đa xuống 0.5 tim; Wither có thể gây tử vong |
| `HEAL` / `HARM` | Hồi tức thì / Sát thương tức thì | Tính `2 × 2^level` (Heal) và `3 × 2^level` (Harm); đảo tác dụng lên Undead |
| `ABSORPTION` / `HEALTH_BOOST` | Tim vàng / Tăng máu tối đa | `+2` tim mỗi cấp |
| `JUMP` / `LEVITATION` / `SLOW_FALLING` | Nhảy cao / Bay lơ lửng / Rơi chậm | — |
| `FIRE_RESISTANCE` / `WATER_BREATHING` / `CONDUIT_POWER` / `DOLPHINS_GRACE` | Kháng lửa / Thở nước / Bơi nhanh | — |
| `NIGHT_VISION` / `BLINDNESS` / `DARKNESS` | Nhìn đêm / Mù / Bóng tối | `DARKNESS` thêm ở `1.18+` |
| `GLOWING` / `INVISIBILITY` | Phát sáng viền / Tàng hình | Viền phát sáng xuyên block |
| `LUCK` / `UNLUCK` / `SATURATION` / `HUNGER` | May mắn / Xui xẻo / No / Đói | — |

---

## 3. Danh Sách Phù Phép Bukkit (`Enchantments` trong `附魔.md`)

Tên Bukkit trong MythicMobs có thể khác tên Vanilla 1.21+:
- **Vũ khí cận chiến:** `DAMAGE_ALL` (Sharpness), `DAMAGE_UNDEAD` (Smite), `DAMAGE_ARTHROPODS` (Bane of Arthropods), `KNOCKBACK`, `FIRE_ASPECT`, `LOOT_BONUS_MOBS` (Looting), `SWEEPING_EDGE`.
- **Cung / Nỏ / Đinh ba:** `ARROW_DAMAGE` (Power), `ARROW_KNOCKBACK` (Punch), `ARROW_FIRE` (Flame), `ARROW_INFINITE` (Infinity), `MULTISHOT`, `PIERCING`, `QUICK_CHARGE`, `IMPALING`, `LOYALTY`, `RIPTIDE`, `CHANNELING`.
- **Giáp & Khiên:** `PROTECTION_ENVIRONMENTAL`, `PROTECTION_FIRE`, `PROTECTION_EXPLOSIONS`, `PROTECTION_PROJECTILE`, `PROTECTION_FALL` (Feather Falling), `OXYGEN` (Respiration), `WATER_WORKER` (Aqua Affinity), `DEPTH_STRIDER`, `FROST_WALKER`, `SOUL_SPEED`, `SWIFT_SNEAK`, `THORNS`, `BINDING_CURSE`.
- **Công cụ & Chung:** `DIG_SPEED` (Efficiency), `SILK_TOUCH`, `LOOT_BONUS_BLOCKS` (Fortune), `DURABILITY` (Unbreaking), `MENDING`, `VANISHING_CURSE`, `LUCK` (Luck of the Sea), `LURE`.

---

## 4. Hệ Thống Rơi Đồ & `DropTables` (`掉落.md`)

Định dạng mỗi dòng trong `Drops:` (nằm trong Mob hoặc `DropTables/*.yml`):
```yaml
- <loại_drop> <số_lượng> <tỉ_lệ_0_đến_1>
```
> **Mẹo số lượng thập phân (MM `4.14.2+`):** `5.4` nghĩa là rơi chắc chắn `5` cái + `40%` rơi thêm `1` cái!

### Các loại Drop hay dùng nhất trên Trip Monogatari
- `exp 120 1` — Kinh nghiệm.
- `<TenItemMythic> 1 0.25` — Vật phẩm Mythic (bỏ qua tiền tố `mythicdrop`).
- **`cmd{c="loot give <trigger.name> loot trip_monogatari:item/weapon/..."}`** — Gọi thẳng Loot Table chuẩn Vanilla 26.3 của Datapack (**cách đang dùng cho 20 Bảng Rơi Boss Trip Monogatari** — chú ý `cmd=` trong DropTable của MM 5.14 là **`cmd{c="..."}`**!).
- `mythicmob{type=<MobID>} 1 1` — Sinh thêm quái con khi chết.
- `<VatPhamVanilla>{name="...";lore="..."} 1 1` — Rơi nhanh đồ Vanilla tùy chỉnh tên/mô tả inline.

### Cấu trúc `DropTables` (Phát ngẫu nhiên có trọng số)
```yaml
TRIP_DROP_EXAMPLE:
  TotalItems: 2            # Tổng số dòng rơi; KHI ĐẶT TotalItems hoặc Min/MaxItems, số cuối mỗi dòng trở thành TRỌNG SỐ thay vì %!
  MinItems: 1
  MaxItems: 3
  BonusLevelItems: 0.5     # +0.5 món mỗi level mob
  BonusLuckItems: 1to2     # Cộng thêm theo chỉ số Luck của người giết
  Conditions:
    - biome ICE_PLAINS
  TriggerConditions:
    - isplayer true
  Drops:
    - DIAMOND 1 10         # Trọng số 10
    - EMERALD 1-2 20       # Trọng số 20
```
- **Quy tắc bắt buộc:** Một `DropTable` **không thể** gọi lồng một `DropTable` khác (nhưng `Mob.Drops:` có thể gọi nhiều `DropTable`). Và kẻ giết (`Killer`) vừa là `@Trigger` cho `~onDeath`, vừa là `@Trigger` cho `Drops`.
