package com.tripmonogatari.testsuite.scenario;

import com.tripmonogatari.testsuite.model.ScenarioDefinition;
import com.tripmonogatari.testsuite.model.ScenarioDefinition.ScenarioStep;
import com.tripmonogatari.testsuite.model.TestEnums.AssertionStatus;
import com.tripmonogatari.testsuite.model.TestEnums.Severity;
import com.tripmonogatari.testsuite.model.TestRecords.EventRecord;
import com.tripmonogatari.testsuite.registry.DynamicRegistryScanner;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry.ActionContext;
import com.tripmonogatari.testsuite.scenario.ScenarioActionRegistry.ActionHandler;
import com.tripmonogatari.testsuite.session.SessionManager;
import com.tripmonogatari.testsuite.session.TestSession;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.entity.Player;
import org.bukkit.plugin.Plugin;
import org.bukkit.scheduler.BukkitTask;

import java.nio.file.Path;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * Automated Scenario Engine supporting step-by-step execution, timeout (with cleanup!),
 * pause/resume, cancel, structured error logging, and guaranteed final report export.
 * Note: loopTask is managed EXCLUSIVELY by ScenarioRunner (never registered in session.ownedTasks)
 * so mid-scenario `session.cleanup` steps never self-cancel the running scenario!
 */
public final class ScenarioRunner {

    public enum RunState { IDLE, RUNNING, PAUSED, COMPLETED, CANCELLED, TIMED_OUT }

    private final Plugin plugin;
    private final ScenarioActionRegistry registry;
    private final SessionManager sessionManager;
    private final DynamicRegistryScanner registryScanner;
    private final Map<String, Location> locations;

    private volatile RunState state = RunState.IDLE;
    private volatile ScenarioDefinition activeScenario;
    private volatile BukkitTask loopTask;
    private final AtomicInteger currentStepIdx = new AtomicInteger(0);
    private final AtomicBoolean paused = new AtomicBoolean(false);
    private volatile Instant deadline;
    private volatile Player activeActor;

    public ScenarioRunner(
        Plugin plugin,
        ScenarioActionRegistry registry,
        SessionManager sessionManager,
        DynamicRegistryScanner registryScanner,
        Map<String, Location> locations
    ) {
        this.plugin = plugin;
        this.registry = registry;
        this.sessionManager = sessionManager;
        this.registryScanner = registryScanner;
        this.locations = locations;
    }

    public RunState getState() { return state; }
    public ScenarioDefinition getActiveScenario() { return activeScenario; }
    public int getCurrentStepIndex() { return currentStepIdx.get(); }

    public void start(ScenarioDefinition scenario, TestSession session, Player actor) {
        if (state == RunState.RUNNING || state == RunState.PAUSED) {
            throw new IllegalStateException("Another scenario is already active: " + (activeScenario != null ? activeScenario.id() : "unknown"));
        }
        List<String> validationErrors = scenario.validateAgainstRegistry(registry.registeredActionNames());
        if (!validationErrors.isEmpty()) {
            throw new IllegalArgumentException("Scenario validation failed: " + String.join("; ", validationErrors));
        }

        session.setScenario(scenario.id(), scenario.version(), scenario.reportOptions());
        this.activeScenario = scenario;
        this.activeActor = actor;
        this.currentStepIdx.set(0);
        this.paused.set(false);
        this.deadline = Instant.now().plusSeconds(scenario.timeoutSeconds());
        this.state = RunState.RUNNING;

        session.recordEvent(
            "INFO", "SCENARIO", "SCENARIO_STARTED",
            actor != null ? actor.getUniqueId().toString() : "CONSOLE",
            (actor != null && actor.isOnline()) ? actor.getWorld().getName() : null,
            "Started scenario " + scenario.id() + " (" + scenario.steps().size() + " steps)",
            Map.of("scenario_id", scenario.id(), "version", scenario.version(), "timeout_seconds", scenario.timeoutSeconds())
        );

        notifyActor(actor, Component.text("▶ [Scenario] Bắt đầu " + scenario.id() + " (" + scenario.steps().size() + " bước, timeout " + scenario.timeoutSeconds() + "s)", NamedTextColor.AQUA));

        // Do NOT register loopTask in session.ownedTasks — session.cleanup steps must not kill this runner!
        this.loopTask = Bukkit.getScheduler().runTaskTimer(plugin, () -> tickStep(session), 10L, 20L);
    }

    /**
     * Pure synchronous step execution helper for deterministic JUnit 5 testing of ScenarioRunner
     * (verifies mid-scenario session.cleanup does not abort remaining steps).
     */
    public RunState runSynchronouslyForTest(ScenarioDefinition scenario, TestSession session) {
        List<String> validationErrors = scenario.validateAgainstRegistry(registry.registeredActionNames());
        if (!validationErrors.isEmpty()) {
            throw new IllegalArgumentException("Scenario validation failed: " + String.join("; ", validationErrors));
        }
        session.setScenario(scenario.id(), scenario.version(), scenario.reportOptions());
        this.activeScenario = scenario;
        this.activeActor = null;
        this.currentStepIdx.set(0);
        this.paused.set(false);
        this.deadline = Instant.now().plusSeconds(scenario.timeoutSeconds());
        this.state = RunState.RUNNING;

        while (state == RunState.RUNNING) {
            tickStep(session);
        }
        return state;
    }

    public boolean pause() {
        if (state != RunState.RUNNING) return false;
        paused.set(true);
        state = RunState.PAUSED;
        return true;
    }

    public boolean resume() {
        if (state != RunState.PAUSED) return false;
        paused.set(false);
        state = RunState.RUNNING;
        return true;
    }

    public boolean cancel(TestSession session, String actorUuid) {
        if (state != RunState.RUNNING && state != RunState.PAUSED) return false;
        stopLoop();
        state = RunState.CANCELLED;
        if (session != null) {
            session.recordEvent("WARN", "SCENARIO", "SCENARIO_CANCELLED", actorUuid, null, "Scenario cancelled by operator", Map.of("step_index", currentStepIdx.get()));
            sessionManager.cleanupSession(session, actorUuid);
        }
        return true;
    }

    private void tickStep(TestSession session) {
        if (state != RunState.RUNNING || paused.get()) return;
        ScenarioDefinition sc = this.activeScenario;
        if (sc == null) {
            stopLoop();
            state = RunState.IDLE;
            return;
        }
        Player onlineActor = (activeActor != null && activeActor.isOnline()) ? activeActor : null;
        String actorUuid = activeActor != null ? activeActor.getUniqueId().toString() : "CONSOLE";

        if (Instant.now().isAfter(deadline)) {
            stopLoop();
            state = RunState.TIMED_OUT;
            EventRecord ev = session.recordEvent("ERROR", "SCENARIO", "SCENARIO_TIMEOUT", actorUuid, null, "Scenario exceeded timeout of " + sc.timeoutSeconds() + "s", Map.of("step_index", currentStepIdx.get()));
            session.recordAssertion(sc.id(), "timeout", "scenario-timeout", Map.of("completed_before_timeout", true), Map.of("timed_out", true), AssertionStatus.FAIL, List.of(ev.eventId()), sc.timeoutSeconds() * 1000L, Severity.HIGH);
            // Always cleanup owned resources on timeout so no spawned entities leak!
            sessionManager.cleanupSession(session, actorUuid);
            finishAndExport(session, actorUuid, "⏱ Scenario hết thời gian chờ (TIMEOUT) & đã cleanup!");
            return;
        }

        int idx = currentStepIdx.getAndIncrement();
        if (idx >= sc.steps().size()) {
            stopLoop();
            state = RunState.COMPLETED;
            session.recordEvent("INFO", "SCENARIO", "SCENARIO_COMPLETED", actorUuid, null, "Completed all steps of " + sc.id(), Map.of("steps_executed", sc.steps().size()));
            finishAndExport(session, actorUuid, "✔ Scenario " + sc.id() + " hoàn tất!");
            return;
        }

        ScenarioStep step = sc.steps().get(idx);
        EventRecord stepEv = session.recordEvent("INFO", "SCENARIO", "STEP_START", actorUuid, null, "Executing step " + step.id() + " (" + step.action() + ")", Map.of("step_index", idx, "action", step.action()));
        notifyActor(onlineActor, Component.text("  • [" + (idx + 1) + "/" + sc.steps().size() + "] " + step.id() + " (" + step.action() + ")", NamedTextColor.GRAY));

        ActionHandler handler = registry.get(step.action());
        if (handler == null) {
            session.recordAssertion(sc.id(), step.id(), "action-registered", Map.of("registered", true), Map.of("registered", false, "action", step.action()), AssertionStatus.BLOCKED, List.of(stepEv.eventId()), 0L, Severity.HIGH);
            return;
        }
        try {
            ActionContext ctx = new ActionContext(plugin, session, sessionManager, registryScanner, sc, onlineActor, locations);
            handler.execute(ctx, step);
        } catch (Throwable ex) {
            session.recordError("SCENARIO", step.action(), step.id(), ex, List.of(stepEv.eventId()), Severity.HIGH);
            session.recordAssertion(sc.id(), step.id(), "step-no-exception", Map.of("exception", "none"), Map.of("exception", ex.getClass().getSimpleName(), "message", String.valueOf(ex.getMessage())), AssertionStatus.FAIL, List.of(stepEv.eventId()), 0L, Severity.HIGH);
        }
    }

    private void finishAndExport(TestSession session, String actorUuid, String msg) {
        try {
            Path dir = sessionManager.exportReport(session, actorUuid);
            notifyActor(activeActor, Component.text(msg + " Report: " + dir.getFileName(), NamedTextColor.GREEN));
        } catch (Exception ex) {
            session.recordError("REPORT", "EXPORT", session.getSessionId(), ex, List.of(), Severity.HIGH);
            notifyActor(activeActor, Component.text("✖ Lỗi xuất report: " + ex.getMessage(), NamedTextColor.RED));
        }
    }

    private void stopLoop() {
        BukkitTask t = this.loopTask;
        this.loopTask = null;
        if (t != null && !t.isCancelled()) {
            t.cancel();
        }
    }

    private static void notifyActor(Player actor, Component msg) {
        if (actor != null && actor.isOnline()) {
            actor.sendMessage(msg);
        }
    }
}
