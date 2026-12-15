package com.tripmonogatari.testsuite.privacy;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.regex.Pattern;
import java.util.stream.Stream;

/**
 * Privacy & Security Enforcement for AI-Readable Test Logs (Section 7 of Guide V1).
 * - Redacts compound & JSON-quoted secrets (secret_token=..., "api_key":"...", Bearer ..., creds URLs, IPv4).
 * - Optionally redacts player names to short UUID aliases.
 * - Enforces local-only policy (auto_upload is strictly disabled).
 * - Supports retention pruning by age (days) and max session count.
 */
public final class PrivacyRedactor {

    // Matches both plain compound keys (secret_token=abc, db.password=xyz) and JSON-quoted keys ("api_key":"abc")
    private static final Pattern KEY_VALUE_SECRET = Pattern.compile(
        "(?i)([\"']?[A-Za-z0-9_.-]*(?:password|passwd|pwd|secret|token|api[_-]?key|access[_-]?key|private[_-]?key|authorization)[\"']?)\\s*([=:])\\s*(\"[^\"]*\"|'[^']*'|[^\\s,}\\]\"']+)"
    );
    private static final Pattern BEARER_PATTERN = Pattern.compile(
        "(?i)\\b(Bearer|Basic)\\s+[A-Za-z0-9._\\-+/=]{8,}"
    );
    private static final Pattern URL_CRED_PATTERN = Pattern.compile(
        "(?i)([a-z][a-z0-9+.-]*://)([^:/@\\s]+):([^@\\s]+)@"
    );
    private static final Pattern IPV4_PATTERN = Pattern.compile(
        "\\b(?:(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)\\.){3}(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)\\b"
    );

    private final boolean redactPlayerNames;
    private final boolean redactSecrets;
    private final boolean redactChat;

    public PrivacyRedactor(boolean redactPlayerNames, boolean redactSecrets, boolean redactChat) {
        this.redactPlayerNames = redactPlayerNames;
        this.redactSecrets = redactSecrets;
        this.redactChat = redactChat;
    }

    public static PrivacyRedactor strictDefault() {
        return new PrivacyRedactor(true, true, true);
    }

    public boolean isRedactPlayerNames() { return redactPlayerNames; }
    public boolean isRedactSecrets() { return redactSecrets; }
    public boolean isRedactChat() { return redactChat; }

    /**
     * Always false per Guide V1 Section 7: plugin writes local files only and never uploads externally.
     */
    public static boolean isAutoUploadAllowed() {
        return false;
    }

    public String sanitizeText(String input) {
        if (input == null) return null;
        if (!redactSecrets) return input;
        String out = KEY_VALUE_SECRET.matcher(input).replaceAll(mr -> {
            String keyPart = mr.group(1);
            String sep = mr.group(2);
            String val = mr.group(3);
            boolean quoted = val.length() >= 2 && ((val.startsWith("\"") && val.endsWith("\"")) || (val.startsWith("'") && val.endsWith("'")));
            String replacement = quoted ? "\"[REDACTED]\"" : "[REDACTED]";
            return java.util.regex.Matcher.quoteReplacement(keyPart + sep + replacement);
        });
        out = BEARER_PATTERN.matcher(out).replaceAll("$1 [REDACTED]");
        out = URL_CRED_PATTERN.matcher(out).replaceAll("$1[REDACTED]:[REDACTED]@");
        out = IPV4_PATTERN.matcher(out).replaceAll("[REDACTED_IP]");
        return out;
    }

    public String formatPlayerIdentity(UUID uuid, String playerName) {
        if (redactPlayerNames) {
            if (uuid != null) {
                return "player:" + uuid.toString().substring(0, 8);
            }
            return "player:redacted";
        }
        return (playerName == null || playerName.isBlank())
            ? (uuid != null ? uuid.toString() : "UNKNOWN")
            : sanitizeText(playerName);
    }

    public Map<String, Object> sanitizeMap(Map<String, Object> source) {
        if (source == null || source.isEmpty()) return Map.of();
        Map<String, Object> copy = new LinkedHashMap<>();
        for (Map.Entry<String, Object> e : source.entrySet()) {
            String key = e.getKey();
            Object val = e.getValue();
            if (redactSecrets && isSensitiveKey(key)) {
                copy.put(key, "[REDACTED]");
            } else if (redactPlayerNames && isPlayerNameKey(key) && val instanceof String) {
                copy.put(key, "player:redacted");
            } else {
                copy.put(key, sanitizeValue(val));
            }
        }
        return Collections.unmodifiableMap(copy);
    }

    public List<String> sanitizeStringList(List<String> list) {
        if (list == null || list.isEmpty()) return List.of();
        List<String> out = new ArrayList<>(list.size());
        for (String s : list) {
            out.add(s == null ? null : sanitizeText(s));
        }
        return Collections.unmodifiableList(out);
    }

    @SuppressWarnings("unchecked")
    private Object sanitizeValue(Object val) {
        if (val == null) return null;
        if (val instanceof String s) return sanitizeText(s);
        if (val instanceof Map<?, ?> nested) return sanitizeMap((Map<String, Object>) nested);
        if (val instanceof List<?> list) {
            List<Object> sanitized = new ArrayList<>(list.size());
            for (Object item : list) {
                sanitized.add(sanitizeValue(item));
            }
            return Collections.unmodifiableList(sanitized);
        }
        return val;
    }

    private static boolean isSensitiveKey(String key) {
        if (key == null) return false;
        String k = key.toLowerCase();
        return k.contains("password") || k.contains("passwd") || k.equals("pwd") || k.endsWith("_pwd")
            || k.contains("secret") || k.contains("token")
            || k.contains("api_key") || k.contains("apikey") || k.contains("api-key")
            || k.contains("access_key") || k.contains("access-key")
            || k.contains("private_key") || k.contains("private-key")
            || k.contains("authorization") || k.contains("credential");
    }

    private static boolean isPlayerNameKey(String key) {
        if (key == null) return false;
        String k = key.toLowerCase();
        return k.equals("player_name") || k.equals("actor_name") || k.equals("username");
    }

    /**
     * Prunes old session directories under reportsRoot exceeding retentionDays or maxSessions.
     * Returns the list of pruned session directory names for audit logging.
     */
    public static List<String> pruneOldReports(Path reportsRoot, int retentionDays, int maxSessions) throws IOException {
        if (reportsRoot == null || !Files.exists(reportsRoot)) {
            return List.of();
        }
        List<Path> sessionDirs = new ArrayList<>();
        try (Stream<Path> walk = Files.walk(reportsRoot, 4)) {
            walk.filter(Files::isDirectory)
                .filter(p -> p.getFileName() != null && p.getFileName().toString().startsWith("TMTS-"))
                .forEach(sessionDirs::add);
        }
        if (sessionDirs.isEmpty()) return List.of();

        sessionDirs.sort(Comparator.comparing(p -> {
            try {
                return Files.getLastModifiedTime(p).toInstant();
            } catch (IOException e) {
                return Instant.EPOCH;
            }
        }));

        Instant cutoff = retentionDays > 0 ? Instant.now().minus(retentionDays, ChronoUnit.DAYS) : null;
        List<String> pruned = new ArrayList<>();
        int remaining = sessionDirs.size();

        for (Path dir : sessionDirs) {
            boolean expired = false;
            if (cutoff != null) {
                try {
                    expired = Files.getLastModifiedTime(dir).toInstant().isBefore(cutoff);
                } catch (IOException ignored) {
                    expired = false;
                }
            }
            boolean overLimit = maxSessions > 0 && remaining > maxSessions;
            if (expired || overLimit) {
                deleteRecursively(dir);
                pruned.add(dir.getFileName().toString());
                remaining--;
            }
        }
        return List.copyOf(pruned);
    }

    private static void deleteRecursively(Path dir) throws IOException {
        try (Stream<Path> walk = Files.walk(dir)) {
            List<Path> paths = walk.sorted(Comparator.reverseOrder()).toList();
            for (Path p : paths) {
                Files.deleteIfExists(p);
            }
        }
    }
}
