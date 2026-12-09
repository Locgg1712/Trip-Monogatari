/* ==========================================================================
   Trip Monogatari Wiki — Interactive SPA Engine (Paper 26.3 RPG Encyclopedia)
   ========================================================================== */
(function () {
  "use strict";

  const DATA = window.TM_WIKI_DATA;
  const appEl = document.getElementById("appContent");
  if (!DATA) {
    appEl.innerHTML = '<div class="callout">Không tải được <code>data.js</code>. Hãy kiểm tra file nằm cùng thư mục với <code>index.html</code>.</div>';
    return;
  }

  const NAV_GROUPS = [
    {
      label: "Tổng Quan",
      items: [
        { id: "portal", label: "Trang Chính", badge: "Portal" },
        { id: "guide", label: "Cẩm Nang & Lệnh", badge: "Tân Thủ" },
      ],
    },
    {
      label: "Nội Dung Cốt Lõi",
      items: [
        { id: "bosses", label: "20 Boss 3D & Scaling", badge: DATA.meta.counts.bosses },
        { id: "eyes", label: "16 Mắt Ender 3D", badge: "12/16 Mở" },
        { id: "weapons", label: "24 Vũ Khí Boss 3D", badge: "Tier 1–5" },
        { id: "artifacts", label: "16 Cổ Vật & Curios", badge: "6 Ô GUI" },
        { id: "fishing", label: "Ẩm Thực (SOL) & Câu Cá", badge: `${DATA.meta.counts.fish} Cá` },
        { id: "quests", label: "5 Chương Nhiệm Vụ", badge: `${DATA.meta.counts.quests} Mốc` },
      ],
    },
    {
      label: "Thế Giới & Triển Khai",
      items: [
        { id: "worldgen", label: "Thế Giới & 25 Datapack", badge: "26.3" },
        { id: "install", label: "Cài Đặt Server & Credits", badge: "4 Bước" },
      ],
    },
  ];

  const state = {
    section: "portal",
    bossTier: "ALL",
    bossQuery: "",
    calcBossId: DATA.bosses.find((b) => b.id === "void_worm")?.id || DATA.bosses[0].id,
    calcPlayers: 3,
    weaponTier: "ALL",
    weaponQuery: "",
    artifactSlot: "ALL",
    fishZone: "ALL",
    questChapter: "ALL",
    checkedEyes: loadCheckedEyes(),
  };

  function loadCheckedEyes() {
    try {
      const raw = localStorage.getItem("tm_wiki_eyes");
      return raw ? new Set(JSON.parse(raw)) : new Set();
    } catch (_) {
      return new Set();
    }
  }
  function saveCheckedEyes() {
    try {
      localStorage.setItem("tm_wiki_eyes", JSON.stringify([...state.checkedEyes]));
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

  const fmt = (n) => Number(n || 0).toLocaleString("vi-VN", { maximumFractionDigits: 1 });

  function tierBadgeClass(tierKey) {
    if (tierKey === "WORLD_BOSS") return "world";
    if (tierKey === "DUNGEON_BOSS") return "dungeon";
    if (tierKey === "RAID_BOSS") return "raid";
    return "mini";
  }

  function renderCraftingGrid(pattern, keyMap, resultLabel, resultIcon) {
    if (!pattern || !keyMap) return "";
    const cells = [];
    for (let r = 0; r < 3; r++) {
      const row = (pattern[r] || "   ").padEnd(3, " ");
      for (let c = 0; c < 3; c++) {
        const ch = row[c];
        const ing = ch !== " " ? keyMap[ch] : null;
        const short = ing ? ing.replace("minecraft:", "").replace(/_/g, " ") : "";
        cells.push(`<div class="mc-slot" title="${esc(ing || "Trống")}">${esc(short.slice(0, 12))}</div>`);
      }
    }
    return `
      <div class="mc-craft-wrap">
        <div class="mc-grid-3x3">${cells.join("")}</div>
        <div class="mc-arrow">➔</div>
        <div class="mc-slot out" title="${esc(resultLabel)}">
          ${resultIcon ? `<img class="px-icon" src="${esc(resultIcon)}" width="36" height="36" alt="${esc(resultLabel)}" />` : "✦"}
        </div>
      </div>`;
  }

  function renderNav() {
    const nav = document.getElementById("navList");
    nav.innerHTML = NAV_GROUPS.map(
      (g) => `
      <div class="nav-group-label">${esc(g.label)}</div>
      ${g.items
        .map(
          (it) => `
        <button class="nav-item ${state.section === it.id ? "active" : ""}" data-nav="${esc(it.id)}" type="button">
          <span>${esc(it.label)}</span>
          <span class="nav-badge">${esc(it.badge)}</span>
        </button>`
        )
        .join("")}`
    ).join("");

    document.querySelectorAll(".wiki-tab").forEach((tab) => {
      tab.classList.toggle("active", tab.dataset.nav === state.section);
    });
  }

  function footerHtml() {
    return `
      <footer class="wiki-footer">
        <span>🌿 <strong>Trip Monogatari Wiki</strong> • PaperMC 26.3 • 100% Vanilla Client</span>
        <span>Dữ liệu sinh trực tiếp từ mã nguồn (Single Source of Truth) • <a href="${esc(DATA.meta.repoUrl)}" target="_blank" rel="noopener">GitHub Repo</a></span>
      </footer>`;
  }

  // ==================== SECTION RENDERERS ====================
  function renderPortal() {
    const c = DATA.meta.counts;
    return `
      <div class="hero-banner">
        <h1 class="wiki-serif" style="color:var(--gold-bright)">Trip Monogatari — Bách Khoa Toàn Thư Paper 26.3</h1>
        <p>Tái hiện trọn vẹn trải nghiệm phiêu lưu – săn Boss – nấu ăn – câu cá – khám phá hầm ngục của modpack <strong>Trip Monogatari</strong> ngay trên <strong>Paper 26.3</strong> mà người chơi chỉ cần vào bằng <strong>Minecraft Vanilla 26.3 sạch</strong>.</p>
        <div class="badge-row" style="margin-top:12px">
          <span class="badge ok">20 TPS Zero-Tick Architecture</span>
          <span class="badge world">Stellarity × Nullscape (28 End Biomes)</span>
          <span class="badge mini">BetterModel 3.8 + MythicMobs 5.14</span>
          <span class="badge dungeon">TripMonogatariCore Java Plugin</span>
        </div>
      </div>

      <div class="stat-grid">
        <div class="stat-card" data-nav="bosses"><div class="stat-val">${c.bosses}</div><div class="stat-lbl">Boss 3D (.bbmodel)</div></div>
        <div class="stat-card" data-nav="eyes"><div class="stat-val">${c.eyes}</div><div class="stat-lbl">Mắt Ender 3D (Chọn 12)</div></div>
        <div class="stat-card" data-nav="weapons"><div class="stat-val">${c.weapons}</div><div class="stat-lbl">Vũ Khí & Khiên Boss 3D</div></div>
        <div class="stat-card" data-nav="artifacts"><div class="stat-val">${c.artifacts}</div><div class="stat-lbl">Cổ Vật & Mũ RPG 3D</div></div>
        <div class="stat-card" data-nav="fishing"><div class="stat-val">${c.fish} + ${c.rods}</div><div class="stat-lbl">Cá Đặc Sản & Cần Câu</div></div>
        <div class="stat-card" data-nav="quests"><div class="stat-val">5 Chương</div><div class="stat-lbl">${c.quests} Mốc Nhiệm Vụ</div></div>
        <div class="stat-card" data-nav="worldgen"><div class="stat-val">${c.datapacks}</div><div class="stat-lbl">Datapack 26.3 Đồng Bộ</div></div>
        <div class="stat-card" data-nav="fishing"><div class="stat-val">+10 ❤</div><div class="stat-lbl">SOL: Carrot (${c.solFoods} Món)</div></div>
      </div>

      <h2>🖼️ Thư Viện Hình Ảnh Thực Tế (Nhấn Để Phóng To)</h2>
      <div class="wiki-gallery">
        ${DATA.gallery
          .map(
            (g) => `
          <figure class="gallery-card" style="margin:0" data-lightbox-src="${esc(g.src)}" data-lightbox-caption="${esc(g.caption)}">
            <img src="${esc(g.src)}" alt="${esc(g.caption)}" loading="lazy" />
            <figcaption class="gallery-caption">${esc(g.caption)}</figcaption>
          </figure>`
          )
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderGuide() {
    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › Cẩm Nang Tân Thủ & Lệnh</div>
      <h1>Cẩm Nang Tân Thủ & Hệ Thống Lệnh</h1>
      <div class="callout gold">
        <strong>Bắt đầu nhanh trong 30 giây:</strong> Khi vừa vào server, nhấn phím <kbd>L</kbd> xem <strong>5 Chương Nhiệm Vụ</strong>, gõ <code>/trigger tm_dialog</code> để mở bảng điều khiển trung tâm, và gõ <code>/trip</code> để mở <strong>6 Ô Phụ Kiện Cổ Vật</strong>!
      </div>

      <h2>1. Danh Sách Lệnh Quan Trọng</h2>
      <div class="wiki-table-wrap">
        <table class="wiki-table">
          <thead><tr><th>Lệnh / Phím</th><th>Vai trò</th><th>Công dụng</th></tr></thead>
          <tbody>
            ${DATA.commands
              .map(
                (c) => `
              <tr>
                <td><code>${esc(c.cmd)}</code></td>
                <td><span class="badge ${c.role === "Admin" ? "raid" : "ok"}">${esc(c.role)}</span></td>
                <td>${esc(c.desc)}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <h2>2. Cơ Chế Sinh Tồn Độc Quyền (TripMonogatariCore + Datapack)</h2>
      <div class="card-grid">
        <div class="wiki-card" style="cursor:default">
          <strong>🪓 Chặt Cây & Rụng Lá Nhanh</strong>
          <p style="margin:0;color:var(--text-muted);font-size:0.86rem">Cài sẵn <code>Timber</code> + bộ <strong>Rụng Lá Nhanh 0-lag</strong> trong Datapack lõi (chỉ dọn lá tự nhiên, giữ nguyên lá trang trí người chơi đặt). Có thể bật/tắt trong <code>/trigger tm_dialog</code>.</p>
        </div>
        <div class="wiki-card" style="cursor:default">
          <strong>🗿 Waystones Dịch Chuyển</strong>
          <p style="margin:0;color:var(--text-muted);font-size:0.86rem"><code>Shift + Chuột phải</code> vào bất kỳ khối <strong>Lodestone</strong> nào để lưu điểm Waystone cá nhân (tối đa 16 điểm). Gõ <code>/trip waystone &lt;tên&gt;</code> để dịch chuyển xuyên chiều không gian!</p>
        </div>
        <div class="wiki-card" style="cursor:default">
          <strong>✝ Mộ Giữ Đồ (Corpse Grave)</strong>
          <p style="margin:0;color:var(--text-muted);font-size:0.86rem">Khi tử vong, toàn bộ đồ &amp; 75% EXP được cất an toàn vào SQLite thay vì văng mất. Quay lại tọa độ chết trong vòng 6 block và gõ <code>/trip grave</code> để nhận lại chống dupe!</p>
        </div>
        <div class="wiki-card" style="cursor:default">
          <strong>☀ Nhiệt Độ & 💧 Khát Nước</strong>
          <p style="margin:0;color:var(--text-muted);font-size:0.86rem">Hiển thị gọn trên ActionBar mỗi 2 giây (0 spam packet). Uống nước, mật ong, sữa hoặc ăn trái cây mọng để hồi độ khát; cẩn thận nóng ở Nether &amp; lạnh cóng ở đỉnh tuyết!</p>
        </div>
      </div>
      ${footerHtml()}`;
  }

  function renderBosses() {
    const selectedBoss = DATA.bosses.find((b) => b.id === state.calcBossId) || DATA.bosses[0];
    const n = state.calcPlayers;
    const kHp = selectedBoss.tierKey === "WORLD_BOSS" ? 0.6 : selectedBoss.tierKey === "MINI_BOSS" ? 0.3 : 0.45;
    const kDmg = selectedBoss.tierKey === "MINI_BOSS" ? 0.06 : 0.08;
    const scaledHp = Math.round(selectedBoss.hp * (1 + kHp * (Math.min(n, 10) - 1)));
    const scaledDmg = (selectedBoss.dmg * (1 + kDmg * Math.min(n - 1, 6))).toFixed(1);
    const minLootDmg = Math.round(scaledHp * 0.1);

    const filtered = DATA.bosses.filter((b) => {
      if (state.bossTier !== "ALL" && b.tierKey !== state.bossTier) return false;
      if (state.bossQuery) {
        const q = state.bossQuery.toLowerCase();
        return `${b.title} ${b.mmId} ${b.tier} ${b.spawnNote} ${b.trophyName}`.toLowerCase().includes(q);
      }
      return true;
    });

    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › 20 Boss 3D</div>
      <h1>🐉 20 Boss 3D (BetterModel 3.8 + MythicMobs 5.14)</h1>
      <p style="color:var(--text-muted)">Toàn bộ 20 model <code>.bbmodel</code> đã được kiểm định 0 lỗi, tích hợp <strong>Telegraph báo chiêu</strong>, <strong>3 Phase theo % HP</strong>, <strong>BossBar</strong>, và <strong>Dynamic Scaling + Instanced Loot</strong> qua <code>TripMonogatariCore</code>. Nhấn vào từng Boss để xem chi tiết chiêu thức &amp; công thức triệu hồi!</p>

      <div class="calc-box">
        <strong style="color:var(--gold-bright)">🧮 Máy Tính Scaling Tổ Đội (Công Thức Thực Tế Từ BossScalingCalculator)</strong>
        <div class="calc-controls">
          <label>Chọn Boss:
            <select id="calcBossSelect">
              ${DATA.bosses.map((b) => `<option value="${esc(b.id)}" ${b.id === selectedBoss.id ? "selected" : ""}>#${b.index} ${esc(b.title)} (${esc(b.tierKey)})</option>`).join("")}
            </select>
          </label>
          <label>Số người chơi (N = <strong id="calcNVal" style="color:var(--accent-bright)">${n}</strong>):
            <input type="range" id="calcNSlider" min="1" max="10" value="${n}" />
          </label>
        </div>
        <div class="calc-results">
          <div class="calc-pill"><small>Máu Tối Đa Sau Scale</small><strong>${fmt(scaledHp)} HP</strong></div>
          <div class="calc-pill"><small>Sát Thương Cơ Sở</small><strong>${scaledDmg} DMG</strong></div>
          <div class="calc-pill"><small>Giáp / Kháng Đẩy Lùi</small><strong>${selectedBoss.armor} Armor · ${Math.round(selectedBoss.kbRes * 100)}% KB</strong></div>
          <div class="calc-pill"><small>Ngưỡng 10% Nhận Instanced Loot</small><strong>≥ ${fmt(minLootDmg)} DMG</strong></div>
        </div>
      </div>

      <div class="filter-bar">
        ${[
          ["ALL", "Tất cả (20)"],
          ["WORLD_BOSS", "World Boss"],
          ["DUNGEON_BOSS", "Dungeon Boss"],
          ["RAID_BOSS", "Raid Boss"],
          ["MINI_BOSS", "Mini-Boss"],
        ]
          .map(([k, lbl]) => `<button class="pill-btn ${state.bossTier === k ? "active" : ""}" data-boss-tier="${k}" type="button">${lbl}</button>`)
          .join("")}
        <input class="filter-input" id="bossFilterInput" type="search" placeholder="Lọc tên Boss, nơi xuất hiện..." value="${esc(state.bossQuery)}" />
      </div>

      <div class="card-grid">
        ${filtered
          .map(
            (b) => `
          <div class="wiki-card" data-open-boss="${esc(b.id)}">
            <div class="badge-row">
              <span class="badge ${tierBadgeClass(b.tierKey)}">${esc(b.tier)}</span>
              ${b.hasPhases ? '<span class="badge">3 Phase</span>' : ""}
              ${b.summon ? '<span class="badge ok">Triệu Hồi Altar</span>' : ""}
            </div>
            <strong class="wiki-serif" style="font-size:1.18rem;color:${esc(b.trophyColor)}">#${b.index} ${esc(b.title)}</strong>
            <div style="font-size:0.82rem;color:var(--text-muted)">
              ❤ <strong>${fmt(b.hp)}</strong> HP · ⚔ <strong>${b.dmg}</strong> DMG · 🛡 <strong>${b.armor}</strong> Giáp
            </div>
            <div style="font-size:0.8rem;color:var(--text-muted)">📍 ${esc(b.spawnNote)}</div>
            <div class="badge-row">
              ${b.eyeDrop ? `<span class="badge world">👁 ${esc(b.eyeDrop)}</span>` : ""}
              ${b.signatureWeapon ? `<span class="badge">⚔ ${esc(b.signatureWeapon)}</span>` : ""}
            </div>
          </div>`
          )
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderEyes() {
    const doneCount = state.checkedEyes.size;
    const pct = Math.min(100, Math.round((doneCount / 12) * 100));
    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › 16 Mắt Ender 3D</div>
      <h1>👁️ Hệ Thống 16 Mắt Ender 3D × Cổng Stellarity 6.0.1</h1>
      <div class="callout purple">
        <strong>Cơ chế End Remastered 1:1 × Stellarity:</strong> Mắt Ender thường đã bị khóa chế tạo &amp; bị <code>TripMonogatariCore</code> chặn lắp vào khung. Bạn chỉ cần sưu tầm &amp; chuột phải lắp <strong>bất kỳ 12 Mắt khác nhau</strong> (trong tổng 16 Mắt) vào 12 khung Stronghold để kích hoạt hoạt ảnh mở cổng 170 tick của Stellarity — <strong>đúng 12 Khối Cầu Mắt 3D bạn chọn</strong> sẽ bay xoay vĩnh viễn quanh Cổng The End!
      </div>

      <div class="calc-box">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
          <strong>📋 Checklist Cá Nhân (Nhấn vào từng Mắt để đánh dấu đã tìm thấy — tự lưu trên trình duyệt)</strong>
          <button class="pill-btn" id="resetEyesBtn" type="button">Đặt lại Checklist</button>
        </div>
        <div style="margin-top:6px;font-size:0.88rem">
          Đã thu thập: <strong style="color:var(--gold-bright)">${doneCount} / 16 Mắt</strong> —
          ${doneCount >= 12 ? '<span style="color:var(--accent-bright);font-weight:700">✦ ĐỦ 12 MẮT KHAI MỞ CỔNG THE END!</span>' : doneCount >= 6 ? '<span style="color:var(--sky)">🗺 Đã mở khóa Bản Đồ Dẫn Đường Stronghold (≥ 6 Mắt)!</span>' : `<span style="color:var(--text-muted)">Cần thêm ${12 - doneCount} Mắt nữa để mở cổng.</span>`}
        </div>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      </div>

      <div class="card-grid">
        ${DATA.eyes
          .map((e) => {
            const checked = state.checkedEyes.has(e.id);
            return `
            <div class="wiki-card ${checked ? "checked" : ""}" data-toggle-eye="${esc(e.id)}">
              <div class="card-head">
                <div class="item-slot"><img class="px-icon" src="${esc(e.icon)}" alt="${esc(e.name)}" /></div>
                <div style="flex:1">
                  <strong style="color:${esc(e.color)}">#${e.index} ${esc(e.name)}</strong>
                  <div style="font-size:0.77rem;color:var(--text-muted)">${esc(e.en)} • Tỉ lệ: ${e.chance}%</div>
                </div>
                <span class="badge ${checked ? "ok" : ""}">${checked ? "✔ Đã có" : "☐ Chưa"}</span>
              </div>
              <div style="font-size:0.82rem;color:var(--text-muted)">📍 ${esc(e.hint)}</div>
            </div>`;
          })
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderWeapons() {
    const filtered = DATA.weapons.filter((w) => {
      if (state.weaponTier !== "ALL" && String(w.tier) !== state.weaponTier) return false;
      if (state.weaponQuery) {
        const q = state.weaponQuery.toLowerCase();
        return `${w.name} ${w.id} ${w.passiveName} ${w.lore} ${w.bossId || ""}`.toLowerCase().includes(q);
      }
      return true;
    });

    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › 24 Vũ Khí Boss 3D</div>
      <h1>⚔️ 24 Vũ Khí, Khiên & Đinh Ba 3D Huyền Thoại</h1>
      <div class="callout gold">
        <strong>⚒ Bàn Tế Rèn Vũ Khí Boss 3D:</strong> Ngoài tỉ lệ <strong>25% rơi trực tiếp</strong> khi hạ Boss, bạn luôn có thể cầm Vũ khí/Khiên nền (<em>Kim Cương cho Tier 1–2, Netherite cho Tier 3–5</em>) ở <strong>Tay Chính</strong> + <strong>Chiến Lợi Phẩm Boss</strong> ở <strong>Tay Phụ</strong> → gõ <code>/trigger tm_dialog</code> → chọn <strong>Bàn Tế Rèn Vũ Khí</strong>! Toàn bộ 12 nội tại chạy <strong>Zero-Tick</strong> (0 lag TPS).
      </div>

      <div class="filter-bar">
        ${[["ALL", "Tất cả (24)"], ["1", "Tier 1"], ["2", "Tier 2"], ["3", "Tier 3"], ["4", "Tier 4"], ["5", "Tier 5"]]
          .map(([k, lbl]) => `<button class="pill-btn ${state.weaponTier === k ? "active" : ""}" data-weapon-tier="${k}" type="button">${lbl}</button>`)
          .join("")}
        <input class="filter-input" id="weaponFilterInput" type="search" placeholder="Tìm tên vũ khí, nội tại..." value="${esc(state.weaponQuery)}" />
      </div>

      <div class="wiki-table-wrap">
        <table class="wiki-table">
          <thead><tr><th>Tên Vũ Khí 3D</th><th>Tier</th><th>Chỉ Số</th><th>Nội Tại Zero-Tick</th><th>Boss Nguồn</th></tr></thead>
          <tbody>
            ${filtered
              .map(
                (w) => `
              <tr style="cursor:pointer" data-open-weapon="${esc(w.id)}">
                <td><strong style="color:${esc(w.color)}">${esc(w.name)}</strong><br/><code style="font-size:0.74em">${esc(w.id)}</code></td>
                <td><span class="badge ${w.tier >= 4 ? "world" : w.tier === 3 ? "dungeon" : "mini"}">Tier ${w.tier}</span></td>
                <td>${w.dmg != null ? `⚔ <strong>${w.dmg}</strong> DMG<br/><span style="color:var(--text-muted);font-size:0.78rem">SPD ${w.spd}</span>` : w.shieldArmor ? `🛡 +${w.shieldArmor} Armor` : "🏹 Tầm xa"}</td>
                <td><strong style="color:${esc(w.passiveColor)}">${esc(w.passiveName)}</strong><br/><span style="color:var(--text-muted);font-size:0.78rem">${esc(w.passiveDesc)}</span></td>
                <td>${w.bossId ? `<code>${esc(w.bossId)}</code>` : "Kho báu / Hiếm"}</td>
              </tr>`
              )
              .join("")}
          </tbody>
        </table>
      </div>
      ${footerHtml()}`;
  }

  function renderArtifacts() {
    const slots = ["ALL", "head", "necklace", "ring", "belt", "hands", "boots"];
    const filtered = DATA.artifacts.filter((a) => state.artifactSlot === "ALL" || a.slot === state.artifactSlot);

    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › 16 Cổ Vật & Curios</div>
      <h1>💎 16 Cổ Vật, Mũ RPG 3D & Khoang Phụ Kiện (<code>/trip curios</code>)</h1>
      <div class="callout">
        <strong>Chống phá cân bằng &amp; Chống Dupe:</strong> 6 Mũ RPG 3D đội trực tiếp trên đầu; 10 Phụ kiện dùng được ở <strong>Tay Phụ</strong> hoặc cắm vào <strong>GUI 6 Ô <code>/trip curios</code></strong> (lưu SQLite bất đồng bộ). Tổng chỉ số cộng dồn từ Curios được áp trần an toàn: <code>+12 HP</code>, <code>+5 DMG</code>, <code>+8 Armor</code>, <code>+30% Speed</code>, <code>+6 Luck</code>. Nguồn rơi: <strong>100% từ Mini-Boss Mimic</strong> &amp; 18% trong rương kho báu hầm ngục!
      </div>

      <div class="filter-bar">
        ${slots.map((s) => `<button class="pill-btn ${state.artifactSlot === s ? "active" : ""}" data-art-slot="${s}" type="button">${s === "ALL" ? "Tất cả (16)" : s.toUpperCase()}</button>`).join("")}
      </div>

      <div class="card-grid">
        ${filtered
          .map(
            (a) => `
          <div class="wiki-card" style="cursor:default">
            <div class="badge-row">
              <span class="badge mini">${esc(a.slot.toUpperCase())}</span>
              ${a.is3dHat ? '<span class="badge ok">Model Mũ 3D</span>' : '<span class="badge">Curios / Offhand</span>'}
            </div>
            <strong style="color:${esc(a.color)};font-size:1.02rem">${esc(a.name)}</strong>
            <div style="font-size:0.83rem;color:var(--text-muted)">${esc(a.desc)}</div>
            <code style="align-self:flex-start;font-size:0.74rem">trip_monogatari:item/artifact/${esc(a.id)}</code>
          </div>`
          )
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderFishing() {
    const zones = [
      ["ALL", "Tất cả (16 Cá)"],
      ["freshwater", "Sông / Rừng"],
      ["jungle", "Rừng Rậm / Đầm Lầy"],
      ["ocean", "Đại Dương"],
      ["nether_lava", "🔥 Dung Nham Nether"],
    ];
    const filtered = DATA.fish.filter((f) => state.fishZone === "ALL" || f.zone === state.fishZone);

    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › Ẩm Thực (SOL) & Câu Cá</div>
      <h1>🎣 Ẩm Thực Đa Dạng (SOL: Carrot) & Câu Cá 3 Chiều</h1>
      <div class="callout">
        <strong>Tách Sạch 3 Chiều Không Gian (0 xung đột):</strong>
        <ul style="margin:6px 0 0 18px;padding:0">
          <li><strong>Overworld:</strong> <code>Crop &amp; Kettle v1.4</code> (200+ món bếp) + <strong>10 loài cá <code>Aquaculture 2</code></strong> theo Biome (0 đè bảng loot vanilla).</li>
          <li><strong>The Nether:</strong> <strong>6 loài Cá Dung Nham (<code>Nether Depths</code>)</strong> — chế tạo <code>Cần Câu Dung Nham</code> và thả phao thẳng xuống hồ Lava Nether!</li>
          <li><strong>The End:</strong> Nhường <strong>100% nguyên bản cho <code>Stellarity 6.0.1</code> Void Fishing</strong> (12 loài cá Hư Vô).</li>
        </ul>
      </div>

      <h2>❤️ Hệ Thống Ăn Đa Dạng — SOL: Carrot (Zero-Tick)</h2>
      <p style="color:var(--text-muted)">Hệ thống theo dõi <strong>${DATA.meta.counts.solFoods} món ăn khác nhau</strong> (24 món Vanilla + 16 loài Cá đặc sản). Cứ mỗi <strong>4 món ăn mới</strong> chưa từng ăn sẽ tự động cộng <strong>+1 Tim (+2 HP)</strong> qua <code>attribute modifier</code> — tối đa <strong>+10 Tim (+20 HP)</strong> ở mốc 40 món!</p>

      <h2>🎣 4 Cần Câu Nâng Cấp & Công Thức Chế Tạo</h2>
      <div class="card-grid">
        ${DATA.rods
          .map(
            (r) => `
          <div class="wiki-card" style="cursor:default">
            <div class="card-head">
              <div class="item-slot"><img class="px-icon" src="${esc(r.icon)}" alt="${esc(r.name)}" /></div>
              <div>
                <strong style="color:${esc(r.color)}">${esc(r.name)}</strong>
                <div style="font-size:0.78rem;color:var(--text-muted)">+${r.luck} Luck · Độ bền ${r.durability}</div>
              </div>
            </div>
            <div style="font-size:0.82rem;color:var(--text-muted)">${esc(r.lore)}</div>
            ${renderCraftingGrid(r.pattern, r.key, r.name, r.icon)}
          </div>`
          )
          .join("")}
      </div>

      <h2>🐟 Danh Mục 16 Loài Cá Đặc Sản (Art Gốc)</h2>
      <div class="filter-bar">
        ${zones.map(([k, lbl]) => `<button class="pill-btn ${state.fishZone === k ? "active" : ""}" data-fish-zone="${k}" type="button">${lbl}</button>`).join("")}
      </div>
      <div class="card-grid">
        ${filtered
          .map(
            (f) => `
          <div class="wiki-card" style="cursor:default">
            <div class="card-head">
              <div class="item-slot"><img class="px-icon" src="${esc(f.icon)}" alt="${esc(f.name)}" /></div>
              <div>
                <strong style="color:${esc(f.color)}">${esc(f.name)}</strong>
                <div style="font-size:0.77rem;color:var(--text-muted)">${esc(f.en)} • <code>${esc(f.zone)}</code></div>
              </div>
            </div>
            <div style="font-size:0.82rem;color:var(--text-muted)">🍖 Hồi đói: <strong>${f.nutrition}</strong> · Bão hòa: <strong>${f.saturation}</strong> · ✨ Hiệu ứng: <strong>${esc(f.effect)}</strong></div>
          </div>`
          )
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderQuests() {
    const chNames = {
      1: "Chương I — Khởi Đầu & Sinh Tồn",
      2: "Chương II — Nông Nghiệp, Ẩm Thực & Câu Cá",
      3: "Chương III — Trang Bị 3D & Cổ Vật",
      4: "Chương IV — 16 Mắt Ender 3D & Săn Boss",
      5: "Chương V — Chinh Phục The End (Stellarity × Nullscape)",
    };
    const filtered = DATA.quests.filter((q) => state.questChapter === "ALL" || String(q.chapter) === state.questChapter);
    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › 5 Chương Nhiệm Vụ</div>
      <h1>📖 Hệ Thống 5 Chương Nhiệm Vụ (20 Mốc Tiến Trình)</h1>
      <p style="color:var(--text-muted)">Gom gọn từ 32 chương FTB Quests gốc thành 1 cây Advancement chuẩn 26.3 duy nhất (nhấn phím <kbd>L</kbd> → tab <strong>Trip Monogatari</strong> hoặc mở <code>/trigger tm_dialog</code>).</p>

      <div class="filter-bar">
        <button class="pill-btn ${state.questChapter === "ALL" ? "active" : ""}" data-q-ch="ALL" type="button">Tất cả (20)</button>
        ${[1, 2, 3, 4, 5].map((n) => `<button class="pill-btn ${state.questChapter === String(n) ? "active" : ""}" data-q-ch="${n}" type="button">Chương ${n}</button>`).join("")}
      </div>

      <div class="card-grid">
        ${filtered
          .map(
            (q) => `
          <div class="wiki-card" style="cursor:default">
            <div class="badge-row">
              <span class="badge ${q.frame === "challenge" ? "world" : q.frame === "goal" ? "dungeon" : "mini"}">${esc(chNames[q.chapter])}</span>
              <span class="badge ok">+${q.xp} EXP</span>
            </div>
            <strong style="color:${esc(q.color)};font-size:1.02rem">${esc(q.title)}</strong>
            <div style="font-size:0.84rem;color:var(--text-muted)">${esc(q.desc)}</div>
          </div>`
          )
          .join("")}
      </div>
      ${footerHtml()}`;
  }

  function renderWorldgen() {
    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › Thế Giới & 25 Datapack</div>
      <h1>🌍 Thế Giới & 25 Bộ Datapack 26.3 Đã Kiểm Định Xung Đột</h1>
      <div class="callout purple">
        <strong>Bản Vá Cầu Nối Độc Quyền <code>zzz_trip_stellarity_nullscape_compat_26_3.zip</code>:</strong> Gộp sạch <strong>20 biome Stellarity + 4 biome Nullscape</strong> (<code>crystal_peaks</code>, <code>infestation</code>, <code>shadowlands</code>, <code>void_barrens</code>) + 4 biome Vanilla thành <strong>28 biome The End</strong>, hợp nhất <code>material_rule/end.json</code>, giữ nguyên đảo Rồng Ender chiều cao 384 &amp; làng <code>stellarity:village</code>!
      </div>

      <div class="wiki-table-wrap">
        <table class="wiki-table">
          <thead><tr><th>Datapack (Modrinth 26.3)</th><th>Nhóm</th><th>Phiên bản</th><th>Thay thế cho Mod gốc</th></tr></thead>
          <tbody>
            ${DATA.datapacks
              .map(
                (d) => `
              <tr>
                <td><a href="${esc(d.source)}" target="_blank" rel="noopener"><strong>${esc(d.slug)}</strong> ↗</a></td>
                <td><span class="badge">${esc(d.category)}</span></td>
                <td><code>${esc(d.version)}</code></td>
                <td style="color:var(--text-muted)">${esc(d.replaces)}</td>
              </tr>`
              )
              .join("")}
            <tr>
              <td><strong>zzz_trip_stellarity_nullscape_compat_26_3</strong></td>
              <td><span class="badge world">compat_bridge</span></td>
              <td><code>26.3</code></td>
              <td style="color:var(--text-muted)">Cầu nối 28 biome The End (Stellarity × Nullscape) + 5 công thức Incendium</td>
            </tr>
            <tr>
              <td><strong>zzzz_trip_monogatari_26_3</strong></td>
              <td><span class="badge ok">core_rpg</span></td>
              <td><code>1.0.0</code></td>
              <td style="color:var(--text-muted)">16 Mắt Ender 3D, 24 Vũ Khí Boss, 16 Cổ Vật, 40 món SOL, 16 Cá &amp; Lava Fishing, 5 Chương Nhiệm Vụ</td>
            </tr>
          </tbody>
        </table>
      </div>
      ${footerHtml()}`;
  }

  function renderInstall() {
    return `
      <div class="wiki-breadcrumbs"><a href="#portal" data-nav="portal">Trang Chính</a> › Cài Đặt Server & Credits</div>
      <h1>🚀 Hướng Dẫn Cài Đặt Paper 26.3 (4 Bước) & Credits</h1>
      <div class="callout gold">
        <strong>Yêu cầu:</strong> <strong>PaperMC 26.3</strong> chạy trên <strong>Java 25 LTS</strong>. Người chơi vào bằng <strong>Minecraft Vanilla 26.3 sạch</strong> (tự động tải Unified Resource Pack <code>19.25 MB</code>).
      </div>
      <ol style="line-height:1.9">
        <li><strong>Tải &amp; Đóng gói <code>dist/</code>:</strong> Chạy <code>python tools/download_modrinth_26_3.py</code>, <code>python tools/download_blades_of_majestica.py</code>, <code>python tools/build_step1_compat.py</code>, và <code>python tools/build_step8_quests_and_release.py</code>.</li>
        <li><strong>Cài Plugins:</strong> Chép <code>MythicMobs 5.14</code>, <code>BetterModel 3.8</code>, <code>Oraxen</code>, <code>EssentialsX</code>, <code>PlaceholderAPI</code>, <code>VaultUnlocked</code>, <code>Multiverse-Core</code>, <code>Chunky</code>, <code>SkinsRestorer</code> và build <code>TripMonogatariCore</code> (JDK 25 <code>gradle build</code>) vào <code>plugins/</code>. Chép <code>dist/plugin-config/BetterModel</code> &amp; <code>MythicMobs</code> vào <code>plugins/</code>.</li>
        <li><strong>Cài 26 Datapacks:</strong> Chép toàn bộ <code>dist/datapacks/*.zip</code> vào <code>&lt;world&gt;/datapacks/</code> trên world mới.</li>
        <li><strong>Gắn Unified Resource Pack:</strong> Chọn <code>trip_monogatari_unified_rp_26_3.zip</code> hoặc bản <code>_noshaders.zip</code> (an toàn tuyệt đối cho Vulkan/Oraxen), sau đó khởi động server &amp; chạy <code>/bm reload</code> → <code>/mm reload</code>.</li>
      </ol>

      <h2>🙏 Nguồn Cộng Đồng & Credits</h2>
      <ul style="color:var(--text-muted)">
        <li><strong>Worldgen &amp; Structures (Modrinth 26.3):</strong> Stardust Labs (<code>Terralith</code>, <code>Incendium</code>, <code>Nullscape</code>), Kohara (<code>Stellarity 6.0.1</code>), NovaWostra (<code>Dungeons &amp; Taverns</code> + Overhauls), Biban_Auriu (<code>Towns &amp; Towers</code>), Hoponopono (<code>Hopo</code>), <code>Structory</code>, <code>Explorify</code>, <code>Katter's Structures</code>, <code>Tidal Towns</code>.</li>
        <li><strong>Farming, 3D Weapons &amp; Model Engine:</strong> Creature Comforts (<code>Crop &amp; Kettle</code>), Eftann (<code>Blades of Majestica</code>), toxicity188 (<code>BetterModel 3.8</code> MIT), <code>Timber Datapack</code>.</li>
        <li><strong>Cảm hứng &amp; Tài nguyên Modpack gốc (server cá nhân phi thương mại):</strong> Trip Monogatari Modpack (<code>End Remastered</code>, <code>Aquaculture 2</code>, <code>Nether Depths Upgrade</code>, <code>Alex's Mobs/Caves</code>, <code>Gravestone Dungeons</code>, <code>Illager Additions</code>, <code>The Undead Revamped</code>, <code>Artifacts</code>).</li>
      </ul>
      ${footerHtml()}`;
  }

  // ==================== MODALS & LIGHTBOX ====================
  const detailModal = document.getElementById("detailModal");
  const detailTitle = document.getElementById("detailTitle");
  const detailBody = document.getElementById("detailBody");
  const lightboxModal = document.getElementById("lightboxModal");
  const lightboxImg = document.getElementById("lightboxImg");
  const lightboxCaption = document.getElementById("lightboxCaption");

  function openBossModal(bossId) {
    const b = DATA.bosses.find((x) => x.id === bossId);
    if (!b) return;
    detailTitle.textContent = `#${b.index} ${b.title} — ${b.tier}`;
    detailBody.innerHTML = `
      <div class="badge-row" style="margin-bottom:10px">
        <span class="badge ${tierBadgeClass(b.tierKey)}">${esc(b.tier)}</span>
        <span class="badge">MythicMobs: <code>${esc(b.mmId)}</code></span>
        <span class="badge">BetterModel: <code>${esc(b.modelId)}</code></span>
        ${b.fireImmune ? '<span class="badge raid">🔥 Miễn Nhiễm Lửa/Lava</span>' : ""}
      </div>
      <img src="${esc(b.preview)}" alt="${esc(b.title)}" style="width:100%;max-height:260px;object-fit:contain;background:#0d1117;border-radius:6px;margin-bottom:12px;cursor:zoom-in" data-lightbox-src="${esc(b.preview)}" data-lightbox-caption="${esc(b.title)}" />
      <div class="calc-results" style="margin-bottom:14px">
        <div class="calc-pill"><small>HP Cơ Sở (Solo)</small><strong>${fmt(b.hp)} HP</strong></div>
        <div class="calc-pill"><small>Sát Thương</small><strong>${b.dmg} DMG</strong></div>
        <div class="calc-pill"><small>Giáp / Tốc Độ</small><strong>${b.armor} Armor · ${b.speed}</strong></div>
        <div class="calc-pill"><small>Kháng Đẩy Lùi</small><strong>${Math.round(b.kbRes * 100)}%</strong></div>
      </div>
      <h3>⚡ Bộ Kỹ Năng (Có Telegraph Cảnh Báo)</h3>
      <div class="wiki-table-wrap">
        <table class="wiki-table">
          <thead><tr><th>Kỹ năng</th><th>Loại</th><th>Sát thương</th><th>Bán kính</th><th>Hồi chiêu</th></tr></thead>
          <tbody>
            ${b.skills.map((s) => `<tr><td><code>${esc(s.name)}</code></td><td>${esc(s.type)}</td><td><strong>${s.damage}</strong></td><td>${s.radius} block</td><td>${s.cooldown}s</td></tr>`).join("")}
          </tbody>
        </table>
      </div>
      <h3>🎁 Chiến Lợi Phẩm &amp; Drop</h3>
      <ul style="color:var(--text-muted);margin:6px 0 12px 18px">
        <li><strong>100% Rơi Chiến Lợi Phẩm:</strong> <span style="color:${esc(b.trophyColor)};font-weight:600">${esc(b.trophyName)}</span></li>
        ${b.eyeDrop ? `<li><strong>100% Rơi Mắt Ender 3D:</strong> <strong>${esc(b.eyeDrop)}</strong></li>` : ""}
        ${b.signatureWeapon ? `<li><strong>25% Rơi Trực Tiếp (hoặc Rèn Bàn Tế):</strong> <strong>${esc(b.signatureWeapon)}</strong></li>` : ""}
      </ul>
      ${
        b.summon
          ? `<h3>🕯️ Công Thức Vật Phẩm Triệu Hồi (${esc(b.summon.name)})</h3>
             <p style="font-size:0.84rem;color:var(--text-muted);margin:4px 0 8px">Khu vực khuyến nghị: <strong>${esc(b.summon.biome_note)}</strong> • Cầm trên tay chính &amp; mở <code>/trigger tm_dialog</code> → <strong>Triệu Hồi ${esc(b.title)}</strong>.</p>
             ${renderCraftingGrid(b.summon.recipe.pattern, b.summon.recipe.key, b.summon.name, null)}`
          : `<div class="callout">📍 <strong>Nơi xuất hiện:</strong> ${esc(b.spawnNote)}</div>`
      }`;
    detailModal.classList.add("open");
  }

  function openWeaponModal(weaponId) {
    const w = DATA.weapons.find((x) => x.id === weaponId);
    if (!w) return;
    detailTitle.textContent = w.name;
    detailBody.innerHTML = `
      <div class="badge-row" style="margin-bottom:12px">
        <span class="badge ${w.tier >= 4 ? "world" : "dungeon"}">Tier ${w.tier}</span>
        <span class="badge">Nền: <code>${esc(w.base)}</code></span>
        <span class="badge">Model 3D: <code>${esc(w.model)}</code></span>
      </div>
      <p style="color:var(--text-muted)">${esc(w.lore)}</p>
      <div class="callout gold">
        <strong style="color:${esc(w.passiveColor)}">✦ Nội tại Zero-Tick — ${esc(w.passiveName)}:</strong><br/>${esc(w.passiveDesc)}
      </div>
      <div style="font-size:0.86rem;color:var(--text-muted);margin-top:10px">
        ${w.bossId ? `<div>🔨 <strong>Cách rèn đảm bảo:</strong> Cầm <code>${esc(w.base)}</code> ở Tay Chính + Chiến Lợi Phẩm của <code>${esc(w.bossId)}</code> ở Tay Phụ → <code>/trigger tm_dialog</code> → <strong>Bàn Tế Rèn Vũ Khí</strong>.</div>` : ""}
        <div style="margin-top:6px">🧪 <strong>Lệnh test Admin:</strong> <code>/loot give @s loot trip_monogatari:item/weapon/${esc(w.id)}</code></div>
      </div>`;
    detailModal.classList.add("open");
  }

  function openLightbox(src, caption) {
    lightboxImg.src = src;
    lightboxCaption.textContent = caption || "";
    lightboxModal.classList.add("open");
  }

  // ==================== LIVE SEARCH (Ctrl+K) ====================
  const searchIndex = [
    ...DATA.bosses.map((b) => ({ type: "Boss 3D", title: b.title, sub: `${b.tier} • ${b.hp} HP`, action: () => { navigate("bosses"); openBossModal(b.id); }, text: `${b.title} ${b.mmId} ${b.trophyName} ${b.spawnNote}` })),
    ...DATA.weapons.map((w) => ({ type: "Vũ Khí 3D", title: w.name, sub: `Tier ${w.tier} • ${w.passiveName}`, action: () => { navigate("weapons"); openWeaponModal(w.id); }, text: `${w.name} ${w.id} ${w.passiveName} ${w.lore}` })),
    ...DATA.eyes.map((e) => ({ type: "Mắt Ender 3D", title: `${e.name} (${e.en})`, sub: e.hint, action: () => navigate("eyes"), text: `${e.name} ${e.en} ${e.id} ${e.hint}` })),
    ...DATA.artifacts.map((a) => ({ type: "Cổ Vật", title: a.name, sub: `${a.slot.toUpperCase()} • ${a.desc}`, action: () => navigate("artifacts"), text: `${a.name} ${a.id} ${a.slot} ${a.desc}` })),
    ...DATA.fish.map((f) => ({ type: "Cá Đặc Sản", title: `${f.name} (${f.en})`, sub: `${f.zone} • ${f.effect}`, action: () => navigate("fishing"), text: `${f.name} ${f.en} ${f.zone} ${f.effect}` })),
    ...DATA.rods.map((r) => ({ type: "Cần Câu", title: r.name, sub: r.lore, action: () => navigate("fishing"), text: `${r.name} ${r.id} ${r.lore}` })),
    ...DATA.quests.map((q) => ({ type: "Nhiệm Vụ", title: q.title, sub: q.desc, action: () => navigate("quests"), text: `${q.title} ${q.desc}` })),
    ...DATA.commands.map((c) => ({ type: "Lệnh", title: c.cmd, sub: c.desc, action: () => navigate("guide"), text: `${c.cmd} ${c.desc}` })),
  ];

  const searchInput = document.getElementById("liveSearchInput");
  const searchClear = document.getElementById("liveSearchClear");
  const searchDrop = document.getElementById("liveSearchDropdown");

  function updateSearchDropdown() {
    const q = searchInput.value.trim().toLowerCase();
    searchClear.hidden = !q;
    if (!q) {
      searchDrop.hidden = true;
      return;
    }
    const hits = searchIndex.filter((x) => x.text.toLowerCase().includes(q)).slice(0, 12);
    if (!hits.length) {
      searchDrop.innerHTML = `<div class="search-hit"><span class="search-hit-sub">Không tìm thấy kết quả cho "${esc(q)}"</span></div>`;
    } else {
      searchDrop.innerHTML = hits
        .map(
          (h, idx) => `
        <div class="search-hit" data-hit-idx="${idx}">
          <div>
            <div class="search-hit-title">${esc(h.title)}</div>
            <div class="search-hit-sub">${esc(h.sub.slice(0, 72))}</div>
          </div>
          <span class="badge">${esc(h.type)}</span>
        </div>`
        )
        .join("");
      searchDrop.querySelectorAll(".search-hit").forEach((el) => {
        el.addEventListener("click", () => {
          const hit = hits[Number(el.dataset.hitIdx)];
          if (hit) hit.action();
          searchDrop.hidden = true;
        });
      });
    }
    searchDrop.hidden = false;
  }

  searchInput.addEventListener("input", updateSearchDropdown);
  searchClear.addEventListener("click", () => {
    searchInput.value = "";
    updateSearchDropdown();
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
  });

  // ==================== ROUTING & EVENTS ====================
  function render() {
    renderNav();
    const views = {
      portal: renderPortal,
      guide: renderGuide,
      bosses: renderBosses,
      eyes: renderEyes,
      weapons: renderWeapons,
      artifacts: renderArtifacts,
      fishing: renderFishing,
      quests: renderQuests,
      worldgen: renderWorldgen,
      install: renderInstall,
    };
    appEl.innerHTML = (views[state.section] || renderPortal)();
    bindDynamicControls();
  }

  function bindDynamicControls() {
    const bossSel = document.getElementById("calcBossSelect");
    if (bossSel) {
      bossSel.addEventListener("change", () => {
        state.calcBossId = bossSel.value;
        render();
      });
    }
    const nSlider = document.getElementById("calcNSlider");
    if (nSlider) {
      nSlider.addEventListener("input", () => {
        state.calcPlayers = Number(nSlider.value);
        render();
      });
    }
    const bf = document.getElementById("bossFilterInput");
    if (bf) {
      bf.addEventListener("input", () => {
        state.bossQuery = bf.value;
        render();
        const el = document.getElementById("bossFilterInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }
    const wf = document.getElementById("weaponFilterInput");
    if (wf) {
      wf.addEventListener("input", () => {
        state.weaponQuery = wf.value;
        render();
        const el = document.getElementById("weaponFilterInput");
        if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
      });
    }
    const resetEyes = document.getElementById("resetEyesBtn");
    if (resetEyes) {
      resetEyes.addEventListener("click", () => {
        state.checkedEyes.clear();
        saveCheckedEyes();
        render();
      });
    }
  }

  function navigate(sectionId) {
    state.section = sectionId;
    window.location.hash = sectionId;
    document.getElementById("sidebar").classList.remove("open");
    document.getElementById("sidebarScrim").classList.remove("open");
    render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  document.addEventListener("click", (e) => {
    const navBtn = e.target.closest("[data-nav]");
    if (navBtn) {
      e.preventDefault();
      navigate(navBtn.dataset.nav);
      return;
    }
    const lb = e.target.closest("[data-lightbox-src]");
    if (lb) {
      openLightbox(lb.dataset.lightboxSrc, lb.dataset.lightboxCaption);
      return;
    }
    const openBoss = e.target.closest("[data-open-boss]");
    if (openBoss) {
      openBossModal(openBoss.dataset.openBoss);
      return;
    }
    const openWeapon = e.target.closest("[data-open-weapon]");
    if (openWeapon) {
      openWeaponModal(openWeapon.dataset.openWeapon);
      return;
    }
    const toggleEye = e.target.closest("[data-toggle-eye]");
    if (toggleEye) {
      const id = toggleEye.dataset.toggleEye;
      if (state.checkedEyes.has(id)) state.checkedEyes.delete(id);
      else state.checkedEyes.add(id);
      saveCheckedEyes();
      render();
      return;
    }
    const bTier = e.target.closest("[data-boss-tier]");
    if (bTier) { state.bossTier = bTier.dataset.bossTier; render(); return; }
    const wTier = e.target.closest("[data-weapon-tier]");
    if (wTier) { state.weaponTier = wTier.dataset.weaponTier; render(); return; }
    const aSlot = e.target.closest("[data-art-slot]");
    if (aSlot) { state.artifactSlot = aSlot.dataset.artSlot; render(); return; }
    const fZone = e.target.closest("[data-fish-zone]");
    if (fZone) { state.fishZone = fZone.dataset.fishZone; render(); return; }
    const qCh = e.target.closest("[data-q-ch]");
    if (qCh) { state.questChapter = qCh.dataset.qCh; render(); return; }
  });

  document.getElementById("closeDetailBtn").addEventListener("click", () => detailModal.classList.remove("open"));
  detailModal.addEventListener("click", (e) => { if (e.target === detailModal) detailModal.classList.remove("open"); });
  document.getElementById("closeLightboxBtn").addEventListener("click", () => lightboxModal.classList.remove("open"));
  lightboxModal.addEventListener("click", (e) => { if (e.target === lightboxModal) lightboxModal.classList.remove("open"); });

  document.getElementById("themeToggle").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", cur);
    try { localStorage.setItem("tm_wiki_theme", cur); } catch (_) {}
  });

  const sidebar = document.getElementById("sidebar");
  const scrim = document.getElementById("sidebarScrim");
  document.getElementById("menuToggle").addEventListener("click", () => {
    sidebar.classList.toggle("open");
    scrim.classList.toggle("open");
  });
  scrim.addEventListener("click", () => {
    sidebar.classList.remove("open");
    scrim.classList.remove("open");
  });

  const initialHash = (window.location.hash || "#portal").slice(1);
  if (NAV_GROUPS.some((g) => g.items.some((i) => i.id === initialHash))) {
    state.section = initialHash;
  }
  render();
})();
