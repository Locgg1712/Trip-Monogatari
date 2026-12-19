/* ==========================================================================
   Trip Monogatari Wiki — Dark Fantasy Encyclopedia Engine (Wiki.gg Style)
   Modeled on EndlessTraveler Wiki.gg Layout • 100% Individual 3D Renders & Icons
   ========================================================================== */
(function () {
  "use strict";

  const DATA = window.TM_WIKI_DATA;
  const appEl = document.getElementById("appContent");
  if (!DATA) {
    appEl.innerHTML =
      '<div class="callout warn"><h4>Không tải được data.js</h4><p>Hãy đảm bảo file <code>data.js</code> nằm cùng thư mục với <code>index.html</code>.</p></div>';
    return;
  }

  const NAV_GROUPS = [
    {
      label: "Điều Hướng",
      items: [
        { id: "portal", label: "Trang Chính", badge: "Portal" },
        { id: "guide", label: "Lộ Trình Tân Thủ A–Z", badge: "5 Giai Đoạn" },
      ],
    },
    {
      label: "Trip Monogatari RPG",
      items: [
        { id: "races", label: "8 Tộc & 9 Nguyên Tố", badge: `${DATA.meta.counts.raceCombos || 72} Kết Hợp` },
        { id: "elements", label: "Tứ Nguyên Tố & 5 Nghề", badge: "V3.0" },
        { id: "bosses", label: "20 Boss 3D & Scaling", badge: DATA.meta.counts.bosses },
        { id: "weapons", label: "24 Phần Thưởng Boss V2", badge: "V2 Balance" },
        { id: "whq", label: "3 Bộ Giáp WHQ V2", badge: "23 Món" },
        { id: "wave1", label: "Mod Wave 1 & QoL", badge: "8 Món + 5 QoL" },
        { id: "tierlist", label: "Xếp Hạng Vũ Khí (Tier S+)", badge: `${DATA.meta.counts.tierTotal} Món` },
        { id: "artifacts", label: "Cổ Vật & Phụ Kiện", badge: `${DATA.meta.counts.artifacts} Món` },
        { id: "eyes", label: "16 Mắt Ender 3D", badge: "12/16 Mở" },
        { id: "fishing", label: "SOL & Câu Cá 3 Chiều", badge: `${DATA.meta.counts.fish} Cá` },
        { id: "quests", label: "Thành Tựu (Phím L)", badge: `${DATA.meta.counts.quests} Mốc` },
      ],
    },
    {
      label: "Thế Giới & Triển Khai",
      items: [
        { id: "worldgen", label: `Thế Giới & ${DATA.meta.counts.datapacks || 31} Datapack`, badge: "26.3" },
        { id: "install", label: "Cài Đặt & Credits", badge: "4 Bước" },
      ],
    },
  ];

  const ALL_SECTIONS = NAV_GROUPS.flatMap((g) => g.items);

  const state = {
    section: "portal",
    globalQuery: "",
    bossTier: "ALL",
    bossQuery: "",
    calcBossId: DATA.bosses.find((b) => b.id === "luxtructosaurus")?.id || DATA.bosses[0].id,
    calcPlayers: 3,
    selectedRaceId: (DATA.races && DATA.races[0]?.id) || "HUMAN",
    selectedElementId: (DATA.elements && DATA.elements[0]?.id) || "FIRE",
    weaponTier: "ALL",
    weaponCat: "ALL",
    weaponQuery: "",
    tierRank: "ALL",
    tierSource: "ALL",
    tierQuery: "",
    artifactSlot: "ALL",
    artifactSource: "ALL",
    fishZone: "ALL",
    questTab: "TM_ALL",
    questQuery: "",
    worldPack: "ALL",
    checkedEyes: loadCheckedEyes(),
  };

  function loadCheckedEyes() {
    try {
      const raw = localStorage.getItem("tm_wiki_eyes_v2");
      return raw ? new Set(JSON.parse(raw)) : new Set();
    } catch (_) {
      return new Set();
    }
  }
  function saveCheckedEyes() {
    try {
      localStorage.setItem("tm_wiki_eyes_v2", JSON.stringify([...state.checkedEyes]));
    } catch (_) {}
  }

  try {
    const savedTheme = localStorage.getItem("tm_wiki_theme");
    if (savedTheme === "light" || savedTheme === "dark") {
      document.documentElement.setAttribute("data-theme", savedTheme);
    }
  } catch (_) {}

  const esc = (v) =>
    String(v ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");

  const fmt = (n) => {
    const x = Number(n || 0);
    return Number.isInteger(x)
      ? x.toLocaleString("vi-VN")
      : x.toLocaleString("vi-VN", { maximumFractionDigits: 1 });
  };

  function tierBadgeClass(tierKey) {
    if (tierKey === "WORLD_BOSS") return "crimson";
    if (tierKey === "RAID_BOSS") return "gold";
    if (tierKey === "DUNGEON_BOSS") return "burgundy";
    return "steel";
  }

  function weaponTierClass(tier) {
    if (tier >= 5) return "crimson";
    if (tier === 4) return "burgundy";
    if (tier === 3) return "gold";
    if (tier === 2) return "steel";
    return "emerald";
  }

  function itemSlot(icon, alt, size = "", pixelated = false) {
    if (!icon) return `<div class="item-slot ${size}"><span>✦</span></div>`;
    return `<div class="item-slot ${size}"><img class="${pixelated ? "px-icon" : ""}" src="${esc(icon)}" alt="${esc(alt)}" loading="lazy" /></div>`;
  }

  function renderCraftingGui(grid, resultIcon, resultName, noteText = "") {
    if (!grid || !grid.length) return "";
    return `
      <div>
        <div class="mc-craft-wrap" title="Công thức Bàn Chế Tạo 3×3">
          <div class="mc-grid-3x3">
            ${grid
              .map((cell) =>
                cell
                  ? `<div class="mc-slot filled" data-tip="${esc(cell.name)}" title="${esc(cell.name)}">${
                      cell.icon
                        ? `<img class="px-icon mc-ing-img" src="${esc(cell.icon)}" alt="${esc(cell.name)}" loading="lazy" />`
                        : `<span style="color:${esc(cell.color)}">${esc(cell.short)}</span>`
                    }</div>`
                  : `<div class="mc-slot"></div>`
              )
              .join("")}
          </div>
          <div class="mc-arrow">➔</div>
          <div class="mc-slot out" data-tip="${esc(resultName)}" title="${esc(resultName)}">
            ${resultIcon ? `<img src="${esc(resultIcon)}" width="38" height="38" style="object-fit:contain" alt="${esc(resultName)}" loading="lazy" />` : "✦"}
          </div>
        </div>
        ${noteText ? `<div class="mc-unlock-note">${noteText}</div>` : ""}
      </div>`;
  }

  function renderGallery(gallery) {
    if (!gallery || !gallery.length) return "";
    return `
      <div class="wiki-gallery">
        ${gallery
          .map(
            (g) => `
          <figure class="gallery-card" style="margin:0" data-lightbox-src="${esc(g.src)}" data-lightbox-caption="${esc(g.caption)}">
            <img src="${esc(g.src)}" alt="${esc(g.caption)}" loading="lazy" />
            <figcaption class="gallery-caption">${esc(g.caption)}</figcaption>
          </figure>`
          )
          .join("")}
      </div>`;
  }

  function breadcrumbs(label) {
    return `<div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> <span>›</span> <span>${esc(label)}</span></div>`;
  }

  function renderNavboxAndFooter() {
    return `
      <div class="wiki-navbox">
        <div class="wiki-navbox-head">Bách Khoa Toàn Thư Trip Monogatari • PaperMC 26.3 (100% Vanilla Client)</div>
        <div class="wiki-navbox-row">
          <div class="wiki-navbox-key">Nội Dung RPG Cốt Lõi</div>
          <div class="wiki-navbox-val">
            <a href="#guide" data-nav="guide">Lộ Trình Tân Thủ A–Z</a>
            <a href="#races" data-nav="races">8 Tộc &amp; 9 Nguyên Tố (72 Kết Hợp)</a>
            <a href="#bosses" data-nav="bosses">20 Boss 3D &amp; Party Scaling</a>
            <a href="#weapons" data-nav="weapons">24 Thần Binh 3D (24 Kỹ Năng)</a>
            <a href="#tierlist" data-nav="tierlist">Xếp Hạng 50 Vũ Khí Toàn Server (Tier S+)</a>
            <a href="#artifacts" data-nav="artifacts">16 Cổ Vật &amp; 6 Ô Curios</a>
            <a href="#eyes" data-nav="eyes">16 Mắt Ender 3D (12/16 Mở Cổng)</a>
            <a href="#fishing" data-nav="fishing">40 Món SOL &amp; 16 Cá 2 Chiều</a>
            <a href="#quests" data-nav="quests">5 Chương Nhiệm Vụ</a>
          </div>
        </div>
        <div class="wiki-navbox-row">
          <div class="wiki-navbox-key">Thế Giới 26.3</div>
          <div class="wiki-navbox-val">
            <a href="#worldgen" data-nav="worldgen">Stellarity 6.0.1 × Nullscape</a>
            <a href="#worldgen" data-nav="worldgen">Terralith Overworld</a>
            <a href="#worldgen" data-nav="worldgen">Incendium Nether</a>
            <a href="#worldgen" data-nav="worldgen">Dungeons &amp; Taverns Overhauls</a>
            <a href="#worldgen" data-nav="worldgen">Structory · Hopo · Crop &amp; Kettle</a>
            <a href="#install" data-nav="install">Hướng Dẫn Cài Server &amp; Credits</a>
          </div>
        </div>
      </div>

      <footer class="wiki-sources-footer">
        <strong>Trip Monogatari Wiki (Paper 26.3):</strong>
        Mọi chỉ số Boss, 24 kỹ năng Thần Binh Zero-Tick, 16 Mắt Ender 3D, 16 Cổ Vật &amp; 40 món SOL được đồng bộ trực tiếp từ mã nguồn
        <a href="${esc(DATA.meta.repoUrl)}" target="_blank" rel="noopener">GitHub Trip-Monogatari</a>.
        Kiến trúc giao diện lấy cảm hứng từ Dark Fantasy Wiki.gg.
        <a href="#install" data-nav="install" style="margin-left:6px">Xem Cài Đặt &amp; Credits →</a>
      </footer>`;
  }

  // ==================== NAVIGATION ====================
  function navigate(sectionId) {
    if (!ALL_SECTIONS.some((s) => s.id === sectionId)) sectionId = "portal";
    state.section = sectionId;
    window.location.hash = sectionId;
    renderNav();
    renderMain();
    closeSidebarMobile();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderNav() {
    document.getElementById("navList").innerHTML = NAV_GROUPS.map(
      (g) => `
      <div class="rail-box" style="margin-bottom:8px">
        <div class="rail-box-head">${esc(g.label)}</div>
        <div class="rail-links">
          ${g.items
            .map(
              (s) => `
            <button class="nav-item ${state.section === s.id ? "active" : ""}" data-nav="${s.id}" type="button">
              <span>${esc(s.label)}</span>
              <span class="nav-badge">${esc(s.badge)}</span>
            </button>`
            )
            .join("")}
        </div>
      </div>`
    ).join("");

    const tabArt = document.getElementById("tabArticle");
    const tabWep = document.getElementById("tabWeapons");
    const tabIns = document.getElementById("tabInstall");
    if (tabArt && tabWep && tabIns) {
      const curLabel = ALL_SECTIONS.find((s) => s.id === state.section)?.label || "Trang Chính";
      tabArt.textContent = state.section === "portal" ? "Trang Chính" : curLabel;
      tabArt.setAttribute("data-nav", state.section);
      tabArt.classList.toggle("active", state.section !== "weapons" && state.section !== "install");
      tabWep.classList.toggle("active", state.section === "weapons");
      tabIns.classList.toggle("active", state.section === "install");
    }
  }

  // ==================== PAGE 1: PORTAL (ENDLESSTRAVELER WIKI.GG ARCHITECTURE) ====================
  function renderPortal() {
    const c = DATA.meta.counts;
    const contentTiles = [
      { nav: "races", icon: "assets/mc/emerald.png", title: "8 Tộc × 9 Nguyên Tố", sub: "72 Kết hợp · 1 Kỹ năng", px: true },
      { nav: "bosses", icon: "assets/bosses/luxtructosaurus.png", title: "20 Boss 3D", sub: "3 Phase · Scaling V1" },
      { nav: "weapons", icon: "assets/weapons/astral_void_blade.png", title: "24 Thần Binh 3D", sub: "24 Kỹ năng riêng" },
      { nav: "eyes", icon: "assets/icons/eyes/exotic_eye.png", title: "16 Mắt Ender 3D", sub: "12/16 Mở Cổng", px: true },
      { nav: "artifacts", icon: "assets/artifacts/royal_boss_helm.png", title: "Cổ Vật & Phụ Kiện", sub: `${c.artifacts} món · 6 Ô Curios` },
      { nav: "fishing", icon: "assets/icons/rods/neptunium_fishing_rod.png", title: "SOL & Câu Cá 3 Chiều", sub: `${c.fish} Cá · Tùy chọn`, px: true },
      { nav: "quests", icon: "assets/icons/eyes/magical_eye.png", title: "Thành Tựu Phím L", sub: `${c.quests} Thành tựu`, px: true },
      { nav: "worldgen", icon: "assets/media/logo_stellarity.png", title: "26 Datapack 26.3", sub: "3 Chiều Không Gian" },
    ];

    const packTiles = [
      { nav: "worldgen", logo: "assets/media/logo_stellarity.png", title: "Stellarity 6.0.1 × Nullscape", sub: "28 Biome The End · Cổng 170-tick đồng bộ 12 Mắt 3D" },
      { nav: "worldgen", logo: "assets/media/logo_terralith.png", title: "Terralith (Overworld)", sub: "95+ Quần xã mới · Núi lửa · Đảo bay · Hang tinh thể" },
      { nav: "worldgen", logo: "assets/media/logo_incendium.png", title: "Incendium (The Nether)", sub: "8 Quần xã 3D · Pháo đài Quỷ Lửa · Cá Dung Nham" },
      { nav: "worldgen", logo: "assets/media/logo_dnt.png", title: "Dungeons & Taverns + Overhauls", sub: "100+ Hầm ngục · Đền cổ · Ancient City · Dinh Thự" },
      { nav: "worldgen", logo: "assets/media/logo_structory.png", title: "Structory & Hopo Ruins", sub: "21 Ngọn tháp · Hầm mỏ sâu · Di tích đáy biển" },
      { nav: "guide", logo: "assets/weapons/lux_sunbreak_greatsword.png", title: "Lộ Trình Tân Thủ A–Z", sub: "Hướng dẫn chi tiết 5 giai đoạn từ phút đầu đến Trùm Cuối" },
    ];

    const featuredBossIds = ["luxtructosaurus", "void_worm", "tremorzilla", "forsaken"];
    const featuredBosses = featuredBossIds.map((id) => DATA.bosses.find((b) => b.id === id)).filter(Boolean);
    const featuredWeaponIds = ["lux_sunbreak_greatsword", "astral_void_blade", "shogun_muramasa", "holy_well_aegis"];
    const featuredWeapons = featuredWeaponIds.map((id) => DATA.weapons.find((w) => w.id === id)).filter(Boolean);
    const portalShots = DATA.worldgenShowcases.slice(0, 4).map((s) => s.gallery[0]).filter(Boolean);

    return `
      ${breadcrumbs("Trang Chính")}
      <div class="wiki-title-bar">
        <div>
          <h1>Trip Monogatari Wiki</h1>
          <p class="wiki-subtitle">Bách khoa toàn thư RPG cho <strong>PaperMC 26.3</strong> — 100% Vanilla Client, Zero-Shader, <strong>20 Boss 3D Datapack</strong> (không cần BetterModel/MythicMobs), WHQ V2, Tứ Nguyên Tố V3.0 &amp; 16 Mắt Ender 3D.</p>
        </div>
        <div class="badge-row">
          <span class="badge gold">Paper 26.3 • Java 25</span>
          <span class="badge emerald">100% Vanilla Client</span>
        </div>
      </div>

      <section class="portal-banner">
        <h2 class="hero-wordmark">TRIP MONOGATARI</h2>
        <div class="hero-ornament"></div>
        <p>Tái hiện trọn vẹn tinh hoa Modpack nhập vai phiêu lưu trên máy chủ Paper 26.3 nguyên bản: săn <strong>20 Boss 3D</strong> có 3 Phase &amp; Party Scaling, rèn <strong>24 Thần Binh 3D Zero-Tick</strong>, sưu tầm <strong>12/16 Mắt Ender 3D</strong> mở Cổng <strong>Stellarity × Nullscape</strong>, sưu tầm 40 món Ẩm Thực &amp; 28 loài Cá 3 chiều tùy chọn, và đeo <strong>6 Ô Curios</strong> (<strong>không giới hạn Máu &amp; Sát thương</strong>)!</p>
        <div class="portal-platform-links">
          <button type="button" data-nav="guide">🧭 Lộ Trình Người Chơi A–Z</button>
          <span>•</span>
          <button type="button" data-nav="bosses">🐉 Tra Cứu 20 Boss 3D</button>
          <span>•</span>
          <button type="button" data-nav="weapons">⚔️ 24 Thần Binh &amp; Kỹ Năng</button>
          <span>•</span>
          <button type="button" data-nav="tierlist">🏆 Xếp Hạng 50 Vũ Khí (Tier S+)</button>
          <span>•</span>
          <button type="button" data-nav="eyes">👁️ Checklist 16 Mắt Ender</button>
          <span>•</span>
          <a href="${esc(DATA.meta.repoUrl)}" target="_blank" rel="noopener">📦 GitHub Repository</a>
        </div>
      </section>

      <div class="wiki-section-bar">🧭 4 Nhánh Gameplay Song Song (Thiết Kế V2.1 — Không Khóa Chéo) ✦</div>
      <div class="grid-4" style="margin-bottom:14px">
        ${(DATA.gameplayBranches || [])
          .map(
            (br) => `
          <div class="card">
            <h3 style="color:${esc(br.color)};font-size:0.96rem">${esc(br.title)}</h3>
            <p style="margin:6px 0;font-size:0.82rem;color:var(--text-muted);line-height:1.55">${esc(br.summary)}</p>
            <div class="sub-id" style="color:var(--gold-bright)">✦ ${esc(br.rule)}</div>
          </div>`
          )
          .join("")}
      </div>

      <div class="wiki-section-bar">✦ Nội Dung Cốt Lõi (Content) ✦</div>
      <div class="content-strip">
        ${contentTiles
          .map(
            (t) => `
          <div class="content-tile" data-nav="${t.nav}">
            <div class="content-tile-img">
              <img class="${t.px ? "px-icon" : ""}" src="${esc(t.icon)}" alt="${esc(t.title)}" />
            </div>
            <div class="content-tile-title">${esc(t.title)}</div>
            <div class="content-tile-sub">${esc(t.sub)}</div>
          </div>`
          )
          .join("")}
      </div>

      <div class="wiki-section-bar">🐉 Tiêu Điểm Trùm Cuối &amp; Thần Binh 3D ✦</div>
      <div class="grid-4" style="margin-bottom:12px">
        ${featuredBosses
          .map(
            (b) => `
          <div class="card clickable" data-boss-modal="${esc(b.id)}">
            <div class="boss-card-stage" style="height:150px">
              <span class="badge ${tierBadgeClass(b.tierKey)} boss-tier-ribbon">${esc(b.tier.split("(")[0].trim())}</span>
              <span class="badge gold boss-hp-ribbon">${fmt(b.hp)} HP</span>
              <img src="${esc(b.icon)}" alt="${esc(b.title)}" loading="lazy" />
            </div>
            <h3>${esc(b.title)}</h3>
            <div class="sub-id">${esc(b.spawnNote)}</div>
          </div>`
          )
          .join("")}
      </div>
      <div class="grid-4" style="margin-bottom:16px">
        ${featuredWeapons
          .map(
            (w) => `
          <div class="card clickable" data-weapon-modal="${esc(w.id)}">
            <div class="card-title-row">
              ${itemSlot(w.icon, w.name, "lg")}
              <div style="min-width:0">
                <h3 style="color:${esc(w.color)}">${esc(w.name)}</h3>
                <div class="badge-row">
                  <span class="badge ${weaponTierClass(w.tier)}">Tier ${w.tier}</span>
                  <span class="badge gold">${esc(w.passiveName)}</span>
                </div>
              </div>
            </div>
            <div class="sub-id">${esc(w.passiveDesc)}</div>
          </div>`
          )
          .join("")}
      </div>

      <div class="portal-lower-grid">
        <div>
          <div class="wiki-section-bar" style="margin-top:0">❓ Câu Hỏi Thường Gặp (FAQ Tân Thủ)</div>
          <div class="faq-list">
            <div class="faq-item">
              <div class="faq-q">1. Người chơi có cần cài Mod hay OptiFine không?</div>
              <p class="faq-a"><strong>KHÔNG!</strong> Chỉ cần mở Minecraft Java <strong>Vanilla 26.3</strong> sạch, vào server và bấm Đồng Ý tải <strong>Unified Resource Pack</strong> tự động là thấy đủ 20 Boss 3D, 24 Thần Binh 3D &amp; 16 Mắt Ender 3D.</p>
            </div>
            <div class="faq-item">
              <div class="faq-q">2. Tại sao không chế tạo được Mắt Ender thường?</div>
              <p class="faq-a">Server áp dụng chuẩn <strong>End Remastered 1:1</strong>: bạn đi phiêu lưu, săn Boss hoặc chế tạo để gom <strong>bất kỳ 12 trong 16 Mắt Ender 3D khác nhau</strong>. Đủ 6/16 Mắt sẽ tự tặng Bản Đồ Stronghold!</p>
            </div>
            <div class="faq-item">
              <div class="faq-q">3. Cách triệu hồi World Boss, rèn Vũ Khí Boss 3D và đeo 6 Ô Cổ Vật?</div>
              <p class="faq-a"><strong>100% không cần lệnh!</strong> 14 Boss tự canh giữ công trình khổng lồ; 6 World Boss có <strong>Bàn Tế Triệu Hồi cố định tại Đền / Đấu Trường La Mã Cổ Đại Tremorzilla 51×23×37</strong> (chỉ cần ném Vật Phẩm Triệu Hồi lên bệ). Hạ Boss xong ném <strong>Sách Ấn Ký Trống</strong> lên Bàn Tế Rèn để nhận <strong>Thần Binh Cổ Thư</strong>, rồi ném Vũ Khí Nền + Trophy để rèn 3D (<strong>giữ nguyên Phù Phép</strong>). Đeo Cổ Vật qua <code>/trip curios</code>.</p>
            </div>
            <div class="faq-item">
              <div class="faq-q">4. Chết có bị mất đồ không? Máu &amp; Sát thương từ 6 Ô Curios có bị giới hạn không?</div>
              <p class="faq-a">Đồ được giữ an toàn trong <strong>Bia Mộ 3D <code>GravesX</code> suốt 120 phút</strong> kèm Hologram, bảo vệ chủ mộ &amp; La bàn chỉ đường (chuột phải vào bia mộ hoặc gõ <code>/graves</code> / <code>/trip grave</code> để nhận lại 100% đồ + 75% EXP). Server đã <strong>bỏ cơ chế ăn món tăng máu (SOL)</strong> (40 món SOL chỉ còn tính sưu tầm &amp; thưởng EXP), đồng thời <strong>mở trần không giới hạn Máu tối đa &amp; Sát thương</strong> trên 6 Ô Curios (<code>/trip curios</code>)!</p>
            </div>
          </div>
        </div>

        <div>
          <div class="wiki-section-bar" style="margin-top:0">🌍 Thế Giới 26.3 &amp; Cẩm Nang</div>
          <div class="packs-grid">
            ${packTiles
              .map(
                (p) => `
              <div class="pack-tile" data-nav="${p.nav}">
                <img class="pack-logo sm" src="${esc(p.logo)}" alt="${esc(p.title)}" loading="lazy" />
                <div class="pack-tile-meta">
                  <div class="pack-tile-title">${esc(p.title)}</div>
                  <div class="pack-tile-sub">${esc(p.sub)}</div>
                </div>
              </div>`
              )
              .join("")}
          </div>
        </div>
      </div>

      <div class="wiki-section-bar">📸 Cảnh Quan Thế Giới Thực Tế (Nhấn Để Phóng To)</div>
      ${renderGallery(portalShots)}

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 2: PLAYER GUIDE A-Z ====================
  function renderGuide() {
    const stages = [
      {
        num: "Giai Đoạn 1",
        title: "Early Game — Sinh Tồn, Tích Máu & Câu Cá Overworld",
        badge: "Chương I & II.1",
        points: [
          "Mở <code>/trip character</code> (hoặc <code>/trip race</code>) để chọn 1 trong <strong>8 Tộc</strong> &amp; <strong>Thức Tỉnh 1/9 Nguyên Tố</strong> (dùng bằng <code>Shift + F</code> hoặc <code>/trip skill</code> — hoàn toàn tùy chọn, không ép buộc).",
          "Khám phá thế giới đại tu Terralith, Dungeons & Taverns, Towns & Towers; chặt nguyên cây nhanh với Timber & Fast Leaf Decay.",
          "Theo dõi thanh ActionBar <code>☀ °C | 💧 20/20 | [Nguyên Tố]</code>: uống Chai Nước / Sữa / Mật Ong hồi +8 nước; ăn Dưa/Táo/Quả mọng hồi +2 nước.",
          "Tìm hoặc craft <strong>Lodestone</strong> → <code>Shift + Chuột phải</code> lưu Waystone (tối đa 16 điểm, hồi chiêu 45s); khi chết đồ được giữ trong <strong>Bia Mộ 3D GravesX</strong> (chuột phải mộ hoặc <code>/graves</code>).",
          "Nhánh Lifestyle/SOL: sưu tầm <strong>40 món ăn SOL</strong> (24 Vanilla + 16 Cá) là mục tiêu tùy chọn thưởng EXP kỷ niệm (đã bỏ cộng máu tối đa), không khóa tiến trình săn Boss; <strong>Crop & Kettle v1.4</strong> giữ nguyên 100% cơ chế gốc.",
          "Nâng cấp Cần Câu Sắt → Kim Cương → <strong>Cần Hải Thần Neptunium</strong> (+4 Luck, 65% cá đặc sản).",
        ],
      },
      {
        num: "Giai Đoạn 2",
        title: "Early-Mid — Săn Mini-Boss, Nhặt Cổ Vật & Mặc 6 Ô Curios",
        badge: "Chương III.1–III.2",
        points: [
          "Ưu tiên săn <strong>Mimic (220 HP)</strong> trong Hầm ngục/Đền rừng: rơi <strong>100% Cổ Vật ngẫu nhiên</strong> + Mắt Rừng Rậm + Đoản Kiếm Răng Vàng đánh siêu nhanh & hồi máu!",
          "Tiếp tục hạ <strong>Royal Guard (320 HP)</strong> lấy Đại Khiên Tyr, <strong>Fair Challenger (360 HP)</strong> và <strong>Tam Tỷ Phù Thủy</strong>.",
          "Mở <code>/trip curios</code> lắp đầy 6 ô phụ kiện (Head / Necklace / Ring / Belt / Hands / Boots) để cộng giáp, máu, sát thương & tốc chạy.",
          "Hạ Boss → <strong>Bàn Tế Rèn Thần Binh</strong> tự mọc ngay tại chỗ + rơi <strong>Sách Ấn Ký Trống</strong>: ném sách lên Bàn Tế lấy <strong>Thần Binh Cổ Thư</strong> (đủ 24 công thức giống Stellarity), rồi ném Vũ Khí Nền + Chiến Lợi Phẩm Boss để rèn 3D (<strong>giữ nguyên 100% Phù Phép!</strong>).",
        ],
      },
      {
        num: "Giai Đoạn 3",
        title: "Mid Game — Nether Incendium, Cá Lửa & Boss Tier 2–3",
        badge: "Chương II.2–III.3",
        points: [
          "Nether nóng mặc định <code>48°C</code> (gây Yếu nếu thiếu Kháng Lửa) → Chế <strong>Cần Câu Dung Nham</strong> thả thẳng xuống hồ Lava câu 6 loài Cá Lửa!",
          "Tích trữ Cá Lửa làm thuốc buff di động: <strong>Blazefish</strong> (Kháng Lửa 45s), <strong>Obsidianfish</strong> (Kháng Sát Thương 30s), <strong>Magmacubefish</strong> (Sức Mạnh 30s), <strong>Soulsucker</strong> (Tốc Độ II 30s).",
          "Chinh phục Raid Boss & Dungeon Boss: Mega Knight, Redstone Golem, Grimgar, The Immortal, Blighted Marrow, Morbex, Magnetron, Farseer, Blazing Devil, <strong>Shogun (1.150 HP)</strong> & triệu hồi <strong>Warped Mosco (1.450 HP)</strong>.",
          "Lên đời bộ <strong>Thần Binh Tier 3</strong> nền Netherite (Muramasa Xuyên Giáp, Huyết Kiếm Hấp Huyết, Mjolnir Giáng Sét...).",
        ],
      },
      {
        num: "Giai Đoạn 4",
        title: "Late Game — Sưu Tầm 12/16 Mắt Ender 3D & Mở Cổng Stellarity",
        badge: "Chương IV & V.1",
        points: [
          "Gom <strong>bất kỳ 12 trong 16 Mắt Ender 3D khác nhau</strong> (chế Mắt Kỳ Dị 100%, Enchant lấy Mắt Cổ Ngữ, Trade lấy Mắt Tham Lam, mở rương công trình & hạ Boss).",
          "Đủ <strong>6/16 Mắt</strong> hệ thống tự tặng <strong>Bản Đồ Stronghold</strong>.",
          "Chuột phải lắp từng viên Mắt 3D lên 12 khung cổng → kích hoạt <strong>nghi thức 170-tick của Stellarity 6.0.1</strong> biến đúng 12 Mắt 3D của bạn bay xoay quanh cổng vĩnh viễn!",
          "Tiến vào The End đại tu (<strong>28 quần xã Stellarity × Nullscape</strong>) & câu Cá Hư Không Stellarity nguyên bản.",
        ],
      },
      {
        num: "Giai Đoạn 5",
        title: "End Game — Lập Party Săn 5 World Boss Tier 4–5 Tối Thượng",
        badge: "Chương V.2–V.4",
        points: [
          "Lập tổ đội 2–10 người: Boss scale theo đường cong giảm dần <strong>V1</strong> (<code>HP = Base × (1 + a×(N-1)^b)</code>, DMG trần <strong>+48%</strong>). Đóng góp công bằng tính cả <strong>Sát thương thực + Hồi máu thực (chống overheal) + Chống chịu Tank</strong> (<code>>= 10%</code> tổng điểm).",
          "Thứ tự chinh phục Trùm Cuối (tìm Đền / Đấu Trường riêng, ném Vật Phẩm Triệu Hồi lên Bàn Tế — 0 dòng lệnh!): <strong>The Forsaken</strong> (Ancient City) → <strong>Hullbreaker</strong> (Đền Đinh Ba / Thành Phố Biển) → <strong>Tremorzilla</strong> (<strong>Đấu Trường La Mã Cổ Đại 51×23×37</strong>) → <strong>Void Worm</strong> (Xương Rồng / Vết Nứt Nullscape) → <strong>Luxtructosaurus</strong> (Bàn Tế Địa Ngục / Thành Cấm Địa Incendium).",
          "Rèn bộ Thần Binh Tier 4–5 tối thượng trên Bàn Tế Rèn 3D (giữ nguyên Phù Phép!) & hoàn thành trọn <strong>4 Tab Thành Tựu (Phím L)</strong>!",
        ],
      },
    ];

    return `
      ${breadcrumbs("Lộ Trình Tân Thủ A–Z")}
      <div class="wiki-title-bar">
        <div>
          <h1>🧭 Lộ Trình Người Chơi Từ Phút Đầu Đến Trùm Cuối</h1>
          <p class="wiki-subtitle">Hướng dẫn 5 giai đoạn dành cho người chơi bình thường trên Minecraft Vanilla 26.3.</p>
        </div>
      </div>

      <div class="wiki-article-layout">
        <div>
          ${stages
            .map(
              (st) => `
            <div class="card" style="margin-bottom:12px">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px">
                <h3>${esc(st.num)}: ${esc(st.title)}</h3>
                <span class="badge gold">${esc(st.badge)}</span>
              </div>
              <ul class="clean">
                ${st.points.map((pt) => `<li>${pt}</li>`).join("")}
              </ul>
            </div>`
            )
            .join("")}

          <h2 class="wiki-h2">⌨️ Bảng Lệnh Thiết Yếu Trong Game</h2>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Lệnh / Phím</th><th>Đối tượng</th><th>Chức năng</th></tr></thead>
              <tbody>
                ${DATA.commands
                  .map(
                    (c) => `
                  <tr>
                    <td><code>${esc(c.cmd)}</code></td>
                    <td><span class="badge ${c.role === "Admin" ? "crimson" : "emerald"}">${esc(c.role)}</span></td>
                    <td style="color:var(--text-muted)">${esc(c.desc)}</td>
                  </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>

        <aside class="wiki-infobox">
          <div class="infobox-banner">Tóm Tắt Sinh Tồn 26.3</div>
          <div class="infobox-emblem">
            <img src="assets/weapons/lux_sunbreak_greatsword.png" width="76" height="76" alt="Trip Monogatari" style="object-fit:contain" />
            <span class="badge gold">Paper 26.3 • Vanilla Client</span>
          </div>
          <table class="infobox-table">
            <tr><th>Máu &amp; Sát Thương</th><td>10 Tim gốc + <strong>Không giới hạn</strong> từ 6 Ô Curios &amp; trang bị (đã bỏ cộng máu SOL)</td></tr>
            <tr><th>Độ Khát</th><td><code>20/20</code> · Hao mỗi 45s (×2 khi &ge;38°C). Nước/Sữa/Mật +8 · Dưa/Táo +2</td></tr>
            <tr><th>Nhiệt Độ</th><td>Nether <code>48°C</code> (cần Kháng Lửa) · Tuyết &le;<code>-8°C</code> đóng băng</td></tr>
            <tr><th>Bia Mộ</th><td><strong>GravesX 3D</strong> (<strong>120 phút</strong>) · Giữ 100% đồ &amp; 75% EXP (<code>/graves</code>)</td></tr>
            <tr><th>Waystone</th><td>Tối đa <strong>16 điểm</strong> · Hồi chiêu <strong>45 giây</strong> (Lodestone)</td></tr>
            <tr><th>Mở Cổng End</th><td>Cần bất kỳ <strong>12/16 Mắt Ender 3D</strong> khác nhau</td></tr>
          </table>
        </aside>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 2B: 8 RACES & 9 ELEMENTS (72 COMBINATIONS — V0.2) ====================
  function renderRaces() {
    const races = DATA.races || [];
    const elements = DATA.elements || [];
    const selRace = races.find((r) => r.id === state.selectedRaceId) || races[0];
    const selEl = elements.find((e) => e.id === state.selectedElementId) || elements[0];

    const finalCd = selRace && selEl
      ? (selRace.id === "HUMAN" ? Math.max(8.0, +(selEl.baseCd * 0.85).toFixed(1)) : selEl.baseCd)
      : 0;

    return `
      ${breadcrumbs("8 Tộc & 9 Nguyên Tố (72 Kết Hợp)")}
      <div class="wiki-title-bar">
        <div>
          <h1>🧬 8 Chủng Tộc &amp; 9 Nguyên Tố (72 Kết Hợp — V0.2)</h1>
          <p class="wiki-subtitle">Định hình bản sắc nhân vật + <strong>1 Kỹ Năng Nguyên Tố chủ động duy nhất</strong> (0 Ultimate · 0 Cây Kỹ Năng · 0 Cấp Nguyên Tố). Vũ khí, Curios và kỹ năng người chơi vẫn là nền tảng chiến đấu chính!</p>
        </div>
        <div class="badge-row">
          <span class="badge emerald">IMPLEMENTED (TripMonogatariCore)</span>
          <span class="badge gold">Chờ Playtest Paper 26.3</span>
        </div>
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>⚖️ Nguyên Tắc Tộc Hệ V0.2 &amp; Gameplay Đa Nhánh V2.1</h4>
        <p style="margin:0;font-size:0.84rem;color:var(--text-muted);line-height:1.68">
          • <strong>Không khóa chéo:</strong> Không có Tộc hoặc Nguyên Tố nào là điều kiện bắt buộc để đánh Boss, mở Cổng End hay chơi Lifestyle/Collection.<br/>
          • <strong>Quy tắc không cộng dồn mù (Non-stacking):</strong> Các chỉ số phòng thủ trùng loại từ Tộc + Giáp + Curios chỉ lấy <strong>mức mạnh nhất</strong> hoặc có trần cứng, tránh cộng dồn vô hạn.<br/>
          • <strong>Cách dùng trong game:</strong> Gõ <code>/trip character</code> (hoặc <code>/trip race</code>) để chọn Tộc &amp; Thức Tỉnh 1/9 Nguyên Tố (lưu SQLite bền vững theo UUID, giữ nguyên hồi chiêu qua relog/restart). Thi triển kỹ năng bằng <strong><code>Shift + F</code></strong> hoặc <code>/trip skill</code>.
        </p>
      </div>

      ${selRace && selEl ? `
      <section class="calc-panel" style="margin-bottom:16px">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:10px">
          <div>
            <h3 style="margin:0;color:var(--gold-bright)">🔮 Bộ Ghép Thử 72 Tổ Hợp (Tộc × Nguyên Tố)</h3>
            <div class="sub-id">Công thức Nhân Tộc: <code>FinalCD = max(BaseCD × 0.85, 8.0s)</code></div>
          </div>
          <span class="badge gold">${esc(selRace.name)} × ${esc(selEl.name)}</span>
        </div>
        <div class="grid-2" style="gap:10px;margin-bottom:12px">
          <div>
            <div class="sub-id" style="margin-bottom:5px">1. Chọn Chủng Tộc (8 Tộc):</div>
            <div class="tab-pills">
              ${races.map((r) => `<button class="tab-btn ${r.id === selRace.id ? "active" : ""}" data-race-pick="${esc(r.id)}" type="button">${esc(r.name)}</button>`).join("")}
            </div>
          </div>
          <div>
            <div class="sub-id" style="margin-bottom:5px">2. Chọn Nguyên Tố Thức Tỉnh (9 Nguyên Tố):</div>
            <div class="tab-pills">
              ${elements.map((e) => `<button class="tab-btn ${e.id === selEl.id ? "active" : ""}" data-element-pick="${esc(e.id)}" type="button">${esc(e.name)}</button>`).join("")}
            </div>
          </div>
        </div>
        <div class="grid-2" style="gap:12px">
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(selRace.icon, selRace.name, "md", true)}
              <div>
                <h3 style="color:${esc(selRace.color)}">${esc(selRace.name)} (${esc(selRace.en)})</h3>
                <div class="sub-id">${esc(selRace.identity)}</div>
              </div>
            </div>
            <p style="margin:4px 0;font-size:0.83rem"><strong>• Nội tại:</strong> ${esc(selRace.passive)}</p>
            <p style="margin:4px 0;font-size:0.83rem"><strong>• Tiện ích:</strong> ${esc(selRace.utility)}</p>
            <div class="sub-id" style="color:#f87171">⚠ ${esc(selRace.restriction)}</div>
          </div>
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(selEl.icon, selEl.name, "md", true)}
              <div>
                <h3 style="color:${esc(selEl.color)}">[${esc(selEl.name)}] ${esc(selEl.skill)}</h3>
                <div class="sub-id">Hồi chiêu thực tế: <strong style="color:var(--gold-bright)">${finalCd}s</strong>${selRace.id === "HUMAN" ? ` (giảm từ ${selEl.baseCd}s)` : ""}</div>
              </div>
            </div>
            <p style="margin:4px 0;font-size:0.83rem">${esc(selEl.desc)}</p>
            <div class="sub-id" style="color:var(--gold-bright)">🛡 Boss/PvP Safeguard: ${esc(selEl.safeguard)}</div>
          </div>
        </div>
      </section>` : ""}

      <h2 class="wiki-h2">🧬 Danh Sách 8 Chủng Tộc (Đã Tách Trùng Lặp)</h2>
      <div class="grid-2" style="margin-bottom:16px">
        ${races
          .map(
            (r) => `
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(r.icon, r.name, "md", true)}
              <div>
                <h3 style="color:${esc(r.color)}">${esc(r.name)} (${esc(r.en)})</h3>
                <div class="sub-id">${esc(r.identity)}</div>
              </div>
            </div>
            <p style="margin:4px 0;font-size:0.83rem"><strong>• Nội tại:</strong> ${esc(r.passive)}</p>
            <p style="margin:4px 0;font-size:0.83rem"><strong>• Tiện ích:</strong> ${esc(r.utility)}</p>
            <div class="sub-id" style="color:#f87171">⚠ ${esc(r.restriction)}</div>
          </div>`
          )
          .join("")}
      </div>

      <h2 class="wiki-h2">⚡ Danh Sách 9 Nguyên Tố (1 Kỹ Năng Chủ Động / Nguyên Tố)</h2>
      <div class="grid-3">
        ${elements
          .map(
            (e) => `
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(e.icon, e.name, "md", true)}
              <div>
                <h3 style="color:${esc(e.color)}">${esc(e.name)} · ${esc(e.skill)}</h3>
                <div class="badge-row">
                  <span class="badge gold">CD gốc: ${e.baseCd}s</span>
                  <span class="badge">Nhân Tộc: ${Math.max(8, +(e.baseCd * 0.85).toFixed(1))}s</span>
                </div>
              </div>
            </div>
            <p style="margin:6px 0;font-size:0.82rem;color:var(--text-muted)">${esc(e.desc)}</p>
            <div class="sub-id" style="color:var(--gold-bright)">🛡 ${esc(e.safeguard)}</div>
          </div>`
          )
          .join("")}
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 3: 20 BOSSES (INDIVIDUAL 3D RENDERS + SCALING CALCULATOR) ====================
  function scaleBossStats(boss, players) {
    const n = Math.max(1, Math.min(10, players));
    // Rework V1 diminishing-return curve: HP_final = HP_base * (1 + a * (N - 1)^b)
    const params =
      boss.tierKey === "WORLD_BOSS"
        ? { a: 0.65, b: 0.75, kDmg: 0.08 }
        : boss.tierKey === "RAID_BOSS"
        ? { a: 0.55, b: 0.72, kDmg: 0.08 }
        : boss.tierKey === "DUNGEON_BOSS"
        ? { a: 0.50, b: 0.72, kDmg: 0.08 }
        : { a: 0.35, b: 0.70, kDmg: 0.06 };
    const extraDmg = Math.min(n - 1, 6);
    const hp = n <= 1 ? Math.round(boss.hp) : Math.round(boss.hp * (1 + params.a * Math.pow(n - 1, params.b)));
    const dmg = +(boss.dmg * (1 + params.kDmg * extraDmg)).toFixed(1);
    const dmgMult = Math.round((1 + params.kDmg * extraDmg) * 100);
    const minShare = Math.round(hp * 0.1);
    return { hp, dmg, dmgMult, minShare };
  }

  function renderBosses() {
    const q = state.bossQuery.trim().toLowerCase();
    const filtered = DATA.bosses.filter((b) => {
      if (state.bossTier !== "ALL" && b.tierKey !== state.bossTier) return false;
      if (q && !(b.title.toLowerCase().includes(q) || b.mmId.toLowerCase().includes(q) || b.spawnNote.toLowerCase().includes(q))) return false;
      return true;
    });
    const calcBoss = DATA.bosses.find((b) => b.id === state.calcBossId) || DATA.bosses[0];
    const scaled = scaleBossStats(calcBoss, state.calcPlayers);

    return `
      ${breadcrumbs("20 Boss 3D & Party Scaling")}
      <div class="wiki-title-bar">
        <div>
          <h1>🐉 20 Boss 3D Datapack &amp; Máy Tính Party Scaling</h1>
          <p class="wiki-subtitle">Ảnh render 3D riêng cho từng Boss — bấm vào bất kỳ Boss nào để xem Infobox đầy đủ, 3 Phase, kỹ năng chi tiết &amp; công thức triệu hồi 3×3.</p>
        </div>
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>🏛️ Hệ Thống 20 Boss Gắn Công Trình &amp; 6 Bàn Tế Triệu Hồi (100% Không Cần Dòng Lệnh!)</h4>
        <p style="margin:0;font-size:0.84rem;color:var(--text-muted);line-height:1.68">
          • <strong>14 Boss Tự Xuất Hiện:</strong> Gắn Zero-Tick vào đúng công trình khổng lồ của 24 Datapack (<code>Ancient City</code>, <code>Lone Citadel</code>, <code>Catacomb</code>, <code>Skyhold</code>, <code>Illager Manor</code>, <code>Nether Keep</code>, <code>Đền Thánh Tích</code>...) — mỗi công trình chỉ thức tỉnh <strong>1 Boss canh giữ</strong>, không spawn bừa ngoài đồng!<br/>
          • <strong>6 World Boss Triệu Hồi:</strong> Mỗi con có <strong>Bàn Tế Triệu Hồi cố định (KHÔNG chế tạo được)</strong> gắn tại Đền / Đấu Trường riêng — bao gồm <strong>Đấu Trường La Mã Cổ Đại Tremorzilla 51×23×37 ngoài trời</strong> (<code>trip_monogatari:tremorzilla_arena</code>, ghép Jigsaw 2 mảnh West+East)! Người chơi tự phiêu lưu tìm Đền (kết hợp rương Quán Rượu / Dân Làng Vẽ Bản Đồ của <em>Dungeons &amp; Taverns, Katter, Hopo, Vanilla</em>) rồi <strong>ném (<code>Q</code>) Vật Phẩm Triệu Hồi lên mặt Bàn Tế</strong>!<br/>
          • <strong>📖 Biên Niên Sử 20 Boss (Sổ Tay Lữ Khách — 12 Trang):</strong> Tự tặng khi vào game lần đầu (chế lại bằng <code>1 Sách + 1 La Bàn</code>) — mỗi Boss có <strong>1 mô tả nhận diện bằng hình dáng, màu sắc &amp; âm thanh riêng biệt</strong> (không cần biết tên công trình hay tên mod vẫn nhận ra ngay khi đi ngang qua!).
        </p>
      </div>

      <section class="calc-panel">
        <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
          <img src="${esc(calcBoss.icon)}" width="56" height="56" alt="${esc(calcBoss.title)}" style="object-fit:contain;background:var(--surface-slot);border:1px solid var(--border-gold);border-radius:4px;padding:3px" />
          <div style="flex:1;min-width:200px">
            <h3 style="margin:0;color:var(--gold-bright)">⚖️ Máy Tính Party Scaling V1 (Đường Cong Giảm Dần · 1 → 10 Người)</h3>
            <div class="sub-id">Công thức <code>HP = Base × (1 + a×(N-1)^b)</code> · Bảo toàn % máu · Trần DMG +48% · Đóng góp tính cả Sát thương + Hồi máu thực + Chống chịu Tank</div>
          </div>
          <select id="calcBossSelect" class="filter-select">
            ${DATA.bosses.map((b) => `<option value="${esc(b.id)}" ${b.id === calcBoss.id ? "selected" : ""}>#${b.index} ${esc(b.title)} (${fmt(b.hp)} HP)</option>`).join("")}
          </select>
          <label style="font-size:0.84rem;display:flex;align-items:center;gap:8px;color:var(--gold-bright)">
            <strong>Số người: <span id="calcPlayersVal">${state.calcPlayers}</span></strong>
            <input id="calcPlayersRange" type="range" min="1" max="10" value="${state.calcPlayers}" style="accent-color:var(--gold)" />
          </label>
        </div>
        <div class="calc-stats">
          <div class="calc-stat-box"><div class="val" id="calcHpOut">${fmt(scaled.hp)}</div><div class="lbl">Máu Boss Thực Tế (HP)</div></div>
          <div class="calc-stat-box"><div class="val" id="calcDmgOut">${scaled.dmg}</div><div class="lbl">Sát Thương Đánh Thường</div></div>
          <div class="calc-stat-box"><div class="val" id="calcMultOut">${scaled.dmgMult}%</div><div class="lbl">Hệ Số Sát Thương</div></div>
          <div class="calc-stat-box"><div class="val" id="calcShareOut">${fmt(scaled.minShare)}</div><div class="lbl">Ngưỡng 10% Chia Thưởng</div></div>
        </div>
      </section>

      <div class="filter-bar">
        <input id="bossSearchInput" class="filter-input" type="search" placeholder="Tìm tên Boss, địa điểm, ID Boss Datapack..." value="${esc(state.bossQuery)}" />
        <div class="tab-pills">
          ${[
            ["ALL", `Tất cả (${DATA.bosses.length})`],
            ["WORLD_BOSS", "World Boss (5)"],
            ["RAID_BOSS", "Raid Boss (3)"],
            ["DUNGEON_BOSS", "Dungeon Boss (6)"],
            ["MINI_BOSS", "Mini-Boss (6)"],
          ]
            .map(([k, lbl]) => `<button class="tab-btn ${state.bossTier === k ? "active" : ""}" data-boss-tier="${k}" type="button">${lbl}</button>`)
            .join("")}
        </div>
      </div>

      <div class="grid-3">
        ${filtered
          .map(
            (b) => `
          <div class="card clickable" data-boss-modal="${esc(b.id)}">
            <div class="boss-card-stage">
              <span class="badge ${tierBadgeClass(b.tierKey)} boss-tier-ribbon">${esc(b.tier)}</span>
              <span class="badge gold boss-hp-ribbon">${fmt(b.hp)} HP</span>
              <img src="${esc(b.icon)}" alt="${esc(b.title)}" loading="lazy" />
            </div>
            <h3>#${b.index} ${esc(b.title)}</h3>
            <div class="badge-row" style="margin-bottom:7px">
              <span class="badge">DMG: ${b.dmg}</span>
              <span class="badge">Giáp: ${b.armor}</span>
              <span class="badge">${b.hasPhases ? "3 Phase + Ult" : "2 Kỹ năng"}</span>
              ${b.fireImmune ? '<span class="badge crimson">🔥 Miễn Lửa</span>' : ""}
            </div>
            ${b.habitatImg ? `<div style="position:relative;margin-bottom:8px;border-radius:4px;overflow:hidden;border:1px solid var(--border)">
              <img src="${esc(b.habitatImg)}" alt="${esc(b.habitatCaption || b.title)}" style="width:100%;height:78px;object-fit:cover;display:block;filter:brightness(0.86)" loading="lazy" />
              <div style="position:absolute;left:0;right:0;bottom:0;padding:3px 7px;background:linear-gradient(transparent,rgba(10,8,14,0.88));font-size:0.72rem;color:#f4ead5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">🏞️ ${esc(b.habitatCaption || "")}</div>
            </div>` : ""}
            <div class="sub-id" style="margin-bottom:8px">📖 <em>${esc(b.bookHint || b.spawnNote)}</em></div>
            <div style="display:flex;align-items:center;gap:8px;padding-top:8px;border-top:1px solid var(--border)">
              ${b.signatureWeaponIcon ? `<img src="${esc(b.signatureWeaponIcon)}" width="28" height="28" style="object-fit:contain" alt="" />` : ""}
              <div style="font-size:0.78rem;min-width:0;flex:1">
                <div style="color:var(--gold-bright);white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(b.signatureWeapon || "Chiến lợi phẩm")}</div>
                ${b.eyeDrop ? `<div style="color:var(--text-muted)">👁️ 100% ${esc(b.eyeDrop)}</div>` : `<div style="color:var(--text-dim)">Rơi 25% trực tiếp • 100% Trophy</div>`}
              </div>
            </div>
          </div>`
          )
          .join("")}
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 4: 24 V2 BOSS REWARDS ====================
  function renderWeapons() {
    const q = state.weaponQuery.trim().toLowerCase();
    const filtered = DATA.weapons.filter((w) => {
      if (state.weaponTier !== "ALL" && String(w.tier) !== state.weaponTier) return false;
      if (state.weaponCat === "COMBAT" && !(w.category === "weapon" || w.category === "shield")) return false;
      if (state.weaponCat === "FOCUS" && w.category !== "focus") return false;
      if (state.weaponCat === "RELIC" && !(w.category === "relic" || w.category === "armor")) return false;
      if (q && !(w.name.toLowerCase().includes(q) || (w.roleLabel || "").toLowerCase().includes(q) || w.passiveName.toLowerCase().includes(q) || w.passiveDesc.toLowerCase().includes(q) || w.bossTitle.toLowerCase().includes(q))) return false;
      return true;
    });

    const combatCnt = DATA.weapons.filter((w) => w.category === "weapon" || w.category === "shield").length;
    const focusCnt = DATA.weapons.filter((w) => w.category === "focus").length;
    const relicCnt = DATA.weapons.filter((w) => w.category === "relic" || w.category === "armor").length;

    return `
      ${breadcrumbs("24 Phần Thưởng Boss Độc Bản V2")}
      <div class="wiki-title-bar">
        <div>
          <h1>⚔️ 24 Phần Thưởng Boss Độc Bản (Bản Cân Bằng V2 × Stellarity 6.0.1)</h1>
          <p class="wiki-subtitle">Không còn làm lỗi thời đồ Stellarity! 24 món được chia vai trò rõ ràng: <strong>${combatCnt} Vũ Khí &amp; Khiên Sidegrade</strong> (cân DPS theo chuẩn Stellarity 6.0.1, giới hạn cooldown, không execute Boss), <strong>${focusCnt} Pháp Khí Chuột Phải</strong> (<code>use_cooldown</code>) và <strong>${relicCnt} Di Vật Curios Boss</strong>.</p>
        </div>
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>⚒️ Cơ Chế Bàn Tế Rèn 3D &amp; Thần Binh Cổ Thư V2 (Chuẩn Stellarity 6.0.1)</h4>
        <div class="grid-2" style="gap:14px;align-items:start;margin-top:8px">
          <div style="font-size:0.84rem;color:var(--text-muted);line-height:1.7">
            <p style="margin:0 0 6px">Ngoài tỉ lệ rơi thẳng <strong>25%</strong> khi hạ Boss, bạn có thể rèn chắc chắn <strong>100%</strong> ngay trong thế giới:</p>
            <ol style="margin:0;padding-left:18px">
              <li><strong>Dựng Bàn Tế Rèn:</strong> Ngay khi hạ bất kỳ Boss nào, một <strong>Bàn Tế Rèn Thần Binh</strong> phát sáng tự hiện ra tại chỗ! Hoặc chế tạo <strong>Lõi Bàn Tế</strong> (bên cạnh) rồi ném (<code>Q</code>) lên khối <code>Smithing Table</code> / <code>Lodestone</code> để dựng cố định ở căn cứ.</li>
              <li><strong>Lấy Sách Công Thức:</strong> Boss rơi <strong>Sách Ấn Ký Trống</strong> (hoặc dùng <code>Book</code> thường) → ném lên mặt Bàn Tế → biến thành <strong>Thần Binh Cổ Thư V2</strong> ghi rõ Vật Phẩm Nền chuẩn của từng món!</li>
              <li><strong>Rèn Trên Bàn Tế (Giữ 100% Phù Phép!):</strong> Ném (<code>Q</code>) đúng <strong>Vật Phẩm Nền</strong> (<code>Kiếm/Rìu/Giáp/Warped Stick/Ngọc...</code>) + <strong>Chiến Lợi Phẩm Boss</strong> lên Bàn Tế → hợp nhất tức thì &amp; giữ nguyên Phù Phép! (Hoàn toàn tách biệt với <em>Altar of the Accursed</em> của Stellarity.)</li>
            </ol>
          </div>
          <div>
            ${DATA.altarCoreRecipe ? renderCraftingGui(DATA.altarCoreRecipe.grid, DATA.altarCoreRecipe.icon, DATA.altarCoreRecipe.name, DATA.altarCoreRecipe.note) : ""}
          </div>
        </div>
      </div>

      <div class="filter-bar">
        <input id="weaponSearchInput" class="filter-input" type="search" placeholder="Tìm tên phần thưởng, vai trò (Pháp Khí, Di Vật, Giáp, Katana, Mìn...), tên Boss..." value="${esc(state.weaponQuery)}" />
        <div class="tab-pills">
          ${[
            ["ALL", `Tất cả (${DATA.weapons.length})`],
            ["COMBAT", `Vũ Khí & Khiên (${combatCnt})`],
            ["FOCUS", `Pháp Khí Chuột Phải (${focusCnt})`],
            ["RELIC", `Di Vật Curios (${relicCnt})`],
          ]
            .map(([k, lbl]) => `<button class="tab-btn ${state.weaponCat === k ? "active" : ""}" data-weapon-cat="${k}" type="button">${lbl}</button>`)
            .join("")}
        </div>
        <div class="tab-pills">
          ${[
            ["ALL", "Mọi Tier"],
            ["5", "Tier 5 (1)"],
            ["4", "Tier 4 (6)"],
            ["3", "Tier 3 (9)"],
            ["2", "Tier 2 (7)"],
            ["1", "Tier 1 (1)"],
          ]
            .map(([k, lbl]) => `<button class="tab-btn ${state.weaponTier === k ? "active" : ""}" data-weapon-tier="${k}" type="button">${lbl}</button>`)
            .join("")}
        </div>
      </div>

      <div class="grid-2">
        ${filtered
          .map((w) => {
            const statLine =
              w.dmg !== null
                ? `<span class="badge gold">${w.dmg} DMG</span><span class="badge">${w.atkPerSec}/s</span>`
                : w.shieldArmor
                ? `<span class="badge steel">+${w.shieldArmor} Giáp</span>${w.shieldKb ? `<span class="badge">+${Math.round(w.shieldKb * 100)}% Kháng KB</span>` : ""}`
                : w.category === "focus"
                ? `<span class="badge burgundy">Pháp Khí · ${w.useCd || 10}s CD</span>`
                : w.category === "armor"
                ? `<span class="badge steel">+8 Giáp · +2 Toughness</span>`
                : w.category === "relic"
                ? `<span class="badge emerald">Di Vật (${(w.curioSlot || "OFFHAND").toUpperCase()})</span>`
                : `<span class="badge steel">Cung Hỗ Trợ Party</span>`;
            return `
            <div class="card clickable" data-weapon-modal="${esc(w.id)}">
              <div class="card-title-row">
                ${itemSlot(w.icon, w.name, "xl")}
                <div style="min-width:0;flex:1">
                  <h3 style="color:${esc(w.color)}">${esc(w.name)}</h3>
                  <div class="badge-row">
                    <span class="badge ${weaponTierClass(w.tier)}">Tier ${w.tier}</span>
                    <span class="badge">${esc(w.roleLabel || w.categoryLabel || "Phần Thưởng")}</span>
                    ${statLine}
                    <span class="badge burgundy">${esc(w.triggerLabel)}</span>
                  </div>
                  <div class="sub-id" style="margin-top:4px">Boss nguồn: <strong>${esc(w.bossTitle)}</strong> · Nền: <code>${esc(w.base)}</code></div>
                </div>
              </div>
              <div class="lore-box">
                <strong style="color:${esc(w.passiveColor)}">✦ ${esc(w.passiveName)}:</strong> ${esc(w.passiveDesc)}
              </div>
              <div class="weapon-flavor">${esc(w.flavor)}</div>
            </div>`;
          })
          .join("")}
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 4B: SERVER-WIDE WEAPON TIER LIST (50 WEAPONS) ====================
  function renderTierList() {
    const q = state.tierQuery.trim().toLowerCase();
    const list = (DATA.tierList || []).filter((item) => {
      if (state.tierRank !== "ALL" && item.rank !== state.tierRank) return false;
      if (state.tierSource !== "ALL" && item.sourceKey !== state.tierSource) return false;
      if (q && !(item.name.toLowerCase().includes(q) || item.power.toLowerCase().includes(q) || item.source.toLowerCase().includes(q) || item.obtain.toLowerCase().includes(q))) return false;
      return true;
    });

    const ranks = [
      { key: "S+", title: "🏆 TIER S+ — ĐỈNH CAO TỐI THƯỢNG (END GAME META)", cls: "crimson", desc: "Sát thương/hiệu ứng mạnh nhất toàn server — xuyên giáp, hành quyết, nổ AoE hoặc hồi máu cả đội." },
      { key: "S", title: "🔥 TIER S — TRỤ CỘT SĂN WORLD BOSS & THE END", cls: "gold", desc: "Cực mạnh ở Late Game, đủ sức solo Boss lớn và chinh phục Stellarity × Nullscape." },
      { key: "A", title: "⚡ TIER A — CHỦ LỰC MID–LATE GAME (RAID & NETHER)", cls: "burgundy", desc: "Dễ rèn/tìm ở giai đoạn giữa game, cân tốt Raid Boss, Pháo đài Nether & Hầm ngục sâu." },
      { key: "B", title: "🛡️ TIER B — KHỞI ĐẦU & EARLY–MID GAME", cls: "steel", desc: "Trang bị bước đệm tuyệt vời ngay sau khi lên giáp Kim Cương." },
    ];

    const srcBadge = (sk) => (sk === "TM" ? "gold" : sk === "STELLARITY" ? "burgundy" : "crimson");
    const tmW = DATA.tierList.filter((x) => x.sourceKey === "TM").length;
    const stW = DATA.tierList.filter((x) => x.sourceKey === "STELLARITY").length;
    const incW = DATA.tierList.filter((x) => x.sourceKey === "INCENDIUM").length;

    return `
      ${breadcrumbs("Xếp Hạng Vũ Khí Toàn Server (Tier S+)")}
      <div class="wiki-title-bar">
        <div>
          <h1>🏆 Bảng Xếp Hạng Vũ Khí Toàn Server (${DATA.tierList.length} Món — Tier S+ / S / A / B)</h1>
          <p class="wiki-subtitle">So sánh tổng thể giữa <strong>${tmW} Thần Binh 3D Trip Monogatari</strong>, <strong>${stW} Vũ Khí/Khiên Stellarity 6.0.1 (The End)</strong> và <strong>${incW} Vũ Khí &amp; Patron Incendium (The Nether)</strong> đang cùng hoạt động trên server!</p>
        </div>
      </div>

      <div class="filter-bar">
        <input id="tierSearchInput" class="filter-input" type="search" placeholder="Tìm vũ khí bất kỳ (Sunbreak, Tamaris, Kaleidoscope, Daybreaker, Ragnarok...)..." value="${esc(state.tierQuery)}" />
        <div class="tab-pills">
          ${[
            ["ALL", `Tất cả (${DATA.tierList.length})`],
            ["TM", `Trip Monogatari (${tmW})`],
            ["STELLARITY", `Stellarity 6.0.1 (${stW})`],
            ["INCENDIUM", `Incendium (${incW})`],
          ]
            .map(([k, lbl]) => `<button class="tab-btn ${state.tierSource === k ? "active" : ""}" data-tier-src="${k}" type="button">${lbl}</button>`)
            .join("")}
        </div>
        <div class="tab-pills">
          ${["ALL", "S+", "S", "A", "B"]
            .map((r) => `<button class="tab-btn ${state.tierRank === r ? "active" : ""}" data-tier-rank="${r}" type="button">${r === "ALL" ? "Mọi Tier" : `Tier ${r}`}</button>`)
            .join("")}
        </div>
      </div>

      ${ranks
        .map((rk) => {
          const items = list.filter((x) => x.rank === rk.key);
          if (!items.length) return "";
          return `
            <div class="wiki-section-bar">${rk.title} (${items.length})</div>
            <p class="sub-id" style="margin:-4px 0 10px;text-align:center">${rk.desc}</p>
            <div class="grid-2" style="margin-bottom:14px">
              ${items
                .map(
                  (it) => `
                <div class="card ${it.weaponModalId ? "clickable" : ""}" ${it.weaponModalId ? `data-weapon-modal="${esc(it.weaponModalId)}"` : ""}>
                  <div class="card-title-row">
                    ${itemSlot(it.icon, it.name, "lg", it.px)}
                    <div style="min-width:0;flex:1">
                      <h3>${esc(it.name)}</h3>
                      <div class="badge-row">
                        <span class="badge ${rk.cls}">Tier ${esc(it.rank)}</span>
                        <span class="badge ${srcBadge(it.sourceKey)}">${esc(it.source)}</span>
                        <span class="badge">${esc(it.stats)}</span>
                      </div>
                    </div>
                  </div>
                  <div class="lore-box" style="margin-top:6px">${esc(it.power)}</div>
                  <div class="sub-id" style="margin-top:6px">📍 ${esc(it.obtain)}</div>
                </div>`
                )
                .join("")}
            </div>`;
        })
        .join("")}

      ${!list.length ? '<div class="callout warn">Không có vũ khí nào khớp bộ lọc hiện tại.</div>' : ""}

      <div class="callout info" style="margin-top:16px">
        <h4>📜 Nguồn Vũ Khí &amp; Ghi Nhận Tác Giả (Credits)</h4>
        <ul class="clean" style="font-size:0.84rem;color:var(--text-muted);line-height:1.7">
          <li><strong>Trip Monogatari Core</strong> — 24 Thần Binh 3D (model <code>Blades of Majestica</code> của Eftann + hệ thống kỹ năng zero-tick MC 26.3 của Trip Monogatari).</li>
          <li><strong>Stellarity 6.0.1</strong> — tác giả <strong>Kohara</strong> (Prismatic Shards Wiki / Modrinth): 15 Vũ khí The End (<code>Call of the Void</code>, <code>Tamaris</code>, <code>Frigid Harvester</code>, <code>Kaleidoscope</code>, <code>Hoshino</code>, v.v.).</li>
          <li><strong>Incendium</strong> — tác giả <strong>Stardust Labs</strong> (Modrinth / Stardust Labs Wiki): 11 Vũ khí Địa Ngục (<code>Daybreaker</code>, <code>Holy Wrath</code>, <code>Multiplex Crossbow</code>, <code>Healer's Scythe</code>, v.v.).</li>
        </ul>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 5: 34 SERVER-WIDE ARTIFACTS & TRINKETS ====================
  function renderArtifacts() {
    const filtered = DATA.artifacts.filter((a) => {
      if (state.artifactSource !== "ALL" && a.sourceKey !== state.artifactSource) return false;
      if (state.artifactSlot !== "ALL" && a.slot !== state.artifactSlot) return false;
      return true;
    });
    const tmCount = DATA.artifacts.filter((a) => a.sourceKey === "TM").length;
    const stCount = DATA.artifacts.filter((a) => a.sourceKey === "STELLARITY").length;
    const incCount = DATA.artifacts.filter((a) => a.sourceKey === "INCENDIUM").length;
    const katCount = DATA.artifacts.filter((a) => a.sourceKey === "KATTER").length;

    return `
      ${breadcrumbs("Cổ Vật, Sách Phép & Vật Phẩm Hiệu Ứng")}
      <div class="wiki-title-bar">
        <div>
          <h1>💍 ${DATA.artifacts.length} Cổ Vật, Sách Phép &amp; Vật Phẩm Hiệu Ứng Toàn Server</h1>
          <p class="wiki-subtitle">Tổng hợp trọn bộ <strong>${tmCount} Cổ Vật Trip Monogatari</strong> (6 Mũ 3D + 10 Curios), <strong>${stCount} Trinkets &amp; Sách Phép Stellarity 6.0.1</strong>, <strong>${incCount} Di Vật &amp; Dược Phẩm Incendium</strong> và <strong>${katCount} Trượng Phép / Totem Katter's Structures</strong>!</p>
        </div>
      </div>

      <div class="wiki-article-layout">
        <div>
          <div class="filter-bar">
            <div class="tab-pills">
              ${[
                ["ALL", `Mọi Nguồn (${DATA.artifacts.length})`],
                ["TM", `Trip Monogatari (${tmCount})`],
                ["STELLARITY", `Stellarity 6.0.1 (${stCount})`],
                ["INCENDIUM", `Incendium (${incCount})`],
                ["KATTER", `Katter's Structures (${katCount})`],
              ]
                .map(([k, lbl]) => `<button class="tab-btn ${state.artifactSource === k ? "active" : ""}" data-art-src="${k}" type="button">${lbl}</button>`)
                .join("")}
            </div>
            <div class="tab-pills">
              ${[
                ["ALL", "Mọi Loại"],
                ["head", "Mũ"],
                ["necklace", "Dây Chuyền"],
                ["ring", "Nhẫn"],
                ["belt", "Thắt Lưng"],
                ["hands", "Găng Tay"],
                ["boots", "Giày"],
                ["trinket", "Trinket / Di Vật"],
                ["spellbook", "Sách Phép / Trượng"],
              ]
                .map(([k, lbl]) => `<button class="tab-btn ${state.artifactSlot === k ? "active" : ""}" data-art-slot="${k}" type="button">${lbl}</button>`)
                .join("")}
            </div>
          </div>

          <div class="grid-2">
            ${filtered
              .map(
                (a) => `
              <div class="card">
                <div class="card-title-row">
                  ${itemSlot(a.icon, a.name, "lg", !a.is3dHat)}
                  <div style="min-width:0;flex:1">
                    <h3 style="color:${esc(a.color)}">${esc(a.name)}</h3>
                    <div class="badge-row">
                      <span class="badge ${a.sourceKey === "TM" ? "gold" : a.sourceKey === "STELLARITY" ? "burgundy" : a.sourceKey === "KATTER" ? "emerald" : "crimson"}">${esc(a.source)}</span>
                      <span class="badge steel">${a.slot === "spellbook" ? "PHÉP THUẬT" : `Ô ${esc(a.slot.toUpperCase())}`}</span>
                    </div>
                  </div>
                </div>
                <div style="font-size:0.84rem;color:var(--text-muted)">${esc(a.desc)}</div>
              </div>`
              )
              .join("")}
          </div>

          <div class="callout" style="margin-top:14px">
            <h4>📚 Nguồn Vật Phẩm Hiệu Ứng &amp; Ghi Nhận Tác Giả (Credits)</h4>
            <p style="margin:0;font-size:0.82rem;color:var(--text-muted);line-height:1.7">
              • <strong>16 Cổ Vật Trip Monogatari:</strong> Cảm hứng từ mod <code>Artifacts</code>, chạy bằng <code>TripMonogatariCore</code> (<code>/trip curios</code> SQLite).<br/>
              • <strong>11 Trinkets &amp; 6 Sách Phép The End:</strong> Chính chủ từ datapack <strong>Stellarity 6.0.1</strong> (tác giả <em>Kohara</em> — <a href="https://prismaticshards.wiki.gg/wiki/Stellarity" target="_blank" rel="noopener">Prismatic Shards Wiki</a>).<br/>
              • <strong>10 Di Vật &amp; Dược Phẩm Nether:</strong> Chính chủ từ datapack <strong>Incendium</strong> (<em>Stardust Labs</em> — <a href="https://stardustlabs.miraheze.org/wiki/Incendium" target="_blank" rel="noopener">Stardust Labs Wiki</a>).<br/>
              • <strong>5 Trượng Phép &amp; Totem Cổ Đại:</strong> Chính chủ từ datapack <strong>Katter's Structures v2.9</strong> (<em>Katter</em> — Modrinth).
            </p>
          </div>
        </div>

        <aside class="wiki-infobox">
          <div class="infobox-banner">Trần Chỉ Số 6 Ô Curios</div>
          <div class="infobox-emblem">
            <img src="assets/bosses/mimic.png" width="84" height="84" alt="Mimic" style="object-fit:contain" />
            <div class="sub-id">Hạ <strong>Mimic</strong> → 100% Cổ Vật TM!</div>
          </div>
          <table class="infobox-table">
            <tr><th>Máu tối đa</th><td><strong>Không giới hạn</strong> (đã mở trần)</td></tr>
            <tr><th>Sát thương</th><td><strong>Không giới hạn</strong> (đã mở trần)</td></tr>
            <tr><th>Giáp cộng thêm</th><td>Tối đa <strong>+6.0 Giáp</strong></td></tr>
            <tr><th>Tốc chạy</th><td>Tối đa <strong>+20%</strong></td></tr>
            <tr><th>May Mắn (Luck)</th><td>Tối đa <strong>+4.0 Luck</strong></td></tr>
            <tr><th>Tầm đánh</th><td>Tối đa <strong>+0.5 block</strong></td></tr>
            <tr><th>Lệnh mở GUI</th><td><code>/trip curios</code></td></tr>
          </table>
        </aside>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 6: 16 ENDER EYES + CHECKLIST ====================
  function renderEyes() {
    const count = state.checkedEyes.size;
    const pct = Math.min(100, Math.round((count / 12) * 100));
    return `
      ${breadcrumbs("16 Mắt Ender 3D")}
      <div class="wiki-title-bar">
        <div>
          <h1>👁️ 16 Mắt Ender 3D × Nghi Thức Cổng Stellarity 6.0.1</h1>
          <p class="wiki-subtitle">Chuẩn <strong>End Remastered 1:1</strong>: chỉ cần sưu tầm và lắp <strong>bất kỳ 12/16 Mắt khác nhau</strong> vào 12 khung cổng Stronghold để mở The End (Mắt Ender thường bị khóa).</p>
        </div>
      </div>

      <div class="eye-progress-wrap">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
          <div>
            <strong style="color:var(--gold-bright)">Tiến độ sưu tầm của bạn: ${count} / 12 Mắt cần mở cổng</strong>
            <span class="sub-id" style="margin-left:8px">${count >= 12 ? "✅ Đã đủ 12 Mắt — sẵn sàng kích hoạt Nghi thức 170-tick Stellarity!" : count >= 6 ? "🗺️ Đã qua mốc 6/16 — đã nhận Bản Đồ Stronghold!" : "(Bấm vào từng thẻ Mắt để đánh dấu đã tìm thấy)"}</span>
          </div>
          <button class="pill-btn" id="resetEyesBtn" type="button">Đặt lại Checklist</button>
        </div>
        <div class="eye-progress-track"><div class="eye-progress-fill" style="width:${pct}%"></div></div>
      </div>

      <div class="grid-4" style="margin-bottom:18px">
        ${DATA.eyes
          .map((e) => {
            const checked = state.checkedEyes.has(e.id);
            return `
            <div class="card clickable ${checked ? "eye-checked" : ""}" data-eye-toggle="${esc(e.id)}">
              <div class="card-title-row">
                ${itemSlot(e.icon, e.name, "", true)}
                <div style="min-width:0;flex:1">
                  <h3 style="color:${esc(e.color)}">${checked ? "✓ " : ""}${esc(e.name)}</h3>
                  <div class="badge-row">
                    <span class="badge gold">${esc(e.rate)}</span>
                    <span class="badge">${esc(e.en)}</span>
                  </div>
                </div>
              </div>
              <div style="font-size:0.8rem;color:var(--text-muted)">${esc(e.source)}</div>
            </div>`;
          })
          .join("")}
      </div>

      <h2 class="wiki-h2">⚒️ Công Thức Chế Tạo Mắt Kỳ Dị (Exotic Eye — 100%)</h2>
      ${renderCraftingGui(DATA.exoticRecipe.grid, DATA.exoticRecipe.icon, DATA.exoticRecipe.name, DATA.exoticRecipe.note)}

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 7: SOL FOODS & 3-DIMENSION FISHING (28 FISH + 5 RODS) ====================
  function renderFishing() {
    const filteredFish = DATA.fish.filter((f) => {
      if (state.fishZone === "ALL") return true;
      if (state.fishZone === "NETHER") return f.zone === "nether_lava";
      if (state.fishZone === "END") return f.zone === "stellarity_void";
      return f.zone !== "nether_lava" && f.zone !== "stellarity_void";
    });
    const owN = DATA.fish.filter((f) => f.zone !== "nether_lava" && f.zone !== "stellarity_void").length;
    const neN = DATA.fish.filter((f) => f.zone === "nether_lava").length;
    const endN = DATA.fish.filter((f) => f.zone === "stellarity_void").length;

    return `
      ${breadcrumbs("Ẩm Thực SOL & Câu Cá 3 Chiều")}
      <div class="wiki-title-bar">
        <div>
          <h1>🎣 Sưu Tầm Ẩm Thực (40 Món SOL) &amp; Câu Cá 3 Chiều (${DATA.fish.length} Loài Cá · ${DATA.rods.length} Cần Câu)</h1>
          <p class="wiki-subtitle">Bộ sưu tập <strong>40 món SOL</strong> tùy chọn thưởng EXP kỷ niệm (đã bỏ cộng máu tối đa). Câu cá hoàn toàn tách biệt 3 chiều không gian: <strong>Overworld (Aquaculture 2)</strong> · <strong>Nether Lava (Nether Depths)</strong> · <strong>The End Void Fishing (Stellarity 6.0.1)</strong>!</p>
        </div>
      </div>

      <h2 class="wiki-h2">🪝 ${DATA.rods.length} Cần Câu Nâng Cấp &amp; Công Thức Chế Tạo 3×3</h2>
      <div class="grid-2" style="margin-bottom:16px">
        ${DATA.rods
          .map(
            (r) => `
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(r.icon, r.name, "lg", true)}
              <div>
                <h3 style="color:${esc(r.color)}">${esc(r.name)}</h3>
                <div class="badge-row">
                  <span class="badge ${r.source.includes("Stellarity") ? "burgundy" : "gold"}">${esc(r.source)}</span>
                  <span class="badge gold">+${r.luck} Luck</span>
                  <span class="badge">Độ bền: ${r.durability}</span>
                </div>
              </div>
            </div>
            <p style="font-size:0.83rem;color:var(--text-muted);margin:0 0 10px">${esc(r.lore)}</p>
            ${r.grid ? renderCraftingGui(r.grid, r.icon, r.name) : '<div class="mc-unlock-note">🌌 Tìm thấy tại End City / Bàn Tế Altar của <strong>Stellarity 6.0.1</strong>.</div>'}
          </div>`
          )
          .join("")}
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>🔥 Cơ Chế Câu Cá Dung Nham Nether (Hiệu Ứng Chuẩn Stellarity Void Fishing!)</h4>
        <p style="margin:0;font-size:0.83rem;color:var(--text-muted);line-height:1.68">
          • <strong>Thả phao nổi trên Dung Nham:</strong> Dùng <strong>Cần Câu Dung Nham</strong> thả thẳng xuống hồ Lava ở The Nether (hỗ trợ Phù Phép <code>Lure</code> rút ngắn thời gian chờ; không xung đột Câu Cá Hư Không Stellarity ở The End).<br/>
          • <strong>Vệt bọt lửa bơi vào phao:</strong> Trước khi cá cắn 3 giây, một <strong>vệt hạt cam-lửa &amp; bọt dung nham</strong> sẽ ngoằn ngoèo bơi từ xa lao thẳng về phía phao kèm tiếng dung nham sôi dồn dập.<br/>
          • <strong>Tín hiệu cắn câu &amp; Sóng xung kích 360°:</strong> Khi cá cắn, phao nổ tóe tia vàng-lửa + âm thanh đớp mồi + dòng <code>Actionbar</code> báo hiệu (<strong>cửa sổ 2.5 giây</strong> để Chuột Phải giật cần!) → tạo <strong>vòng sóng dung nham 360° 3 tầng</strong> và đưa Cá Địa Ngục + 6 XP thẳng vào túi đồ an toàn (không bị cháy)!
        </p>
      </div>

      <h2 class="wiki-h2">🐟 ${DATA.fish.length} Loài Cá Đặc Sản 3 Chiều Không Gian</h2>
      <div class="filter-bar">
        <div class="tab-pills">
          <button class="tab-btn ${state.fishZone === "ALL" ? "active" : ""}" data-fish-zone="ALL" type="button">Tất cả (${DATA.fish.length})</button>
          <button class="tab-btn ${state.fishZone === "OVERWORLD" ? "active" : ""}" data-fish-zone="OVERWORLD" type="button">💧 Overworld (${owN})</button>
          <button class="tab-btn ${state.fishZone === "NETHER" ? "active" : ""}" data-fish-zone="NETHER" type="button">🔥 Dung Nham Nether (${neN})</button>
          <button class="tab-btn ${state.fishZone === "END" ? "active" : ""}" data-fish-zone="END" type="button">🌌 Hư Không Stellarity (${endN})</button>
        </div>
      </div>
      <div class="grid-4" style="margin-bottom:18px">
        ${filteredFish
          .map(
            (f) => `
          <div class="card">
            <div class="card-title-row">
              ${itemSlot(f.icon, f.name, "", true)}
              <div style="min-width:0">
                <h3 style="color:${esc(f.color)}">${esc(f.name)}</h3>
                <div class="sub-id">${esc(f.en)}</div>
              </div>
            </div>
            <div class="badge-row">
              <span class="badge ${f.zone === "nether_lava" ? "crimson" : f.zone === "stellarity_void" ? "burgundy" : "steel"}">${f.zone === "nether_lava" ? "🔥 Lava Nether" : f.zone === "stellarity_void" ? "🌌 Void End" : "💧 Overworld"}</span>
              <span class="badge gold">${esc(f.effect)}</span>
            </div>
            <div class="sub-id" style="margin-top:5px">Nguồn: ${esc(f.source)}</div>
          </div>`
          )
          .join("")}
      </div>

      <h2 class="wiki-h2">🍖 24 Món Ăn Vanilla Tính Điểm SOL: Carrot</h2>
      <div class="card" style="margin-bottom:14px">
        <div class="badge-row">
          ${DATA.vanillaSolFoods.map((v) => `<span class="badge emerald">${esc(v.name)}</span>`).join("")}
        </div>
      </div>

      <div class="callout">
        <h4>📚 Nguồn Hệ Thống Câu Cá &amp; Ẩm Thực</h4>
        <p style="margin:0;font-size:0.82rem;color:var(--text-muted)">
          • <strong>Overworld (10 Cá + 3 Cần):</strong> Lấy cảm hứng &amp; art từ <code>Aquaculture 2</code> (Trip Monogatari).<br/>
          • <strong>Nether Lava (6 Cá Lửa + Cần Dung Nham):</strong> Lấy cảm hứng &amp; art từ <code>Nether Depths Upgrade</code> (Trip Monogatari).<br/>
          • <strong>The End Void Fishing (12 Cá Hư Không + Fisher of Voids):</strong> Giữ nguyên 100% chính chủ <strong>Stellarity 6.0.1</strong> (<em>Kohara</em> — <a href="https://prismaticshards.wiki.gg/wiki/Stellarity" target="_blank" rel="noopener">Prismatic Shards Wiki</a>).<br/>
          • <strong>Nông Nghiệp &amp; 200+ Món Ăn:</strong> Chính chủ <strong>Crop &amp; Kettle v1.4</strong> (<em>Creature Comforts</em>).
        </p>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 8: ALL SERVER ADVANCEMENTS (PHÍM L — 4 TM TABS + EXTERNAL PACKS) ====================
  function renderQuests() {
    const q = state.questQuery.trim().toLowerCase();
    const filtered = DATA.quests.filter((item) => {
      if (state.questTab === "TM_ALL" && !item.tabKey.startsWith("TM_")) return false;
      if (state.questTab !== "ALL" && state.questTab !== "TM_ALL" && item.tabKey !== state.questTab) return false;
      if (q && !(item.title.toLowerCase().includes(q) || item.desc.toLowerCase().includes(q) || item.source.toLowerCase().includes(q))) return false;
      return true;
    });
    const cnt = (k) => (k === "TM_ALL" ? DATA.quests.filter((x) => x.tabKey.startsWith("TM_")).length : DATA.quests.filter((x) => x.tabKey === k).length);

    return `
      ${breadcrumbs("Hệ Thống Thành Tựu Toàn Server (Phím L)")}
      <div class="wiki-title-bar">
        <div>
          <h1>📜 Hệ Thống Thành Tựu Toàn Server (Phím <code>L</code> · ${DATA.quests.length} Thành Tựu)</h1>
          <p class="wiki-subtitle">Bám sát cảm hứng 32 chương FTB Quests gốc ngay trên giao diện <strong>Thành Tựu Minecraft chuẩn 26.3</strong>: <strong>4 Tab Trip Monogatari (${cnt("TM_ALL")} mốc / 10 Chương)</strong> + toàn bộ Thành Tựu của <strong>Stellarity 6.0.1</strong>, <strong>Incendium</strong> &amp; <strong>Dungeons &amp; Taverns</strong>!</p>
        </div>
      </div>

      <div class="filter-bar">
        <input id="questSearchInput" class="filter-input" type="search" placeholder="Tìm thành tựu (Boss, Mắt Ender, Đĩa Nhạc, Stellarity, Incendium, Dungeon...)..." value="${esc(state.questQuery)}" />
        <div class="tab-pills">
          ${[
            ["TM_ALL", `Trip Monogatari (${cnt("TM_ALL")})`],
            ["TM_QUESTS", `Tab 1 · Phiêu Lưu (${cnt("TM_QUESTS")})`],
            ["TM_BOSS", `Tab 2 · 20 Boss (${cnt("TM_BOSS")})`],
            ["TM_ARSENAL", `Tab 3 · Thần Binh (${cnt("TM_ARSENAL")})`],
            ["TM_EYES", `Tab 4 · 16 Mắt (${cnt("TM_EYES")})`],
            ["EXT_STELLARITY", `Stellarity (${cnt("EXT_STELLARITY")})`],
            ["EXT_INCENDIUM", `Incendium (${cnt("EXT_INCENDIUM")})`],
            ["EXT_DNT", `Dungeons & Taverns (${cnt("EXT_DNT")})`],
            ["ALL", `Tất cả (${DATA.quests.length})`],
          ]
            .map(([k, lbl]) => `<button class="tab-btn ${state.questTab === k ? "active" : ""}" data-quest-tab="${k}" type="button">${lbl}</button>`)
            .join("")}
        </div>
      </div>

      <div class="grid-2" style="margin-bottom:16px">
        ${filtered
          .map(
            (item) => `
          <div class="card">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;margin-bottom:5px">
              <h3 style="color:${esc(item.color)}">${esc(item.title)}</h3>
              ${item.xp ? `<span class="badge gold">+${fmt(item.xp)} XP</span>` : `<span class="badge steel">${esc(item.frame.toUpperCase())}</span>`}
            </div>
            <p style="margin:0 0 8px;font-size:0.84rem;color:var(--text-muted)">${esc(item.desc)}</p>
            <div class="badge-row">
              <span class="badge ${item.tabKey.startsWith("TM_") ? "gold" : item.tabKey === "EXT_STELLARITY" ? "burgundy" : item.tabKey === "EXT_INCENDIUM" ? "crimson" : "emerald"}">${esc(item.tabLabel)}</span>
              <span class="badge">${esc(item.source)}</span>
            </div>
          </div>`
          )
          .join("")}
      </div>

      <div class="callout">
        <h4>📚 Nguồn Hệ Thống Thành Tựu (Phím <code>L</code>)</h4>
        <p style="margin:0;font-size:0.82rem;color:var(--text-muted)">
          • <strong>4 Tab Trip Monogatari (${cnt("TM_ALL")} thành tựu — 10 Chương):</strong> Xây dựng riêng cho server Paper 26.3.<br/>
          • <strong>Stellarity 6.0.1 (${cnt("EXT_STELLARITY")} thành tựu):</strong> Trích trực tiếp từ <code>Stellarity-6.0.1.zip</code> (<em>Kohara</em> — <a href="https://prismaticshards.wiki.gg/wiki/Stellarity" target="_blank" rel="noopener">Prismatic Shards Wiki</a>).<br/>
          • <strong>Incendium (${cnt("EXT_INCENDIUM")} thành tựu):</strong> Trích trực tiếp từ <code>Incendium_Legacy_v5.5.4+26.3.zip</code> (<em>Stardust Labs</em> — <a href="https://stardustlabs.miraheze.org/wiki/Incendium" target="_blank" rel="noopener">Stardust Labs Wiki</a>).<br/>
          • <strong>Dungeons &amp; Taverns (${cnt("EXT_DNT")} thành tựu):</strong> Trích trực tiếp từ gói <code>Dungeons and Taverns v6.2.0</code> &amp; Overhauls (<em>NovaWostra</em> — <a href="https://modrinth.com/datapack/dungeons-and-taverns" target="_blank" rel="noopener">Modrinth</a>).
        </p>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE: WHQ EQUIPMENT BALANCE V2 ====================
  function renderWhq() {
    const branches = DATA.whqBranches || [];
    return `
      ${breadcrumbs("3 Bộ Giáp WHQ V2 (23 Món)")}
      <div class="wiki-title-bar">
        <div>
          <h1>🛡️ 3 Bộ Giáp WHQ V2 — Warden · Hell · Quartz</h1>
          <p class="wiki-subtitle">12 mảnh giáp (đồng nhất <strong>20 Armor / 12 Toughness / 40% KB Res</strong>) + 11 vũ khí/công cụ nhánh • 100% Datapack-First (giữ duy nhất hook Java <code>-10%</code> hồi máu Soul Decay).</p>
        </div>
        <div class="badge-row">
          <span class="badge gold">Bàn Tế Rèn 3D</span>
          <span class="badge emerald">Giữ 100% Phù Phép</span>
        </div>
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>⚖️ Nguyên Tắc Cân Bằng WHQ V2</h4>
        <p style="margin:0;font-size:0.84rem;color:var(--text-muted);line-height:1.65">
          • Cả 3 nhánh đều nâng cấp từ <strong>Netherite gốc</strong> trên Bàn Tế Rèn 3D, giữ <strong>100% phù phép</strong> và khóa nhánh (không đổi chéo, không đè Stellarity/Incendium).<br/>
          • <strong>3 Smithing Template</strong> chỉ nhặt từ thế giới và nhân bản bằng <code>1 Template + 1 Catalyst + 7 Kim Cương → 2 Template</code>.<br/>
          • Chống swap giáp giữ buff, giới hạn stack/cooldown rõ ràng và áp dụng hệ số Boss riêng cho mọi hiệu ứng sát thương/khống chế.
        </p>
      </div>

      ${branches
        .map(
          (br) => `
        <div class="card" style="margin-bottom:16px;border-left:3px solid ${esc(br.color)}">
          <div class="card-title-row" style="margin-bottom:10px">
            ${itemSlot(br.icon, br.name, "md", true)}
            <div style="flex:1">
              <h3 style="color:${esc(br.color)};font-size:1.12rem;margin:0">${esc(br.name)}</h3>
              <div class="sub-id">${esc(br.identity)}</div>
            </div>
            <span class="badge gold">${esc(br.stats)}</span>
          </div>
          <div class="grid-2" style="margin-bottom:12px">
            <div style="padding:10px;border:1px solid var(--border);border-radius:6px;background:var(--surface-slot)">
              <strong style="color:${esc(br.color)}">Mốc 2/4</strong>
              <p style="margin:4px 0 0;font-size:0.83rem;color:var(--text-muted)">${esc(br.set2)}</p>
            </div>
            <div style="padding:10px;border:1px solid var(--border);border-radius:6px;background:var(--surface-slot)">
              <strong style="color:${esc(br.color)}">Mốc 4/4</strong>
              <p style="margin:4px 0 0;font-size:0.83rem;color:var(--text-muted)">${esc(br.set4)}</p>
            </div>
          </div>
          <div class="sub-id" style="margin-bottom:10px">
            • <strong>Boots:</strong> ${esc(br.boots)}<br/>
            • <strong>Template:</strong> ${esc(br.template)}<br/>
            • <strong>Core:</strong> ${esc(br.core)}
          </div>
          <div class="grid-3">
            ${br.weapons
              .map(
                (w) => `
              <div class="card" style="padding:10px">
                <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px">
                  ${itemSlot(w.icon, w.name, "sm", true)}
                  <div>
                    <div style="font-weight:700;color:${esc(br.color)};font-size:0.9rem">${esc(w.name)}</div>
                    <div class="sub-id">${esc(w.role)}</div>
                  </div>
                </div>
                <p style="margin:0;font-size:0.8rem;color:var(--text-muted);line-height:1.5">${esc(w.desc)}</p>
              </div>`
              )
              .join("")}
          </div>
        </div>`
        )
        .join("")}

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE: FOUR ELEMENTS V3.0 & 5 CLASSES ====================
  function renderFourElements() {
    const fe = DATA.fourElements || { pairs: [], celestialEvents: [] };
    const classes = DATA.classes || [];
    return `
      ${breadcrumbs("Tứ Nguyên Tố V3.0 & 5 Chức Nghiệp")}
      <div class="wiki-title-bar">
        <div>
          <h1>🌪️ Tứ Nguyên Tố V3.0 (Spirit Realm) &amp; 5 Chức Nghiệp</h1>
          <p class="wiki-subtitle">8 rig voxel anh hùng (4 Linh Thể + 4 Hộ Vệ), <strong>20 giai đoạn thử thách (A–E)</strong>, Zero-Shader Skill HUD (45 glyph) &amp; 5 Chức Nghiệp mở rộng.</p>
        </div>
        <div class="badge-row">
          <span class="badge gold">${esc(fe.dimension || "spirit_realm")}</span>
          <span class="badge emerald">100% Datapack + SQLite v5</span>
        </div>
      </div>

      <div class="callout" style="margin-bottom:14px">
        <h4>📜 Canon Cổ Quy &amp; Giao Diện Kỹ Năng Zero-Shader</h4>
        <p style="margin:0;font-size:0.84rem;color:var(--text-muted);line-height:1.65">
          • <strong>Vai trò tách bạch:</strong> ${esc(fe.canon || "")}<br/>
          • <strong>Skill HUD &amp; Cấu hình:</strong> ${esc(fe.hud || "")}<br/>
          • <strong>4 Sự kiện Thiên Văn Avatar:</strong> ${(fe.celestialEvents || []).map((ev) => `<span class="badge">${esc(ev)}</span>`).join(" ")}
        </p>
      </div>

      <div class="grid-2" style="margin-bottom:18px">
        ${(fe.pairs || [])
          .map(
            (p) => `
          <div class="card" style="border-top:3px solid ${esc(p.color)}">
            <div class="card-title-row" style="margin-bottom:8px">
              ${itemSlot(p.icon, p.soul, "md", true)}
              <div>
                <h3 style="color:${esc(p.color)};margin:0">${esc(p.element)} — ${esc(p.zone)}</h3>
                <div class="sub-id">Linh Thể: <strong>${esc(p.spirit)}</strong> • Hộ Vệ: <strong>${esc(p.sentinel)}</strong></div>
              </div>
            </div>
            <div class="sub-id" style="margin-bottom:8px">Phần thưởng Linh Thể: <span class="badge gold">${esc(p.soul)}</span></div>
            <ul class="clean" style="font-size:0.82rem;color:var(--text-muted);line-height:1.6">
              ${(p.stages || []).map((st) => `<li>${esc(st)}</li>`).join("")}
            </ul>
          </div>`
          )
          .join("")}
      </div>

      <h2 class="wiki-h2">⚔️ 5 Chức Nghiệp Độc Lập (Cây Kỹ Năng 45 Node — <code>class_codex</code>)</h2>
      <div class="grid-3">
        ${classes
          .map(
            (c) => `
          <div class="card" style="border-left:3px solid ${esc(c.color)}">
            <h3 style="color:${esc(c.color)};margin:0 0 6px">${esc(c.name)}</h3>
            <p style="margin:0;font-size:0.83rem;color:var(--text-muted)">${esc(c.role)}</p>
          </div>`
          )
          .join("")}
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE: MOD RECREATION WAVE 1 & QOL ====================
  function renderModWave1() {
    const mw = DATA.modWave1 || { items: [], qol: [] };
    return `
      ${breadcrumbs("Mod Recreation Wave 1 & QoL")}
      <div class="wiki-title-bar">
        <div>
          <h1>🧩 Mod Recreation Wave 1 — Tiện Ích &amp; Chiến Đấu 100% Datapack</h1>
          <p class="wiki-subtitle">Archer's Paradox (4 mũi tên đặc biệt), More Totems (3 bùa hộ mệnh MC 26.3), XP Tome (cất/rút tối đa 1,395 XP), Better Tridents &amp; 4 QoL sinh tồn.</p>
        </div>
        <div class="badge-row">
          <span class="badge gold">8 Vật Phẩm Mới</span>
          <span class="badge emerald">9 Công Thức 3×3</span>
        </div>
      </div>

      <h2 class="wiki-h2">⚔️ 8 Vật Phẩm Chế Tạo Wave 1</h2>
      <div class="grid-2" style="margin-bottom:18px">
        ${(mw.items || [])
          .map(
            (it) => `
          <div class="card" style="border-left:3px solid ${esc(it.color)}">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px">
              ${itemSlot(it.icon, it.name, "sm", true)}
              <div style="flex:1">
                <div style="font-weight:700;color:${esc(it.color)}">${esc(it.name)}</div>
                <div class="sub-id">${esc(it.mod)} • <code>${esc(it.recipe)}</code></div>
              </div>
            </div>
            <p style="margin:0;font-size:0.83rem;color:var(--text-muted)">${esc(it.desc)}</p>
          </div>`
          )
          .join("")}
      </div>

      <h2 class="wiki-h2">🛠️ 5 Tiện Ích Sinh Tồn (Zero-Lag Datapack)</h2>
      <div class="grid-3">
        ${(mw.qol || [])
          .map(
            (q) => `
          <div class="card">
            <h3 style="color:var(--gold-bright);margin:0 0 6px;font-size:0.96rem">${esc(q.name)}</h3>
            <p style="margin:0;font-size:0.83rem;color:var(--text-muted);line-height:1.55">${esc(q.desc)}</p>
          </div>`
          )
          .join("")}
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 9: WORLDGEN & DATAPACKS ====================
  function renderWorldgen() {
    const dpTotal = DATA.meta.counts.datapacks || (DATA.datapacks.length + 2);
    return `
      ${breadcrumbs(`Thế Giới & ${dpTotal} Datapack 26.3`)}
      <div class="wiki-title-bar">
        <div>
          <h1>🌍 Thế Giới 3 Chiều Không Gian &amp; ${dpTotal} Datapack MC 26.3</h1>
          <p class="wiki-subtitle">Tất cả ${DATA.datapacks.length} Datapack chính chủ Modrinth 26.3 + 2 Datapack cốt lõi &amp; cầu tương thích (<code>Stellarity × Nullscape</code> = 28 biome The End + <code>Spirit Realm</code> 5 biome, 0 xung đột).</p>
        </div>
      </div>

      ${DATA.worldgenShowcases
        .map(
          (w) => `
        <div class="card" style="margin-bottom:16px">
          <div class="card-title-row" style="margin-bottom:12px">
            <img class="pack-logo" src="${esc(w.logo)}" alt="${esc(w.name)}" loading="lazy" />
            <div>
              <h3 style="font-size:1.12rem">${esc(w.name)}</h3>
              <div class="badge-row" style="margin-bottom:4px"><span class="badge gold">${esc(w.dim)}</span></div>
              <div class="sub-id">${esc(w.sub)}</div>
            </div>
          </div>
          ${renderGallery(w.gallery)}
        </div>`
        )
        .join("")}

      <h2 class="wiki-h2">📦 Danh Sách Đầy Đủ ${dpTotal} Datapack Cài Đặt Trên Paper 26.3</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>#</th><th>Datapack</th><th>Nhóm</th><th>Phiên bản</th><th>Vai trò / Thay thế</th></tr></thead>
          <tbody>
            ${DATA.datapacks
              .map(
                (d, i) => `
              <tr>
                <td>${i + 1}</td>
                <td><strong>${esc(d.slug)}</strong></td>
                <td><span class="badge steel">${esc(d.category)}</span></td>
                <td><code>${esc(d.version)}</code></td>
                <td style="color:var(--text-muted)">${esc(d.replaces || d.source)}</td>
              </tr>`
              )
              .join("")}
            <tr>
              <td>${DATA.datapacks.length + 1}</td>
              <td><strong>zzz_trip_stellarity_nullscape_compat_26_3</strong></td>
              <td><span class="badge gold">compat</span></td>
              <td><code>1.0.0</code></td>
              <td style="color:var(--text-muted)">Gộp sạch 28 quần xã The End giữa Stellarity 6.0.1 &amp; Nullscape (0 lỗi)</td>
            </tr>
            <tr>
              <td>${DATA.datapacks.length + 2}</td>
              <td><strong>zzzz_trip_monogatari_26_3</strong></td>
              <td><span class="badge emerald">core_rpg</span></td>
              <td><code>2.0.0</code></td>
              <td style="color:var(--text-muted)">100% Datapack Boss Engine (22 rig 3D + 32 hitbox), WHQ V2 (23 món), Four Elements V3.0 (Spirit Realm · 8 Heroic Rigs · 20 Trial Stages · Skill HUD), 5 Chức Nghiệp, Câu Cá V2 (40 loài), 16 Mắt Ender 3D, 40 SOL &amp; 4 Tab Thành Tựu (92 mốc)</td>
            </tr>
          </tbody>
        </table>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== PAGE 10: INSTALL & CREDITS ====================
  function renderInstall() {
    const rp = DATA.meta.rpStats || { files: 0, sizeMb: "0.00", sha1: "N/A" };
    const dpTotal = DATA.meta.counts.datapacks || 31;
    return `
      ${breadcrumbs("Cài Đặt Server & Credits")}
      <div class="wiki-title-bar">
        <div>
          <h1>🚀 Cài Đặt Server Paper 26.3 (4 Bước) &amp; Credits</h1>
          <p class="wiki-subtitle">Yêu cầu <strong>PaperMC 26.3</strong> + <strong>Java 25 LTS</strong>. Người chơi chỉ cần Minecraft Vanilla 26.3 sạch (tải 1 Unified RP Zero-Shader <code>${esc(rp.sizeMb)} MB</code> — <strong>không cần BetterModel/MythicMobs/Oraxen</strong>).</p>
        </div>
      </div>

      <div class="wiki-article-layout">
        <div>
          <div class="card" style="margin-bottom:14px">
            <h3>4 Bước Triển Khai Máy Chủ</h3>
            <ol style="line-height:1.85;color:var(--text-muted)">
              <li><strong>Đóng gói <code>dist/</code>:</strong> Chạy <code>python tools/download_modrinth_26_3.py</code>, <code>python tools/download_blades_of_majestica.py</code>, <code>python tools/build_step1_compat.py</code>, và <code>python tools/build_step8_quests_and_release.py</code>.</li>
              <li><strong>Cài Plugins:</strong> Chép <code>GravesX 2026.4.9.3</code>, <code>PacketEvents 2.15.1</code>, <code>InteractiveChat 2026.1.3</code>, <code>EssentialsX</code>, <code>PlaceholderAPI</code>, <code>VaultUnlocked</code>, <code>Multiverse-Core</code>, <code>Chunky</code>, <code>SkinsRestorer</code> và build <code>TripMonogatariCore</code> (JDK 25 <code>gradle test build</code>) vào <code>plugins/</code>. Chép <code>dist/plugin-config/GravesX</code> vào <code>plugins/</code>.</li>
              <li><strong>Cài ${dpTotal} Datapacks:</strong> Chép toàn bộ <code>dist/datapacks/*.zip</code> vào <code>&lt;world&gt;/datapacks/</code> trên world mới.</li>
              <li><strong>Gắn 1 Unified Resource Pack (Zero-Shader):</strong> Dùng duy nhất <code>trip_monogatari_unified_rp_26_3.zip</code> (SHA-1: <code>${esc(rp.sha1)}</code>) gắn vào <code>server.properties</code> rồi khởi động server — không cần chạy lệnh reload Boss!</li>
            </ol>
          </div>

          <div class="card">
            <h3>🙏 Nguồn Cộng Đồng &amp; Credits</h3>
            <ul class="clean" style="line-height:1.75">
              <li><strong>Worldgen &amp; Structures (Modrinth 26.3):</strong> Stardust Labs (<code>Terralith</code>, <code>Incendium</code>, <code>Nullscape</code>), Kohara (<code>Stellarity 6.0.1</code>), NovaWostra (<code>Dungeons &amp; Taverns</code> + Overhauls), Biban_Auriu (<code>Towns &amp; Towers</code>), Hoponopono (<code>Hopo</code>), <code>Structory</code>, <code>Explorify</code>, <code>Katter's Structures</code>, <code>Tidal Towns</code>.</li>
              <li><strong>Farming, 3D Weapons &amp; Graves:</strong> Creature Comforts (<code>Crop &amp; Kettle</code>), Eftann (<code>Blades of Majestica</code>), Ranull / Legoman99573 (<code>GravesX</code>), <code>Timber Datapack</code>, <code>warden-pack</code> / <code>hell-pack</code> / <code>quartz-pack</code>.</li>
              <li><strong>Schematic Đấu Trường La Mã Tremorzilla:</strong> <a href="https://www.planetminecraft.com/project/arena-roman-style-survival-friendly/" target="_blank" rel="noopener">Arena - Roman style (Survival Friendly)</a> (PlanetMinecraft).</li>
              <li><strong>Cảm hứng &amp; Tài nguyên Modpack gốc (server cá nhân phi thương mại):</strong> Trip Monogatari Modpack (<code>End Remastered</code>, <code>Aquaculture 2</code>, <code>Nether Depths Upgrade</code>, <code>Alex's Mobs/Caves</code>, <code>Gravestone Dungeons</code>, <code>Illager Additions</code>, <code>The Undead Revamped</code>, <code>Artifacts</code>).</li>
            </ul>
          </div>
        </div>

        <aside class="wiki-infobox">
          <div class="infobox-banner">Thông Số Hệ Thống</div>
          <div class="infobox-emblem">
            <img src="assets/bosses/void_worm.png" width="88" height="88" alt="Void Worm" style="object-fit:contain" />
          </div>
          <table class="infobox-table">
            <tr><th>Nền tảng</th><td>PaperMC 26.3</td></tr>
            <tr><th>Java</th><td>JDK 25 LTS</td></tr>
            <tr><th>Client</th><td>100% Vanilla 26.3</td></tr>
            <tr><th>Unified RP</th><td><code>${esc(rp.sizeMb)} MB</code> (${rp.files} files · Zero-Shader)</td></tr>
            <tr><th>Datapacks</th><td>${dpTotal} gói (0 lỗi 26.3)</td></tr>
            <tr><th>Boss 3D</th><td>100% Datapack (22 Rig · 345 Parts · 32 Hitbox)</td></tr>
            <tr><th>WHQ V2 &amp; Elements</th><td>3 Bộ Giáp (23 món) • 8 Heroic Rigs • 20 Trials • 5 Nghề</td></tr>
          </table>
        </aside>
      </div>

      ${renderNavboxAndFooter()}`;
  }

  // ==================== MODALS (BOSS & WEAPON INFOBOXES) & LIGHTBOX ====================
  const detailModal = document.getElementById("detailModal");
  const detailTitle = document.getElementById("detailTitle");
  const detailBody = document.getElementById("detailBody");
  const lightboxModal = document.getElementById("lightboxModal");
  const lightboxImg = document.getElementById("lightboxImg");
  const lightboxTitle = document.getElementById("lightboxTitle");
  const lightboxCaption = document.getElementById("lightboxCaption");

  function openBossModal(bossId) {
    const b = DATA.bosses.find((x) => x.id === bossId);
    if (!b) return;
    detailTitle.textContent = `#${b.index} ${b.title} — ${b.tier}`;
    detailBody.innerHTML = `
      <div class="grid-2" style="align-items:start;margin-bottom:14px">
        <div class="boss-card-stage" style="height:240px;margin:0;cursor:zoom-in" data-lightbox-src="${esc(b.icon)}" data-lightbox-caption="#${b.index} ${esc(b.title)} (${fmt(b.hp)} HP)">
          <span class="badge ${tierBadgeClass(b.tierKey)} boss-tier-ribbon">${esc(b.tier)}</span>
          <img src="${esc(b.icon)}" alt="${esc(b.title)}" />
        </div>
        <div class="wiki-infobox">
          <div class="infobox-banner">Chỉ Số Chiến Đấu (1 Người)</div>
          <table class="infobox-table">
            <tr><th>Máu (HP)</th><td><strong>${fmt(b.hp)} HP</strong></td></tr>
            <tr><th>Đánh thường</th><td><strong>${b.dmg} DMG</strong></td></tr>
            <tr><th>Giáp / Tốc</th><td>${b.armor} Giáp · Tốc ${b.speed}</td></tr>
            <tr><th>Kháng đẩy lùi</th><td>${Math.round(b.kbRes * 100)}% ${b.fireImmune ? "· 🔥 Miễn Lửa" : ""}</td></tr>
            <tr><th>3 Phase</th><td>${b.hasPhases ? "Phase Gate 65%/45%/35% (2.5s miễn thương)" : "Phase Gate 50% · Mini-Boss"}</td></tr>
            <tr><th>ID Triệu Hồi</th><td><code>${esc(b.mmId)}</code></td></tr>
          </table>
        </div>
      </div>

      <div class="callout">
        <h4>📍 ${b.spawnMode === "SANCTUARY_ALTAR" ? "🏛️ Bàn Tế Triệu Hồi Cố Định (Không Chế Tạo Được · 0 Lệnh)" : "🏰 Công Trình Canh Giữ (Tự Thức Tỉnh 1 Boss / Công Trình)"}</h4>
        <div class="grid-2" style="gap:12px;align-items:center;margin-top:8px">
          <div>
            ${b.bookHint ? `<div class="lore-box" style="margin:0 0 8px"><em>“${esc(b.bookHint)}”</em><div class="sub-id" style="margin-top:4px">— Trích <strong>Biên Niên Sử 20 Boss</strong></div></div>` : ""}
            <p style="margin:0 0 8px;font-size:0.83rem;color:var(--text-muted)">${esc(b.spawnNote)}</p>
            ${b.structures && b.structures.length ? `<div class="badge-row">${b.structures.map((st) => `<span class="badge steel"><code>${esc(st)}</code></span>`).join("")}</div>` : ""}
          </div>
          ${b.habitatImg ? `<figure style="margin:0;cursor:zoom-in" data-lightbox-src="${esc(b.habitatImg)}" data-lightbox-caption="${esc(b.title)} — ${esc(b.habitatCaption || "")}">
            <img src="${esc(b.habitatImg)}" alt="${esc(b.habitatCaption || b.title)}" style="width:100%;height:150px;object-fit:cover;border-radius:6px;border:1px solid var(--border-gold);display:block" loading="lazy" />
            <figcaption class="sub-id" style="margin-top:4px;text-align:center">🏞️ ${esc(b.habitatCaption || "Địa hình & Công trình")}</figcaption>
          </figure>` : ""}
        </div>
      </div>

      ${b.summon ? `<h4 class="wiki-h2" style="margin-top:12px">🕯️ Công Thức Chế Tạo Vật Phẩm Triệu Hồi: ${esc(b.summon.name)}</h4>${renderCraftingGui(b.summon.grid, b.icon, b.summon.name, `Tìm <strong>Bàn Tế Triệu Hồi</strong> tại <strong>${esc(b.sanctuaryName || "Đền Triệu Hồi")}</strong> rồi <strong>ném (<code>Q</code>)</strong> vật phẩm này lên mặt bệ → Nghi thức 3 giây (KHÔNG cần dòng lệnh!).`)}` : ""}

      ${b.v3Signature ? `<div class="callout" style="margin-bottom:14px;border-left:3px solid var(--gold-bright)">
        <h4>🎯 Cơ Chế Chữ Ký V3 &amp; Cửa Sổ Phản Công</h4>
        <p style="margin:6px 0 0;font-size:0.84rem;color:var(--text-main)">${esc(b.v3Signature)}</p>
      </div>` : ""}

      <h4 class="wiki-h2" style="margin-top:14px">⚔️ Bộ Kỹ Năng Chiến Đấu &amp; Nhận Diện Hạt (Telegraph VFX)</h4>
      <div class="table-wrap" style="margin-bottom:14px">
        <table>
          <thead><tr><th>Kỹ năng</th><th>Loại</th><th>Sát thương / AoE</th><th>Nhận diện Hạt &amp; Cách Né</th></tr></thead>
          <tbody>
            ${b.skills
              .map(
                (s) => `
              <tr>
                <td><strong>${esc(s.viName || s.name)}</strong><div class="sub-id"><code>${esc(s.name)}</code> · ${s.cooldown}s</div></td>
                <td><span class="badge ${s.type.includes("Tuyệt") ? "crimson" : s.type.includes("Tỷ") || s.type.includes("Muội") ? "burgundy" : "steel"}">${esc(s.type)}</span></td>
                <td><strong style="color:var(--gold-bright)">${s.damage} DMG</strong><div class="sub-id">${s.radius} block</div></td>
                <td style="font-size:0.82rem;color:var(--text-muted)">${esc(s.vfx || "Vòng hạt cảnh báo trước khi ra đòn.")}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <h4 class="wiki-h2" style="margin-top:10px">🎁 Phần Thưởng Rơi Ra (DropTable)</h4>
      <div class="grid-2">
        <div class="card">
          <div style="font-size:0.82rem;color:var(--text-muted)">
            • <strong>450 EXP</strong> + <strong>100% Chiến Lợi Phẩm:</strong> <span style="color:${esc(b.trophyColor)}">${esc(b.trophyName)}</span><br/>
            ${b.eyeDrop ? `• <strong>100% Mắt Ender 3D:</strong> ${esc(b.eyeDrop)}` : "• Dùng Trophy rèn Thần Binh 3D tại Bàn Tế Rèn"}
          </div>
        </div>
        ${b.signatureWeapon
          ? `<div class="card clickable" data-weapon-modal="${esc(b.signatureWeaponId)}">
              <div class="card-title-row" style="margin:0">
                ${itemSlot(b.signatureWeaponIcon, b.signatureWeapon)}
                <div>
                  <div style="font-size:0.74rem;color:var(--text-dim)">Thần Binh Đặc Trưng (25% rơi thẳng)</div>
                  <strong style="color:var(--gold-bright)">${esc(b.signatureWeapon)} →</strong>
                </div>
              </div>
            </div>`
          : ""}
      </div>`;
    detailModal.classList.add("open");
  }

  function openWeaponModal(weaponId) {
    const w = DATA.weapons.find((x) => x.id === weaponId);
    if (!w) return;
    detailTitle.textContent = `${w.name} (Tier ${w.tier})`;
    detailBody.innerHTML = `
      <div class="grid-2" style="align-items:start;margin-bottom:14px">
        <div class="boss-card-stage" style="height:210px;margin:0;cursor:zoom-in" data-lightbox-src="${esc(w.icon)}" data-lightbox-caption="${esc(w.name)} (Tier ${w.tier})">
          <span class="badge ${weaponTierClass(w.tier)} boss-tier-ribbon">Tier ${w.tier}</span>
          <img src="${esc(w.icon)}" alt="${esc(w.name)}" />
        </div>
        <div class="wiki-infobox">
          <div class="infobox-banner">Thông Số Phần Thưởng Boss V2</div>
          <table class="infobox-table">
            <tr><th>Phân loại</th><td><strong>${esc(w.categoryLabel || "Vũ Khí")}</strong> · ${esc(w.roleLabel || "")}</td></tr>
            <tr><th>Cấp độ</th><td><strong>Tier ${w.tier}</strong> • Bất Hoại (<code>Unbreakable</code>)</td></tr>
            <tr><th>Vật phẩm nền</th><td><code>${esc(w.base)}</code></td></tr>
            ${w.dmg !== null ? `<tr><th>Sát thương</th><td><strong>${w.dmg} DMG</strong> (${w.atkPerSec} đòn/giây${w.reach ? ` · ${w.reach > 0 ? `+${w.reach}` : w.reach} tầm đánh` : ""})</td></tr>` : ""}
            ${w.shieldArmor ? `<tr><th>Giáp Tay Phụ</th><td><strong>+${w.shieldArmor} Giáp</strong>${w.shieldKb ? ` · +${Math.round(w.shieldKb * 100)}% KB` : ""}</td></tr>` : ""}
            ${w.category === "focus" ? `<tr><th>Hồi chiêu (CD)</th><td><strong>${w.useCd || 10} giây</strong> (Chuột Phải · <code>use_cooldown</code>)</td></tr>` : ""}
            ${w.category === "armor" ? `<tr><th>Chỉ số Giáp</th><td><strong>+8 Giáp · +2 Toughness · +15% KB</strong> (đánh đổi <code>-5% Tốc chạy</code>)</td></tr>` : ""}
            ${w.curioSlot ? `<tr><th>Ô Phụ Kiện</th><td><code>/trip curios</code> → <strong>${esc(w.curioSlot.toUpperCase())}</strong> hoặc Tay Phụ</td></tr>` : ""}
            <tr><th>Boss nguồn</th><td>${esc(w.bossTitle)}</td></tr>
            <tr><th>ID Loot</th><td><code>${esc(w.id)}</code></td></tr>
          </table>
        </div>
      </div>

      <div class="callout burgundy">
        <h4 style="color:${esc(w.passiveColor)}">✦ [${esc(w.triggerLabel)}] ${esc(w.passiveName)}</h4>
        <p style="margin:0 0 6px;font-size:0.87rem">${esc(w.passiveDesc)}</p>
        <div class="weapon-flavor">${esc(w.flavor)}</div>
      </div>

      <div class="callout">
        <h4>⚒️ Cách Sở Hữu &amp; Rèn Trên Bàn Tế Thế Giới (Chuẩn Stellarity)</h4>
        ${w.craftGrid
          ? `<p style="margin:0 0 10px;font-size:0.84rem;color:var(--text-muted)">${esc(w.lore)}</p>${renderCraftingGui(w.craftGrid, w.icon, w.name, "Chế tạo trực tiếp 100% trên Bàn Chế Tạo (Crafting Table) hoặc săn Boss tương ứng (20% rơi trực tiếp).")}`
          : `<p style="margin:0;font-size:0.84rem;color:var(--text-muted);line-height:1.65">${esc(w.lore)}<br/>• <strong>Rơi trực tiếp 25%</strong> khi hạ <strong>${esc(w.bossTitle)}</strong>.<br/>• <strong>Rèn chắc chắn 100% trên Bàn Tế Rèn Thần Binh:</strong> Sau khi hạ Boss, một Bàn Tế phát sáng mọc ngay tại chỗ (hoặc dựng ở nhà bằng <strong>Lõi Bàn Tế</strong>). Ném (<code>Q</code>) <code>${esc(w.base)}</code> + <strong>Chiến Lợi Phẩm Boss</strong> lên mặt Bàn Tế → hợp nhất tức thì &amp; <strong>giữ nguyên 100% Phù Phép (Enchantments)</strong>!<br/>• <em>Mẹo:</em> Ném <strong>Sách Ấn Ký Trống</strong> (rơi từ Boss) lên Bàn Tế để nhận <strong>Thần Binh Cổ Thư</strong> tra cứu đủ 24 công thức trong game!</p>`}
      </div>`;
    detailModal.classList.add("open");
  }

  function openLightbox(src, caption) {
    lightboxImg.src = src;
    lightboxTitle.textContent = caption || "Xem Phóng To";
    lightboxCaption.textContent = caption || "";
    lightboxModal.classList.add("open");
  }

  // ==================== INTEGRATED LIVE SEARCH DROPDOWN (ENDLESSTRAVELER UX) ====================
  const searchInput = document.getElementById("liveSearchInput");
  const searchClear = document.getElementById("liveSearchClear");
  const searchDrop = document.getElementById("liveSearchDropdown");

  function renderLiveSearch(rawQuery) {
    const q = (rawQuery || "").trim().toLowerCase();
    searchClear.hidden = !q;
    if (!q) {
      searchDrop.hidden = true;
      return;
    }

    const groups = [];
    const raceHits = (DATA.races || []).filter((r) => r.name.toLowerCase().includes(q) || r.en.toLowerCase().includes(q) || r.passive.toLowerCase().includes(q) || r.utility.toLowerCase().includes(q));
    if (raceHits.length) {
      groups.push({
        label: "🧬 Chủng Tộc (Tộc Hệ V0.2)",
        items: raceHits.slice(0, 4).map((r) => ({ icon: r.icon, px: true, title: `${r.name} (${r.en})`, sub: r.passive, action: `data-nav="races"` })),
      });
    }
    const elHits = (DATA.elements || []).filter((e) => e.name.toLowerCase().includes(q) || e.en.toLowerCase().includes(q) || e.skill.toLowerCase().includes(q) || e.desc.toLowerCase().includes(q));
    if (elHits.length) {
      groups.push({
        label: "⚡ Nguyên Tố (Kỹ Năng Chủ Động)",
        items: elHits.slice(0, 4).map((e) => ({ icon: e.icon, px: true, title: `${e.name} — ${e.skill} (${e.baseCd}s)`, sub: e.desc, action: `data-nav="races"` })),
      });
    }
    const mwHits = ((DATA.modWave1 && DATA.modWave1.items) || []).filter((it) => `${it.name} ${it.mod} ${it.desc} ${it.recipe}`.toLowerCase().includes(q)).slice(0, 6);
    if (mwHits.length) {
      groups.push({
        label: "🧩 Mod Wave 1 & QoL",
        items: mwHits.map((it) => ({ icon: it.icon, px: true, title: it.name, sub: `${it.mod} · ${it.desc}`, action: `data-nav="wave1"` })),
      });
    }
    const bossHits = DATA.bosses.filter((b) => b.title.toLowerCase().includes(q) || b.mmId.toLowerCase().includes(q) || b.spawnNote.toLowerCase().includes(q)).slice(0, 5);
    if (bossHits.length) {
      groups.push({
        label: "🐉 Boss 3D",
        items: bossHits.map((b) => ({ icon: b.icon, title: b.title, sub: `${b.tier} · ${fmt(b.hp)} HP`, action: `data-boss-modal="${esc(b.id)}"` })),
      });
    }
    const wepHits = DATA.weapons.filter((w) => w.name.toLowerCase().includes(q) || w.passiveName.toLowerCase().includes(q) || w.passiveDesc.toLowerCase().includes(q)).slice(0, 6);
    if (wepHits.length) {
      groups.push({
        label: "⚔️ Thần Binh 3D",
        items: wepHits.map((w) => ({ icon: w.icon, title: w.name, sub: `Tier ${w.tier} · ${w.passiveName}`, action: `data-weapon-modal="${esc(w.id)}"` })),
      });
    }
    const whqItems = (DATA.whqBranches || []).flatMap((br) => [
      { icon: br.icon, title: br.name, sub: `${br.set2} · ${br.set4}`, kw: `${br.id} ${br.name} ${br.set2} ${br.set4}`.toLowerCase() },
      ...br.weapons.map((w) => ({ icon: w.icon, title: w.name, sub: `${br.id.toUpperCase()} · ${w.desc}`, kw: `${w.id} ${w.name} ${w.role} ${w.desc}`.toLowerCase() })),
    ]).filter((it) => it.kw.includes(q)).slice(0, 6);
    if (whqItems.length) {
      groups.push({
        label: "🛡️ WHQ Equipment Balance V2",
        items: whqItems.map((it) => ({ icon: it.icon, px: true, title: it.title, sub: it.sub, action: `data-nav="whq"` })),
      });
    }
    const eyeHits = DATA.eyes.filter((e) => e.name.toLowerCase().includes(q) || e.en.toLowerCase().includes(q) || e.source.toLowerCase().includes(q)).slice(0, 4);
    if (eyeHits.length) {
      groups.push({
        label: "👁️ Mắt Ender 3D",
        items: eyeHits.map((e) => ({ icon: e.icon, px: true, title: `${e.name} (${e.en})`, sub: `${e.rate} · ${e.source}`, action: `data-nav="eyes"` })),
      });
    }
    const artHits = DATA.artifacts.filter((a) => a.name.toLowerCase().includes(q) || a.desc.toLowerCase().includes(q) || (a.source || "").toLowerCase().includes(q)).slice(0, 5);
    if (artHits.length) {
      groups.push({
        label: "💍 Cổ Vật & Phụ Kiện",
        items: artHits.map((a) => ({ icon: a.icon, px: !a.is3dHat, title: a.name, sub: `${a.source || "Trip Monogatari"} · ${a.desc}`, action: `data-nav="artifacts"` })),
      });
    }
    const fishHits = DATA.fish.filter((f) => f.name.toLowerCase().includes(q) || f.en.toLowerCase().includes(q) || f.effect.toLowerCase().includes(q) || (f.source || "").toLowerCase().includes(q)).slice(0, 5);
    if (fishHits.length) {
      groups.push({
        label: "🐟 Cá Đặc Sản (3 Chiều)",
        items: fishHits.map((f) => ({ icon: f.icon, px: true, title: f.name, sub: `${f.source || "Trip Monogatari"} · ${f.effect}`, action: `data-nav="fishing"` })),
      });
    }

    if (!groups.length) {
      searchDrop.innerHTML = `<div style="padding:12px;text-align:center;color:var(--text-muted);font-size:0.84rem">Không tìm thấy kết quả cho "<strong>${esc(rawQuery)}</strong>".</div>`;
    } else {
      searchDrop.innerHTML = groups
        .map(
          (g) => `
          <div class="ls-group-head"><span>${g.label}</span><span>${g.items.length}</span></div>
          ${g.items
            .map(
              (it) => `
            <div class="search-result" ${it.action}>
              ${itemSlot(it.icon, it.title, "sm", it.px)}
              <div style="min-width:0;flex:1">
                <div style="font-weight:600;color:var(--gold-bright);font-size:0.85rem">${esc(it.title)}</div>
                <div class="sub-id" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(it.sub)}</div>
              </div>
            </div>`
            )
            .join("")}`
        )
        .join("");
    }
    searchDrop.hidden = false;
  }

  // ==================== MAIN RENDER DISPATCH ====================
  function renderMain() {
    switch (state.section) {
      case "guide": appEl.innerHTML = renderGuide(); break;
      case "races": appEl.innerHTML = renderRaces(); break;
      case "elements": appEl.innerHTML = renderFourElements(); break;
      case "bosses": appEl.innerHTML = renderBosses(); break;
      case "weapons": appEl.innerHTML = renderWeapons(); break;
      case "whq": appEl.innerHTML = renderWhq(); break;
      case "wave1": appEl.innerHTML = renderModWave1(); break;
      case "tierlist": appEl.innerHTML = renderTierList(); break;
      case "artifacts": appEl.innerHTML = renderArtifacts(); break;
      case "eyes": appEl.innerHTML = renderEyes(); break;
      case "fishing": appEl.innerHTML = renderFishing(); break;
      case "quests": appEl.innerHTML = renderQuests(); break;
      case "worldgen": appEl.innerHTML = renderWorldgen(); break;
      case "install": appEl.innerHTML = renderInstall(); break;
      default: appEl.innerHTML = renderPortal(); break;
    }
    bindPageControls();
  }

  function bindPageControls() {
    const calcSel = document.getElementById("calcBossSelect");
    const calcRng = document.getElementById("calcPlayersRange");
    if (calcSel && calcRng) {
      const updateCalc = () => {
        state.calcBossId = calcSel.value;
        state.calcPlayers = parseInt(calcRng.value, 10) || 1;
        renderMain();
      };
      calcSel.addEventListener("change", updateCalc);
      calcRng.addEventListener("input", () => {
        state.calcPlayers = parseInt(calcRng.value, 10) || 1;
        const b = DATA.bosses.find((x) => x.id === state.calcBossId) || DATA.bosses[0];
        const sc = scaleBossStats(b, state.calcPlayers);
        document.getElementById("calcPlayersVal").textContent = state.calcPlayers;
        document.getElementById("calcHpOut").textContent = fmt(sc.hp);
        document.getElementById("calcDmgOut").textContent = sc.dmg;
        document.getElementById("calcMultOut").textContent = `${sc.dmgMult}%`;
        document.getElementById("calcShareOut").textContent = fmt(sc.minShare);
      });
    }

    const bSearch = document.getElementById("bossSearchInput");
    if (bSearch) {
      bSearch.addEventListener("input", (e) => {
        state.bossQuery = e.target.value;
        renderMain();
        const el = document.getElementById("bossSearchInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }

    const wSearch = document.getElementById("weaponSearchInput");
    if (wSearch) {
      wSearch.addEventListener("input", (e) => {
        state.weaponQuery = e.target.value;
        renderMain();
        const el = document.getElementById("weaponSearchInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }

    const tSearch = document.getElementById("tierSearchInput");
    if (tSearch) {
      tSearch.addEventListener("input", (e) => {
        state.tierQuery = e.target.value;
        renderMain();
        const el = document.getElementById("tierSearchInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }

    const qSearch = document.getElementById("questSearchInput");
    if (qSearch) {
      qSearch.addEventListener("input", (e) => {
        state.questQuery = e.target.value;
        renderMain();
        const el = document.getElementById("questSearchInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }

    const resetEyes = document.getElementById("resetEyesBtn");
    if (resetEyes) {
      resetEyes.addEventListener("click", () => {
        state.checkedEyes.clear();
        saveCheckedEyes();
        renderMain();
      });
    }
  }

  // ==================== GLOBAL EVENTS ====================
  const sidebar = document.getElementById("sidebar");
  const scrim = document.getElementById("sidebarScrim");
  function closeSidebarMobile() {
    sidebar.classList.remove("open");
    scrim.classList.remove("open");
  }

  document.getElementById("menuToggle").addEventListener("click", () => {
    sidebar.classList.toggle("open");
    scrim.classList.toggle("open");
  });
  scrim.addEventListener("click", closeSidebarMobile);

  document.getElementById("themeToggle").addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("tm_wiki_theme", next); } catch (_) {}
  });

  document.getElementById("closeDetailBtn").addEventListener("click", () => detailModal.classList.remove("open"));
  detailModal.addEventListener("click", (e) => { if (e.target === detailModal) detailModal.classList.remove("open"); });

  document.getElementById("closeLightboxBtn").addEventListener("click", () => lightboxModal.classList.remove("open"));
  lightboxModal.addEventListener("click", (e) => { if (e.target === lightboxModal) lightboxModal.classList.remove("open"); });

  searchInput.addEventListener("input", (e) => renderLiveSearch(e.target.value));
  searchInput.addEventListener("focus", (e) => { if (e.target.value.trim()) renderLiveSearch(e.target.value); });
  searchClear.addEventListener("click", () => {
    searchInput.value = "";
    searchClear.hidden = true;
    searchDrop.hidden = true;
    searchInput.focus();
  });

  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      searchInput.focus();
      searchInput.select();
    } else if (e.key === "Escape") {
      detailModal.classList.remove("open");
      lightboxModal.classList.remove("open");
      searchDrop.hidden = true;
    }
  });

  document.addEventListener("click", (e) => {
    if (!e.target.closest("#liveSearchWrap")) searchDrop.hidden = true;

    const navEl = e.target.closest("[data-nav]");
    if (navEl) {
      e.preventDefault();
      searchDrop.hidden = true;
      navigate(navEl.getAttribute("data-nav"));
      return;
    }
    const bossEl = e.target.closest("[data-boss-modal]");
    if (bossEl) {
      searchDrop.hidden = true;
      openBossModal(bossEl.getAttribute("data-boss-modal"));
      return;
    }
    const wepEl = e.target.closest("[data-weapon-modal]");
    if (wepEl) {
      searchDrop.hidden = true;
      openWeaponModal(wepEl.getAttribute("data-weapon-modal"));
      return;
    }
    const lbEl = e.target.closest("[data-lightbox-src]");
    if (lbEl) {
      openLightbox(lbEl.getAttribute("data-lightbox-src"), lbEl.getAttribute("data-lightbox-caption"));
      return;
    }
    const bTier = e.target.closest("[data-boss-tier]");
    if (bTier) { state.bossTier = bTier.getAttribute("data-boss-tier"); renderMain(); return; }
    const rPick = e.target.closest("[data-race-pick]");
    if (rPick) { state.selectedRaceId = rPick.getAttribute("data-race-pick"); renderMain(); return; }
    const ePick = e.target.closest("[data-element-pick]");
    if (ePick) { state.selectedElementId = ePick.getAttribute("data-element-pick"); renderMain(); return; }
    const wTier = e.target.closest("[data-weapon-tier]");
    if (wTier) { state.weaponTier = wTier.getAttribute("data-weapon-tier"); renderMain(); return; }
    const wCat = e.target.closest("[data-weapon-cat]");
    if (wCat) { state.weaponCat = wCat.getAttribute("data-weapon-cat"); renderMain(); return; }
    const tRank = e.target.closest("[data-tier-rank]");
    if (tRank) { state.tierRank = tRank.getAttribute("data-tier-rank"); renderMain(); return; }
    const tSrc = e.target.closest("[data-tier-src]");
    if (tSrc) { state.tierSource = tSrc.getAttribute("data-tier-src"); renderMain(); return; }
    const aSrc = e.target.closest("[data-art-src]");
    if (aSrc) { state.artifactSource = aSrc.getAttribute("data-art-src"); renderMain(); return; }
    const aSlot = e.target.closest("[data-art-slot]");
    if (aSlot) { state.artifactSlot = aSlot.getAttribute("data-art-slot"); renderMain(); return; }
    const fZone = e.target.closest("[data-fish-zone]");
    if (fZone) { state.fishZone = fZone.getAttribute("data-fish-zone"); renderMain(); return; }
    const qTab = e.target.closest("[data-quest-tab]");
    if (qTab) { state.questTab = qTab.getAttribute("data-quest-tab"); renderMain(); return; }
    const eyeEl = e.target.closest("[data-eye-toggle]");
    if (eyeEl) {
      const id = eyeEl.getAttribute("data-eye-toggle");
      if (state.checkedEyes.has(id)) state.checkedEyes.delete(id);
      else state.checkedEyes.add(id);
      saveCheckedEyes();
      renderMain();
    }
  });

  window.addEventListener("hashchange", () => {
    const h = window.location.hash.replace(/^#/, "");
    if (h && ALL_SECTIONS.some((s) => s.id === h) && h !== state.section) {
      state.section = h;
      renderNav();
      renderMain();
    }
  });

  // Boot
  const initHash = window.location.hash.replace(/^#/, "");
  if (initHash && ALL_SECTIONS.some((s) => s.id === initHash)) state.section = initHash;
  renderNav();
  renderMain();
})();
