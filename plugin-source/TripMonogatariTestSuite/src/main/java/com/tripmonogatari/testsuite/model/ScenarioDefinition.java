package com.tripmonogatari.testsuite.model;

import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import org.yaml.snakeyaml.Yaml;

import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Pattern;

/**
 * Immutable YAML Scenario Definition + strict contract validation (Section 8.1).
 * Rejects unregistered actions or malformed definitions before execution starts.
 */
public record ScenarioDefinition(
    String id,
    String name,
    int version,
    List<String> requiredPlugins,
    SafetyMode safetyMode,
    int timeoutSeconds,
    List<ScenarioStep> steps,
    ReportOptions reportOptions
) {
    public ScenarioDefinition {
        requiredPlugins = requiredPlugins == null ? List.of() : List.copyOf(requiredPlugins);
        steps = steps == null ? List.of() : List.copyOf(steps);
        reportOptions = reportOptions == null ? ReportOptions.DEFAULTS : reportOptions;
    }

    public record ScenarioStep(
        String id,
        String action,
        Map<String, Object> params
    ) {
        public ScenarioStep {
            params = params == null ? Map.of() : Collections.unmodifiableMap(new LinkedHashMap<>(params));
        }

        public String stringParam(String key, String fallback) {
            Object v = params.get(key);
            return v == null ? fallback : String.valueOf(v);
        }

        public List<String> stringListParam(String key) {
            Object v = params.get(key);
            if (!(v instanceof List<?> list)) return List.of();
            List<String> out = new ArrayList<>();
            for (Object item : list) {
                if (item != null) out.add(String.valueOf(item));
            }
            return List.copyOf(out);
        }

        public List<Double> doubleListParam(String key) {
            Object v = params.get(key);
            if (!(v instanceof List<?> list)) return List.of();
            List<Double> out = new ArrayList<>();
            for (Object item : list) {
                if (item instanceof Number n) {
                    out.add(n.doubleValue());
                } else if (item != null) {
                    out.add(Double.parseDouble(String.valueOf(item)));
                }
            }
            return List.copyOf(out);
        }
    }

    public record ReportOptions(
        boolean includeEvents,
        boolean includeAssertions,
        boolean includeMetrics,
        boolean generateAiBundle
    ) {
        public static final ReportOptions DEFAULTS = new ReportOptions(true, true, true, true);
    }

    @SuppressWarnings("unchecked")
    public static ScenarioDefinition parseYaml(String yamlText) {
        if (yamlText == null || yamlText.isBlank()) {
            throw new IllegalArgumentException("Scenario YAML content is empty");
        }
        Yaml yaml = new Yaml();
        Object loaded = yaml.load(yamlText);
        if (!(loaded instanceof Map<?, ?> rawMap)) {
            throw new IllegalArgumentException("Scenario YAML root must be a mapping");
        }
        Map<String, Object> root = (Map<String, Object>) rawMap;

        String id = reqString(root, "id");
        String name = optString(root, "name", id);
        int version = optInt(root, "version", 1);

        List<String> reqPlugins = new ArrayList<>();
        Object reqObj = root.get("requirements");
        if (reqObj instanceof Map<?, ?> reqMap && reqMap.get("plugins") instanceof List<?> pList) {
            for (Object p : pList) {
                if (p != null) reqPlugins.add(String.valueOf(p));
            }
        }

        SafetyMode mode = SafetyMode.SAFE;
        int timeout = 300;
        if (root.get("session") instanceof Map<?, ?> sessMap) {
            Object sm = sessMap.get("safety_mode");
            if (sm != null) {
                mode = SafetyMode.parse(String.valueOf(sm));
            }
            Object ts = sessMap.get("timeout_seconds");
            if (ts instanceof Number n) {
                timeout = Math.max(10, n.intValue());
            }
        }

        List<ScenarioStep> steps = new ArrayList<>();
        Object stepsObj = root.get("steps");
        if (!(stepsObj instanceof List<?> rawSteps) || rawSteps.isEmpty()) {
            throw new IllegalArgumentException("Scenario '" + id + "' must define a non-empty 'steps' list");
        }
        for (int i = 0; i < rawSteps.size(); i++) {
            Object sItem = rawSteps.get(i);
            if (!(sItem instanceof Map<?, ?> sMapRaw)) {
                throw new IllegalArgumentException("Scenario '" + id + "' step #" + i + " must be a mapping");
            }
            Map<String, Object> sMap = (Map<String, Object>) sMapRaw;
            String stepId = reqString(sMap, "id");
            String action = reqString(sMap, "action");
            Map<String, Object> params = new LinkedHashMap<>();
            for (Map.Entry<String, Object> e : sMap.entrySet()) {
                if (!"id".equals(e.getKey()) && !"action".equals(e.getKey())) {
                    params.put(e.getKey(), e.getValue());
                }
            }
            steps.add(new ScenarioStep(stepId, action, params));
        }

        ReportOptions reportOpts = ReportOptions.DEFAULTS;
        if (root.get("report") instanceof Map<?, ?> repMap) {
            reportOpts = new ReportOptions(
                optBool(repMap, "include_events", true),
                optBool(repMap, "include_assertions", true),
                optBool(repMap, "include_metrics", true),
                optBool(repMap, "generate_ai_bundle", true)
            );
        }

        return new ScenarioDefinition(id, name, version, reqPlugins, mode, timeout, steps, reportOpts);
    }

    public static ScenarioDefinition parseStream(InputStream in) {
        if (in == null) throw new IllegalArgumentException("InputStream is null");
        StringBuilder sb = new StringBuilder();
        try (InputStreamReader reader = new InputStreamReader(in, StandardCharsets.UTF_8)) {
            char[] buf = new char[2048];
            int r;
            while ((r = reader.read(buf)) != -1) {
                sb.append(buf, 0, r);
            }
        } catch (Exception e) {
            throw new IllegalStateException("Failed to read scenario stream: " + e.getMessage(), e);
        }
        return parseYaml(sb.toString());
    }

    public static final Pattern SAFE_IDENTIFIER = Pattern.compile("^[A-Za-z0-9_:-]{1,64}$");
    public static final Pattern SAFE_WAYPOINT = Pattern.compile("^[A-Za-z0-9_-]{1,48}$");

    /**
     * Validates that every step references a registered action and has safe, valid parameters.
     * Never allows executing unregistered actions or shell/command injection tokens (Guide V1 §8.1).
     */
    public List<String> validateAgainstRegistry(Set<String> registeredActions) {
        List<String> errors = new ArrayList<>();
        Set<String> seenStepIds = new java.util.HashSet<>();
        for (ScenarioStep step : steps) {
            if (!seenStepIds.add(step.id())) {
                errors.add("Duplicate step id: " + step.id());
            }
            if (!registeredActions.contains(step.action())) {
                errors.add("Unregistered action '" + step.action() + "' at step '" + step.id() + "'");
            }
            if ("boss.summon".equals(step.action())) {
                String mobId = step.stringParam("mob_id", "");
                if (mobId.isBlank()) {
                    errors.add("Step '" + step.id() + "' (boss.summon) requires 'mob_id'");
                } else if (!SAFE_IDENTIFIER.matcher(mobId).matches()) {
                    errors.add("Step '" + step.id() + "' (boss.summon) has unsafe mob_id: " + mobId);
                }
            }
            if ("boss.skill_smoke_test".equals(step.action())) {
                String skill = step.stringParam("skill", "");
                if (!skill.isBlank() && !SAFE_IDENTIFIER.matcher(skill).matches()) {
                    errors.add("Step '" + step.id() + "' (boss.skill_smoke_test) has unsafe skill id: " + skill);
                }
            }
            if ("location.teleport".equals(step.action())) {
                String target = step.stringParam("target", "");
                if (target.isBlank()) {
                    errors.add("Step '" + step.id() + "' (location.teleport) requires 'target'");
                } else if (!SAFE_WAYPOINT.matcher(target).matches()) {
                    errors.add("Step '" + step.id() + "' (location.teleport) has unsafe target waypoint: " + target);
                }
            }
        }
        return List.copyOf(errors);
    }

    private static String reqString(Map<String, Object> map, String key) {
        Object v = map.get(key);
        if (v == null || String.valueOf(v).isBlank()) {
            throw new IllegalArgumentException("Missing required field: '" + key + "'");
        }
        return String.valueOf(v).trim();
    }

    private static String optString(Map<String, Object> map, String key, String fallback) {
        Object v = map.get(key);
        return (v == null || String.valueOf(v).isBlank()) ? fallback : String.valueOf(v).trim();
    }

    private static int optInt(Map<String, Object> map, String key, int fallback) {
        Object v = map.get(key);
        if (v instanceof Number n) return n.intValue();
        return fallback;
    }

    private static boolean optBool(Map<?, ?> map, String key, boolean fallback) {
        Object v = map.get(key);
        if (v instanceof Boolean b) return b;
        return fallback;
    }
}
