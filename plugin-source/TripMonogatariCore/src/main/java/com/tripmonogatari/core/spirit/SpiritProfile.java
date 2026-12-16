package com.tripmonogatari.core.spirit;

import java.util.Locale;
import java.util.Objects;
import java.util.UUID;

/**
 * Immutable authoritative SQLite player record for Four Elements & Spirit Awakening.
 */
public record SpiritProfile(
    UUID uuid,
    SpiritElement element,
    String legacyElement,
    ElementSource elementSource,
    SpiritElement spiritSoulClaimed,
    TrialState trialFire,
    TrialState trialWater,
    TrialState trialAir,
    TrialState trialEarth,
    long awakenedAtEpochMs,
    boolean needsMigration
) {

    public enum ElementSource {
        SPIRIT_TRIAL,
        LEGACY_MIGRATION,
        ADMIN_OVERRIDE;

        public static ElementSource fromString(String raw) {
            if (raw == null || raw.isBlank()) {
                return null;
            }
            try {
                return ElementSource.valueOf(raw.trim().toUpperCase(Locale.ROOT));
            } catch (IllegalArgumentException ex) {
                return null;
            }
        }
    }

    public enum TrialState {
        NOT_STARTED,
        IN_PROGRESS,
        COMPLETED;

        public static TrialState fromString(String raw) {
            if (raw == null || raw.isBlank()) {
                return NOT_STARTED;
            }
            try {
                return TrialState.valueOf(raw.trim().toUpperCase(Locale.ROOT));
            } catch (IllegalArgumentException ex) {
                return NOT_STARTED;
            }
        }
    }

    public SpiritProfile {
        Objects.requireNonNull(uuid, "uuid");
        trialFire = trialFire != null ? trialFire : TrialState.NOT_STARTED;
        trialWater = trialWater != null ? trialWater : TrialState.NOT_STARTED;
        trialAir = trialAir != null ? trialAir : TrialState.NOT_STARTED;
        trialEarth = trialEarth != null ? trialEarth : TrialState.NOT_STARTED;
    }

    public static SpiritProfile empty(UUID uuid) {
        return new SpiritProfile(
            uuid,
            null,
            null,
            null,
            null,
            TrialState.NOT_STARTED,
            TrialState.NOT_STARTED,
            TrialState.NOT_STARTED,
            TrialState.NOT_STARTED,
            0L,
            false
        );
    }

    public TrialState trialProgress(SpiritElement target) {
        Objects.requireNonNull(target, "target");
        return switch (target) {
            case FIRE -> trialFire;
            case WATER -> trialWater;
            case AIR -> trialAir;
            case EARTH -> trialEarth;
        };
    }

    public int scoreboardElementId() {
        return element != null ? element.id : 0;
    }

    public SpiritProfile withTrialProgress(SpiritElement target, TrialState state) {
        Objects.requireNonNull(target, "target");
        TrialState safe = state != null ? state : TrialState.NOT_STARTED;
        return new SpiritProfile(
            uuid,
            element,
            legacyElement,
            elementSource,
            spiritSoulClaimed,
            target == SpiritElement.FIRE ? safe : trialFire,
            target == SpiritElement.WATER ? safe : trialWater,
            target == SpiritElement.AIR ? safe : trialAir,
            target == SpiritElement.EARTH ? safe : trialEarth,
            awakenedAtEpochMs,
            needsMigration
        );
    }

    public SpiritProfile withBoundElement(
        SpiritElement newElement,
        ElementSource source,
        SpiritElement claimedSoul,
        long awakenedAtMs
    ) {
        Objects.requireNonNull(newElement, "newElement");
        return new SpiritProfile(
            uuid,
            newElement,
            legacyElement,
            source,
            claimedSoul,
            newElement == SpiritElement.FIRE && source == ElementSource.SPIRIT_TRIAL ? TrialState.COMPLETED : trialFire,
            newElement == SpiritElement.WATER && source == ElementSource.SPIRIT_TRIAL ? TrialState.COMPLETED : trialWater,
            newElement == SpiritElement.AIR && source == ElementSource.SPIRIT_TRIAL ? TrialState.COMPLETED : trialAir,
            newElement == SpiritElement.EARTH && source == ElementSource.SPIRIT_TRIAL ? TrialState.COMPLETED : trialEarth,
            awakenedAtMs,
            false
        );
    }

    public SpiritProfile withResetElement() {
        return new SpiritProfile(
            uuid,
            null,
            legacyElement,
            null,
            null,
            trialFire,
            trialWater,
            trialAir,
            trialEarth,
            0L,
            false
        );
    }
}
