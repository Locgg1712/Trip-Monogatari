package com.tripmonogatari.core.wildlife;

import java.util.Locale;

/**
 * The 4 synchronized Frog Band instruments played by Nitwit Ribbits.
 * Stores pure string keys so unit tests stay independent of the live Bukkit sound registry.
 */
public enum RibbitInstrument {
    GUITAR("guitar", "entity/wildlife/ribbit_inst_guitar", "block.note_block.guitar"),
    BONGO("bongo", "entity/wildlife/ribbit_inst_bongo", "block.note_block.basedrum"),
    FLUTE("flute", "entity/wildlife/ribbit_inst_flute", "block.note_block.flute"),
    CELLO("cello", "entity/wildlife/ribbit_inst_cello", "block.note_block.bass");

    private final String key;
    private final String propModel;
    private final String soundKey;

    RibbitInstrument(String key, String propModel, String soundKey) {
        this.key = key;
        this.propModel = propModel;
        this.soundKey = soundKey;
    }

    public String key() {
        return key;
    }

    public String propModel() {
        return propModel;
    }

    public String soundKey() {
        return soundKey;
    }

    public static RibbitInstrument fromKey(String raw) {
        if (raw == null || raw.isBlank()) {
            return null;
        }
        String lower = raw.trim().toLowerCase(Locale.ROOT);
        for (RibbitInstrument i : values()) {
            if (i.key.equals(lower) || i.name().toLowerCase(Locale.ROOT).equals(lower)) {
                return i;
            }
        }
        return null;
    }
}
