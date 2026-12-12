package com.tripmonogatari.core.character;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Element awakening lookup & V3 3-Candidate Awakening across 9 Elements.
 * Persists the 3 rolled candidates immediately so relogging never rerolls options,
 * and still strictly forbids free self-rerolling after choosing 1.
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
     * Returns the player's 3 persisted Awakening candidates, rolling & saving them once if absent.
     * Returns empty list if the player has already permanently awakened an Element.
     */
    public List<ElementType> rollOrGetThreeCandidates(PlayerProfile profile) {
        if (profile == null || profile.hasElement()) {
            return List.of();
        }
        List<ElementType> existing = profile.getElementCandidates();
        if (existing != null && existing.size() == 3) {
            return existing;
        }
        List<ElementType> pool = new ArrayList<>(Arrays.asList(ElementType.values()));
        Collections.shuffle(pool, ThreadLocalRandom.current());
        List<ElementType> picked = List.copyOf(pool.subList(0, 3));
        profile.setElementCandidates(picked);
        storage.saveSync(profile);
        return picked;
    }

    /**
     * Permanently locks 1 of the 3 rolled candidates (V3 Sec 6.3).
     */
    public boolean confirmCandidate(PlayerProfile profile, ElementType chosen) {
        if (profile == null || chosen == null || profile.hasElement()) {
            return false;
        }
        List<ElementType> candidates = profile.getElementCandidates();
        if (candidates == null || !candidates.contains(chosen)) {
            return false;
        }
        profile.setElement(chosen, System.currentTimeMillis());
        storage.saveSync(profile);
        storage.logAuditAsync(profile.getUuid(), "SYSTEM_AWAKENING", "AWAKEN_ELEMENT_3CHOICE", "NONE", chosen.id);
        return true;
    }

    /**
     * Direct 1-roll awakening (fallback when used programmatically without GUI).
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
