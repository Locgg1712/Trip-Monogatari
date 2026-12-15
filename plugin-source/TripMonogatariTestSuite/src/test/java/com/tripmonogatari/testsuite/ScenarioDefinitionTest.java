package com.tripmonogatari.testsuite;

import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.TestEnums.SafetyMode;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry;
import org.junit.jupiter.api.Test;

import java.io.InputStream;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class ScenarioDefinitionTest {

    @Test
    void allBundledScenariosParseAndValidateAgainstActionRegistry() {
        ScenarioActionRegistry registry = new ScenarioActionRegistry();
        for (String name : List.of(
            "scenarios/SERVER_SMOKE_TEST.yml",
            "scenarios/BOSS_TREMORZILLA_FULL.yml",
            "scenarios/BOSS_PROTOTYPE_3_SMOKE.yml",
            "scenarios/DATAPACK_CORE_VERIFICATION.yml"
        )) {
            InputStream in = getClass().getClassLoader().getResourceAsStream(name);
            assertNotNull(in, "Missing bundled scenario resource: " + name);
            ScenarioDefinition def = ScenarioDefinition.parseStream(in);
            List<String> errs = def.validateAgainstRegistry(registry.registeredActionNames());
            assertTrue(errs.isEmpty(), "Validation errors in " + name + ": " + errs);
        }
    }

    @Test
    void rejectsUnregisteredActionAndMissingRequiredParams() {
        String badYaml = """
            id: BAD_SCENARIO
            name: Invalid Action Test
            version: 1
            session:
              safety_mode: CONTROLLED
            steps:
              - id: s1
                action: totally.unregistered_action
              - id: s2
                action: boss.summon
            """;
        ScenarioDefinition def = ScenarioDefinition.parseYaml(badYaml);
        assertEquals(SafetyMode.CONTROLLED, def.safetyMode());

        ScenarioActionRegistry registry = new ScenarioActionRegistry();
        List<String> errs = def.validateAgainstRegistry(registry.registeredActionNames());
        assertEquals(2, errs.size());
        assertTrue(errs.get(0).contains("Unregistered action"));
        assertTrue(errs.get(1).contains("requires 'mob_id'"));
    }
}
