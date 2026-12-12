package com.tripmonogatari.core.character;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import net.kyori.adventure.title.Title;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.entity.Player;

import java.time.Duration;
import java.util.List;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Handles the Element Awakening presentation sequence (V3 3-Candidate Awakening).
 * Persists candidates & final chosen Element in SQLite BEFORE animation starts so
 * disconnecting mid-sequence never rerolls or loses the saved Element.
 */
public final class AwakeningManager {

    private final TripMonogatariPlugin plugin;
    private final ProfileStorage storage;
    private final ElementManager elements;
    private final Set<UUID> awakeningInProgress = ConcurrentHashMap.newKeySet();

    public AwakeningManager(TripMonogatariPlugin plugin, ProfileStorage storage, ElementManager elements) {
        this.plugin = plugin;
        this.storage = storage;
        this.elements = elements;
    }

    public List<ElementType> rollOrGetCandidates(Player player) {
        if (player == null) {
            return List.of();
        }
        PlayerProfile profile = storage.getOrCreateCached(player.getUniqueId());
        return elements.rollOrGetThreeCandidates(profile);
    }

    public boolean confirmElementChoice(Player player, ElementType chosen) {
        if (player == null || !player.isOnline() || chosen == null) {
            return false;
        }
        UUID uuid = player.getUniqueId();
        PlayerProfile profile = storage.getOrCreateCached(uuid);
        if (profile.hasElement()) {
            ElementType existing = profile.getElement();
            player.sendMessage(
                Component.text("✦ Bạn đã thức tỉnh Nguyên Tố ", NamedTextColor.GRAY)
                    .append(Component.text(existing.displayName, existing.color, TextDecoration.BOLD))
                    .append(Component.text(" (" + existing.skillName + ").", NamedTextColor.GRAY))
            );
            return false;
        }
        if (!awakeningInProgress.add(uuid)) {
            return false;
        }
        if (!elements.confirmCandidate(profile, chosen)) {
            awakeningInProgress.remove(uuid);
            return false;
        }

        playRevealCeremony(player, uuid, chosen);
        return true;
    }

    public boolean triggerAwakening(Player player) {
        if (player == null || !player.isOnline()) {
            return false;
        }
        UUID uuid = player.getUniqueId();
        PlayerProfile profile = storage.getOrCreateCached(uuid);
        if (profile.hasElement()) {
            ElementType existing = profile.getElement();
            player.sendMessage(
                Component.text("✦ Bạn đã thức tỉnh Nguyên Tố ", NamedTextColor.GRAY)
                    .append(Component.text(existing.displayName, existing.color, TextDecoration.BOLD))
                    .append(Component.text(" (" + existing.skillName + ").", NamedTextColor.GRAY))
            );
            return false;
        }
        if (!awakeningInProgress.add(uuid)) {
            return false;
        }

        ElementType awakened = elements.awakenIfUnset(profile);
        storage.saveSync(profile);
        playRevealCeremony(player, uuid, awakened);
        return true;
    }

    private void playRevealCeremony(Player player, UUID uuid, ElementType awakened) {
        Location startLoc = player.getLocation().add(0, 1.0, 0);
        player.getWorld().playSound(startLoc, Sound.BLOCK_BEACON_ACTIVATE, 0.9f, 1.25f);
        player.getWorld().spawnParticle(Particle.END_ROD, startLoc, 30, 0.8, 1.0, 0.8, 0.06);

        player.showTitle(Title.title(
            Component.text("✦ ĐANG THỨC TỈNH NGUYÊN TỐ...", NamedTextColor.GOLD, TextDecoration.BOLD),
            Component.text("Đang cộng hưởng khí chất từ thế giới Trip Monogatari", NamedTextColor.GRAY),
            Title.Times.times(Duration.ofMillis(200), Duration.ofMillis(1600), Duration.ofMillis(300))
        ));

        Bukkit.getScheduler().runTaskLater(plugin, () -> {
            try {
                if (!player.isOnline()) {
                    return;
                }
                Location revealLoc = player.getLocation().add(0, 1.1, 0);
                player.getWorld().spawnParticle(Particle.TOTEM_OF_UNDYING, revealLoc, 45, 0.9, 1.0, 0.9, 0.25);
                player.getWorld().playSound(revealLoc, Sound.UI_TOAST_CHALLENGE_COMPLETE, 0.85f, 1.1f);

                player.showTitle(Title.title(
                    Component.text("NGUYÊN TỐ: " + awakened.displayName.toUpperCase(), awakened.color, TextDecoration.BOLD),
                    Component.text("Kỹ năng: " + awakened.skillName + " • Nhấn Shift+F hoặc /trip skill", NamedTextColor.WHITE),
                    Title.Times.times(Duration.ofMillis(250), Duration.ofMillis(2600), Duration.ofMillis(500))
                ));

                player.sendMessage(
                    Component.text("✦ [THỨC TỈNH THÀNH CÔNG] ", NamedTextColor.GOLD, TextDecoration.BOLD)
                        .append(Component.text("Nguyên Tố: " + awakened.displayName + " ", awakened.color, TextDecoration.BOLD))
                        .append(Component.text("| Kỹ năng duy nhất: " + awakened.skillName, NamedTextColor.WHITE))
                );
                player.sendMessage(
                    Component.text("  » " + awakened.skillDescription, NamedTextColor.GRAY)
                );
                player.sendMessage(
                    Component.text("  » Kích hoạt: gõ ", NamedTextColor.DARK_GRAY)
                        .append(Component.text("/trip skill", NamedTextColor.AQUA))
                        .append(Component.text(" hoặc nhấn ", NamedTextColor.DARK_GRAY))
                        .append(Component.text("Shift + F", NamedTextColor.AQUA))
                );
            } finally {
                awakeningInProgress.remove(uuid);
            }
        }, 40L);
    }
}
