package com.tripmonogatari.core.character;

import java.util.concurrent.ThreadLocalRandom;

/**
 * Element awakening lookup & uniform random assignment across 9 Elements.
 * Never rerolls an already-awakened Element on login.
 */
public final class ElementManager {

    private final ProfileStorage storage;

    public ElementManager(ProfileStorage storage) {
        this.storage = storage;
    }

    public ElementType rollRandomElement() {
        ElementType[] all = ElementType.values();
        return all[ThreadLocalRandom.current().nextInt(all.length)];
    }

    /**
     * Awakens a random Element ONLY if the player does not already have one,
     * persisting to SQLite asynchronously at once.
     */
    public ElementType awakenIfUnset(PlayerProfile profile) {
        if (profile == null) {
            return null;
        }
        if (profile.hasElement()) {
            return profile.getElement();
        }
        ElementType rolled = rollRandomElement();
        profile.setElement(rolled, System.currentTimeMillis());
        storage.saveAsync(profile);
        storage.logAuditAsync(profile.getUuid(), "SYSTEM_AWAKENING", "AWAKEN_ELEMENT", "NONE", rolled.id);
        return rolled;
    }

    /**
     * Explicit Admin override only (never exposed to player self-reroll UI).
     */
    public void adminOverrideElement(PlayerProfile profile, ElementType target, String actor) {
        if (profile == null || target == null) {
            return;
        }
        ElementType oldEl = profile.getElement();
        profile.setElement(target, System.currentTimeMillis());
        profile.setElementCooldownUntil(0L);
        storage.saveAsync(profile);
        storage.logAuditAsync(
            profile.getUuid(),
            actor,
            "ADMIN_OVERRIDE_ELEMENT",
            oldEl != null ? oldEl.id : "NONE",
            target.id
        );
    }
}
