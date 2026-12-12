package com.tripmonogatari.core.character;

import java.util.List;
import java.util.UUID;

/**
 * Persistent character profile keyed strictly by UUID.
 */
public final class PlayerProfile {

    private final UUID uuid;
    private volatile RaceType race;
    private volatile ElementType element;
    private volatile List<ElementType> elementCandidates;
    private volatile long raceSelectedAt;
    private volatile long elementAwakenedAt;
    private volatile long elementCooldownUntil;
    private volatile int profileVersion;

    public PlayerProfile(UUID uuid) {
        this(uuid, null, null, List.of(), 0L, 0L, 0L, 1);
    }

    public PlayerProfile(
        UUID uuid,
        RaceType race,
        ElementType element,
        long raceSelectedAt,
        long elementAwakenedAt,
        long elementCooldownUntil,
        int profileVersion
    ) {
        this(uuid, race, element, List.of(), raceSelectedAt, elementAwakenedAt, elementCooldownUntil, profileVersion);
    }

    public PlayerProfile(
        UUID uuid,
        RaceType race,
        ElementType element,
        List<ElementType> elementCandidates,
        long raceSelectedAt,
        long elementAwakenedAt,
        long elementCooldownUntil,
        int profileVersion
    ) {
        this.uuid = uuid;
        this.race = race;
        this.element = element;
        this.elementCandidates = elementCandidates != null ? List.copyOf(elementCandidates) : List.of();
        this.raceSelectedAt = raceSelectedAt;
        this.elementAwakenedAt = elementAwakenedAt;
        this.elementCooldownUntil = elementCooldownUntil;
        this.profileVersion = profileVersion;
    }

    public UUID getUuid() {
        return uuid;
    }

    public RaceType getRace() {
        return race;
    }

    public void setRace(RaceType race, long selectedAtMs) {
        this.race = race;
        this.raceSelectedAt = selectedAtMs;
    }

    public ElementType getElement() {
        return element;
    }

    public void setElement(ElementType element, long awakenedAtMs) {
        this.element = element;
        this.elementAwakenedAt = awakenedAtMs;
        if (element != null) {
            this.elementCandidates = List.of();
        }
    }

    public List<ElementType> getElementCandidates() {
        return elementCandidates;
    }

    public void setElementCandidates(List<ElementType> candidates) {
        this.elementCandidates = candidates != null ? List.copyOf(candidates) : List.of();
    }

    public long getRaceSelectedAt() {
        return raceSelectedAt;
    }

    public long getElementAwakenedAt() {
        return elementAwakenedAt;
    }

    public long getElementCooldownUntil() {
        return elementCooldownUntil;
    }

    public void setElementCooldownUntil(long elementCooldownUntil) {
        this.elementCooldownUntil = elementCooldownUntil;
    }

    public int getProfileVersion() {
        return profileVersion;
    }

    public boolean hasRace() {
        return race != null;
    }

    public boolean hasElement() {
        return element != null;
    }
}
