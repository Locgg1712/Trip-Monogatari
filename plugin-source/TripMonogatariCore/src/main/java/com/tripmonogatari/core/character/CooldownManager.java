package com.tripmonogatari.core.character;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;

import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Timestamp-based persistent cooldown & rate-limit manager for Element active skills.
 * Cooldowns are stored as epoch timestamps in SQLite so logout/restart never resets them.
 */
public final class CooldownManager {

    private final TripMonogatariPlugin plugin;
    private final ProfileStorage storage;
    private final Map<UUID, Long> lastAttemptMs = new ConcurrentHashMap<>();

    public CooldownManager(TripMonogatariPlugin plugin, ProfileStorage storage) {
        this.plugin = plugin;
        this.storage = storage;
    }

    /**
     * Blocks rapid packet/command spam before attempting skill validation.
     */
    public boolean allowActivationAttempt(UUID uuid, long nowMs) {
        long minInterval = plugin.getConfig().getLong("race-element.activation-rate-limit-ms", 300L);
        Long prev = lastAttemptMs.get(uuid);
        if (prev != null && (nowMs - prev) < minInterval) {
            return false;
        }
        lastAttemptMs.put(uuid, nowMs);
        return true;
    }

    public void clearRateLimit(UUID uuid) {
        lastAttemptMs.remove(uuid);
    }

    public long remainingMs(PlayerProfile profile, long nowMs) {
        if (profile == null) {
            return 0L;
        }
        return Math.max(0L, profile.getElementCooldownUntil() - nowMs);
    }

    public boolean isOnCooldown(PlayerProfile profile, long nowMs) {
        return remainingMs(profile, nowMs) > 0L;
    }

    public long effectiveCooldownMs(PlayerProfile profile) {
        if (profile == null || profile.getElement() == null) {
            return 0L;
        }
        double humanMult = plugin.getConfig().getDouble("race-element.human-cooldown-multiplier", 0.85);
        long minFloor = plugin.getConfig().getLong("race-element.min-cooldown-ms", 8000L);
        return RaceBalanceRules.computeElementCooldownMs(
            profile.getElement().baseCooldownMs,
            profile.getRace(),
            humanMult,
            minFloor
        );
    }

    public void startCooldown(PlayerProfile profile, long nowMs) {
        if (profile == null || profile.getElement() == null) {
            return;
        }
        long cdMs = effectiveCooldownMs(profile);
        profile.setElementCooldownUntil(nowMs + cdMs);
        storage.saveAsync(profile);
    }

    public Component formatActionBarComponent(PlayerProfile profile, long nowMs) {
        if (profile == null || !profile.hasElement()) {
            return null;
        }
        ElementType el = profile.getElement();
        long rem = remainingMs(profile, nowMs);
        String prefix = "[" + el.displayName.toUpperCase() + "] " + el.skillName + " — ";
        if (rem <= 0L) {
            return Component.text(prefix + "Sẵn sàng", el.color);
        }
        String secs = String.format("%.1fs", rem / 1000.0);
        return Component.text(prefix + secs, NamedTextColor.GRAY);
    }
}
