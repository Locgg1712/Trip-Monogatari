package com.tripmonogatari.testsuite.model;

/**
 * Canonical status, safety, severity, and classification enums matching
 * TRIP_MONOGATARI_TEST_SUITE_GUIDE_V1.md (Sections 1.1, 3.1, 4.4, 4.8, 6).
 */
public final class TestEnums {
    private TestEnums() {}

    public enum TestStatus {
        PROPOSED,
        APPROVED,
        IMPLEMENTING,
        IMPLEMENTED,
        TESTING,
        TESTED,
        FAILED,
        BLOCKED,
        SKIPPED
    }

    public enum AssertionStatus {
        PASS,
        FAIL,
        BLOCKED,
        INCONCLUSIVE
    }

    public enum CleanupStatus {
        CLEAN,
        PARTIAL,
        FAILED
    }

    public enum SafetyMode {
        SAFE,
        CONTROLLED,
        DESTRUCTIVE;

        public boolean allowsTemporaryResources() {
            return this == CONTROLLED || this == DESTRUCTIVE;
        }

        public boolean isDestructive() {
            return this == DESTRUCTIVE;
        }

        public static SafetyMode parse(String raw) {
            if (raw == null || raw.isBlank()) {
                return SAFE;
            }
            return SafetyMode.valueOf(raw.trim().toUpperCase());
        }
    }

    public enum Severity {
        CRITICAL,
        HIGH,
        MEDIUM,
        LOW,
        INFO
    }

    public enum FailureClassification {
        CODE,
        CONFIG,
        DEPENDENCY,
        DATAPACK,
        RESOURCE_PACK,
        ENVIRONMENT,
        TEST_SETUP,
        PERMISSION,
        PERFORMANCE,
        UNKNOWN
    }
}
