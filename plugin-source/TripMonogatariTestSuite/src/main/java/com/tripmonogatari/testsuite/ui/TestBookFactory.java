package com.tripmonogatari.testsuite.ui;

import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner.RegistrySnapshot;
import com.tripmonogatari.testsuite.session.TestSession;
import net.kyori.adventure.inventory.Book;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.event.ClickEvent;
import net.kyori.adventure.text.event.HoverEvent;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;

import java.util.Collection;
import java.util.List;
import java.util.Optional;

/**
 * Interactive Written Book Home & Quick Navigation (Guide V1 §2.2).
 * Opened directly via player.openBook(...) so it never pollutes player inventory.
 */
public final class TestBookFactory {

    private TestBookFactory() {}

    public static Book buildGuideBook(
        Optional<TestSession> activeSession,
        RegistrySnapshot snapshot,
        Collection<ScenarioDefinition> scenarios
    ) {
        Component page1 = buildDashboardPage(activeSession, snapshot);
        Component page2 = buildModulesPage(snapshot);
        Component page3 = buildScenariosPage(scenarios);
        Component page4 = buildReportsPage(activeSession);

        return Book.book(
            Component.text("TripMonogatari TestSuite", NamedTextColor.GOLD, TextDecoration.BOLD),
            Component.text("TripMonogatari QA"),
            List.of(page1, page2, page3, page4)
        );
    }

    private static Component buildDashboardPage(Optional<TestSession> activeSession, RegistrySnapshot snap) {
        var b = Component.text()
            .append(Component.text("✦ TRIP TEST SUITE\n", NamedTextColor.DARK_PURPLE, TextDecoration.BOLD))
            .append(Component.text("Paper 26.3 • QA Console\n\n", NamedTextColor.DARK_GRAY));

        if (activeSession.isPresent()) {
            TestSession s = activeSession.get();
            b.append(Component.text("Session: ", NamedTextColor.BLACK))
                .append(Component.text(s.getSessionId() + "\n", NamedTextColor.DARK_GREEN, TextDecoration.BOLD))
                .append(Component.text("Mode: ", NamedTextColor.BLACK))
                .append(Component.text(s.getSafetyMode().name() + "\n\n", NamedTextColor.DARK_BLUE, TextDecoration.BOLD));
        } else {
            b.append(Component.text("Session: ", NamedTextColor.BLACK))
                .append(Component.text("NONE\n\n", NamedTextColor.DARK_RED, TextDecoration.BOLD));
        }

        b.append(btn("[Mở Inventory GUI]", "/tmtest gui", "Mở Dashboard GUI tương tác", NamedTextColor.DARK_AQUA)).append(Component.newline())
            .append(btn("[+ Session SAFE]", "/tmtest session create SAFE", "Chỉ quan sát, không tạo entity", NamedTextColor.DARK_GREEN)).append(Component.newline())
            .append(btn("[+ Session CONTROLLED]", "/tmtest session create CONTROLLED", "Tạo entity tạm có ownership", NamedTextColor.GOLD)).append(Component.newline())
            .append(btn("[Cleanup Session]", "/tmtest cleanup", "Chỉ dọn tài nguyên của session", NamedTextColor.DARK_RED)).append(Component.newline())
            .append(btn("[Đóng & Xuất Report]", "/tmtest session close", "Cleanup + đóng + xuất bundle AI", NamedTextColor.DARK_PURPLE)).append(Component.newline())
            .append(Component.text("\nRegistry: " + snap.bossIds().size() + " Boss | " + snap.skillIds().size() + " Skill | " + snap.modelIds().size() + " Model", NamedTextColor.DARK_GRAY));
        return b.build();
    }

    private static Component buildModulesPage(RegistrySnapshot snap) {
        return Component.text()
            .append(Component.text("✦ MODULE NAVIGATION\n\n", NamedTextColor.DARK_BLUE, TextDecoration.BOLD))
            .append(btn("[Boss Testing (" + snap.bossIds().size() + ")]", "/tmtest boss list", "Danh sách Boss động", NamedTextColor.DARK_RED)).append(Component.newline())
            .append(btn("[Inspect Active Boss]", "/tmtest boss inspect", "Đọc HP, tag & phase Boss", NamedTextColor.RED)).append(Component.newline())
            .append(btn("[Mob & Dummy (" + snap.mobIds().size() + ")]", "/tmtest mob list", "Danh sách MythicMobs & Dummy", NamedTextColor.DARK_GREEN)).append(Component.newline())
            .append(btn("[Skill Lab (" + snap.skillIds().size() + ")]", "/tmtest skill list", "Tra cứu MythicMobs Skills", NamedTextColor.DARK_PURPLE)).append(Component.newline())
            .append(btn("[Item & Equipment]", "/tmtest item inspect", "Kiểm tra vật phẩm đang cầm", NamedTextColor.GOLD)).append(Component.newline())
            .append(btn("[Player & Race/Elem]", "/tmtest player inspect", "Đọc scoreboard RPG người chơi", NamedTextColor.DARK_AQUA)).append(Component.newline())
            .append(btn("[Locations / Arenas]", "/tmtest location list", "Điểm dịch chuyển test", NamedTextColor.BLUE)).append(Component.newline())
            .append(btn("[Diagnostics TPS/RAM]", "/tmtest diagnostics", "Đọc TPS/MSPT/RAM/Entities", NamedTextColor.BLACK))
            .build();
    }

    private static Component buildScenariosPage(Collection<ScenarioDefinition> scenarios) {
        var b = Component.text()
            .append(Component.text("✦ AUTOMATED SCENARIOS\n\n", NamedTextColor.DARK_GREEN, TextDecoration.BOLD));
        if (scenarios.isEmpty()) {
            b.append(Component.text("Không tìm thấy file scenarios/*.yml\n", NamedTextColor.DARK_RED));
        } else {
            int count = 0;
            for (ScenarioDefinition sc : scenarios) {
                if (count >= 7) break;
                b.append(btn("▶ " + sc.id(), "/tmtest scenario run " + sc.id(),
                    sc.name() + " (" + sc.safetyMode() + ", " + sc.steps().size() + " bước)", NamedTextColor.DARK_BLUE))
                    .append(Component.newline());
                count++;
            }
        }
        b.append(Component.newline())
            .append(btn("[Status]", "/tmtest scenario status", "Xem bước đang chạy", NamedTextColor.BLACK)).append(Component.text(" "))
            .append(btn("[Pause]", "/tmtest scenario pause", "Tạm dừng scenario", NamedTextColor.GOLD)).append(Component.text(" "))
            .append(btn("[Cancel]", "/tmtest scenario cancel", "Hủy & cleanup", NamedTextColor.DARK_RED));
        return b.build();
    }

    private static Component buildReportsPage(Optional<TestSession> activeSession) {
        var b = Component.text()
            .append(Component.text("✦ AI LOGS & REPORTS\n\n", NamedTextColor.DARK_PURPLE, TextDecoration.BOLD))
            .append(Component.text("Lưu cục bộ tại:\nplugins/TripMonogatariTestSuite/reports/\n(auto_upload = false)\n\n", NamedTextColor.DARK_GRAY))
            .append(btn("[Export Report Ngay]", "/tmtest report export", "Xuất manifest, jsonl, summary, ai-analysis-input", NamedTextColor.DARK_GREEN)).append(Component.newline())
            .append(btn("[Danh Sách Reports]", "/tmtest report list", "Xem các phiên đã xuất", NamedTextColor.DARK_BLUE)).append(Component.newline())
            .append(btn("[Xem Hướng Dẫn AI]", "/tmtest report ai-prompt", "In quy trình gửi log cho AI", NamedTextColor.DARK_PURPLE)).append(Component.newline())
            .append(btn("[Status Hệ Thống]", "/tmtest status", "Xem dependency & phiên hiện tại", NamedTextColor.BLACK));

        activeSession.ifPresent(s -> b.append(Component.text(
            "\n\nEvents: " + s.snapshotEvents().size()
                + " | Assert: " + s.snapshotAssertions().size()
                + " | Err: " + s.snapshotErrors().size(),
            NamedTextColor.DARK_GRAY
        )));
        return b.build();
    }

    private static Component btn(String label, String command, String hover, NamedTextColor color) {
        return Component.text(label, color, TextDecoration.BOLD)
            .clickEvent(ClickEvent.runCommand(command))
            .hoverEvent(HoverEvent.showText(Component.text(hover + "\n" + command, NamedTextColor.YELLOW)));
    }
}
