import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.player.Input;
import net.minecraft.server.network.CommonListenerCookie;
import net.minecraft.world.entity.Pose;
import net.minecraft.world.level.GameType;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.TestFunctionLoader;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.phys.Vec3;

class CheckV4Rituals {
    final GameTestHelper helper;
    final Vec3 origin;

    CheckV4Rituals(GameTestHelper test) {
        helper = test;
        origin = Vec3.atBottomCenterOf(test.absolutePos(new BlockPos(0, 20, 0)));
    }

    boolean command(String line) {
        var server = helper.getLevel().getServer();
        var ok = new boolean[1];
        var source = server.createCommandSourceStack().withPosition(origin)
            .withSuppressedOutput().withCallback((success, result) -> ok[0] = success);
        server.getCommands().performPrefixedCommand(source, line);
        return ok[0];
    }

    void check(String condition) {
        helper.assertTrue(command("execute " + condition), condition);
    }

    static final String ALTAR = "@n[type=marker,tag=tm.summon_altar,distance=..1]";
    static final String TICK = "execute as " + ALTAR +
        " at @s run function trip_monogatari:summon_altar/tick";

    enum Scenario {
        NO_SPAWN("witch_sister"), TWO_STACKS("warped_mosco"), WALL("void_worm"),
        AWAY("luxtructosaurus"), SINGLE("tremorzilla"), WATER("hullbreaker"),
        SISTERS("witch_sister"), VOID("void_worm"), LUX("luxtructosaurus");

        final String site;
        Scenario(String site) { this.site = site; }
    }

    void offer(String relic, int count, boolean second) {
        String data = "{\"trip_monogatari:summon_boss\":\"TRIP_BOSS_" + relic + "\"" +
            (second ? ",extra:1" : "") + "}";
        String pos = second ? "~1 ~0.3 ~" : "~ ~0.3 ~";
        String tag = second ? "extra" : "first";
        command("summon item " + pos + " {Tags:[\"" + tag + "\"],Item:{id:\"minecraft:flint\",count:" +
            count + ",components:{\"minecraft:custom_data\":" + data + "}}}");
    }

    void start(Scenario scene) {
        // Reuse the loaded area. Replace the entire inner floor and headroom
        // between placements even where a template omits blocks.
        command("kill @e[type=!player,distance=..32]");
        command("scoreboard players set #attempt tm.misc 0");
        command("fill ~-9 ~-2 ~-9 ~9 ~12 ~9 air");
        if (scene == Scenario.SINGLE) {
            command("place template trip_monogatari:tremorzilla_arena_west ~-25 ~-2 ~-23");
            command("place template trip_monogatari:tremorzilla_arena_east ~1 ~-2 ~-23");
            command("setblock ~ ~-2 ~ sandstone");
            command("setblock ~1 ~-2 ~ sandstone");
        } else {
            String depth = scene.site.equals("void_worm") ? "14" : "3";
            command("place template trip_monogatari:sanctuary_" + scene.site + " ~-23 ~-" + depth + " ~-23");
        }
        command("tp @a ~5 ~ ~");
        check("if entity @a[gamemode=survival,distance=..32]");
        check("if entity " + ALTAR);
        if (scene == Scenario.NO_SPAWN) command("tag " + ALTAR + " add no_spawn");
        String relic = scene.site.equals("witch_sister") ? "WITCH_KAIDAIA" : scene.site.toUpperCase(java.util.Locale.ROOT);
        if (scene == Scenario.SINGLE) command("setblock ~ ~ ~ snow[layers=1]");
        if (scene == Scenario.WATER) command("setblock ~1 ~ ~ seagrass");
        offer(relic, scene == Scenario.SINGLE ? 1 : 3, false);
        if (scene == Scenario.TWO_STACKS) offer(relic, 5, true);
        command(TICK);
        check("if entity @e[tag=tm.sa_cast]");
        check("if entity @e[tag=first,tag=tm.sa_offering]");
        check("unless entity @e[tag=extra,tag=tm.sa_offering]");
        if (scene == Scenario.TWO_STACKS) {
            command("summon marker ~ ~ ~ {Tags:[\"duplicate\",\"tm.sa_warped_mosco\"]}");
            command("execute as @e[tag=duplicate] at @s run function trip_monogatari:summon_altar/tick");
            check("unless entity @e[tag=duplicate,tag=tm.sa_cast]");
            check("if entity @e[tag=first,tag=tm.sa_offering]");
        }
    }

    void checkBrackets() {
        command("scoreboard players set #mounted tm.misc 0");
        command("execute as @e[type=item_display,tag=tm.v4.torch_bracket," +
            "nbt={item:{id:\"minecraft:cobblestone_slab\"},item_display:\"fixed\"}] at @s " +
            "if block ~ ~ ~ minecraft:wall_torch if block ^ ^ ^-0.4 minecraft:cracked_stone_bricks " +
            "run scoreboard players add #mounted tm.misc 1");
        check("if score #mounted tm.misc matches 20");
        check("unless entity @e[type=item_frame]");
    }

    void rotatedArena(String rotation, int x, int z, int dx, int dz) {
        command("kill @e[type=!player,distance=..40]");
        command("place template trip_monogatari:tremorzilla_arena_west ~" + x + " ~-2 ~" + z + " " + rotation);
        command("place template trip_monogatari:tremorzilla_arena_east ~" + (x + dx) +
            " ~-2 ~" + (z + dz) + " " + rotation);
        check("if entity " + ALTAR);
        checkBrackets();
        System.out.println("OK Tremorzilla / " + rotation);
    }

    record Rig(String name, int displays, int boxes, boolean guardian) {}
    static final java.util.Map<String, Rig> rigs = new java.util.LinkedHashMap<>();

    void countLinked(String boss, String selector, int expected) {
        String core = "@n[tag=tm.dp_boss_core,tag=tm.bid." + boss + "]";
        command("scoreboard players set #linked tm.misc 0");
        command("execute as @e[tag=tm.bid." + boss + "," + selector + "] if score @s tm.boss_uid = " +
            core + " tm.boss_uid run scoreboard players add #linked tm.misc 1");
        helper.assertTrue(command("execute if score #linked tm.misc matches " + expected),
            boss + " missing or incorrectly linked " + selector + ", expected " + expected);
    }

    final java.util.Set<String> checked = new java.util.HashSet<>();

    void checkRig(String boss) {
        var rig = rigs.get(boss);
        check("if entity @e[tag=tm.dp_boss_core,tag=tm.bid." + boss + ",scores={tm.boss_uid=1..}]");
        countLinked(boss, "tag=tm.dp_boss_core", 1);
        countLinked(boss, "type=marker,tag=tm.dp_anchor", 1);
        countLinked(boss, "type=item_display,tag=tm.dp_part", rig.displays());
        countLinked(boss, "type=interaction,tag=tm.dp_hitbox", rig.boxes());
        checked.add(boss);
        System.out.println("OK " + rig);
    }

    void court(String boss) {
        command("kill @e[type=!player,distance=..40]");
        command("place template trip_monogatari:court_" + boss + " ~-23 ~-2 ~-23");
        String guard = "@n[type=marker,tag=tm.v4.guard." + boss + ",distance=..1]";
        String approach = "execute as " + guard + " at @s run function trip_monogatari:structure_boss/approach";
        check("if entity " + guard);
        command("scoreboard players set #attempt tm.misc 0");
        command("tp @a ~ ~ ~");
        command(approach);
        command("tp @a ~5 ~ ~");
        command("setblock ~ ~1 ~ stone");
        command(approach);
        check("if score #attempt tm.misc matches 0");
        command("setblock ~ ~1 ~ air");
        String obstruction = switch (boss) {
            case "grimgar_bugbear" -> "spruce_leaves[persistent=true]";
            case "forsaken" -> "sculk_sensor";
            case "fair_challenger" -> "snow[layers=1]";
            default -> null;
        };
        if (obstruction != null) command("setblock ~ ~ ~ " + obstruction);
        command(approach);
        if (obstruction != null) check("if block ~ ~ ~ " + obstruction);
        check("if score #attempt tm.misc matches 1");
        check("unless entity " + guard);
        check("if entity @e[type=marker,tag=tm.guard_claimed_" + boss + "]");
        checkRig(boss);
        // Re-enter after the core is gone. The active claim must prevent a repeat.
        command("kill @e[tag=tm.dp_boss_core]");
        check("unless entity @e[tag=tm.dp_boss_core,distance=..32]");
        command("summon marker ~ ~ ~ {Tags:[\"tm.v4.guard\",\"tm.v4.guard." + boss + "\"]}");
        command(approach);
        check("if score #attempt tm.misc matches 1");
        command("kill " + guard);
        String claim = "@n[type=marker,tag=tm.guard_claimed_" + boss + ",distance=..1]";
        command("scoreboard players set " + claim + " tm.sa_cd 2");
        String rearm = "execute as " + claim + " at @s run function trip_monogatari:structure_boss/rearm";
        command(rearm);
        check("unless entity " + guard);
        command(rearm);
        check("if entity " + guard);
        check("unless entity " + claim);
    }

    void finish(Scenario scene) {
        boolean success = scene != Scenario.NO_SPAWN && scene != Scenario.WALL && scene != Scenario.AWAY;
        boolean attempted = success || scene == Scenario.NO_SPAWN;
        int attempts = scene == Scenario.SISTERS ? 3 : attempted ? 1 : 0;
        check("if score #attempt tm.misc matches " + attempts);
        if (scene == Scenario.SISTERS) {
            checkRig("witch_kaidaia");
            checkRig("witch_malificaia");
            checkRig("witch_sylvanaia");
        } else if (success) checkRig(scene.site);
        check((success ? "if" : "unless") + " entity @e[tag=tm.dp_boss_core]");
        check("unless entity @e[tag=tm.sa_cast]");
        check("unless entity @e[tag=tm.sa_offering]");
        if (scene == Scenario.SINGLE) {
            check("unless entity @e[tag=first]");
            checkBrackets();
        } else {
            check("if entity @e[tag=first,nbt={PickupDelay:0s,Item:{count:" + (success ? 2 : 3) + "}}]");
        }
        if (scene == Scenario.TWO_STACKS) check("if entity @e[tag=extra,nbt={Item:{count:5}}]");
        if (scene == Scenario.WATER) {
            for (int sign : new int[]{-1, 1}) {
                for (int y = 0; y < 12; y++) {
                    check("if block ~" + (7 * sign) + " ~" + y + " ~" + (16 * sign) +
                        " minecraft:bubble_column[drag=false]");
                }
            }
        }
        System.out.println("OK " + scene.site + " / " + scene);
    }

    // Advance the actual cast functions without waiting for random AI selection.
    // Logical updates run back to back, so this does not measure wall-clock timing.
    static final String V4 = "function trip_monogatari:dp_boss/v4/";

    void move(String row) {
        var fields = row.split(" ");
        String id = fields[0], boss = fields[1], begin = fields[3];
        int mode = Integer.parseInt(fields[2]);
        boolean intro = mode == 0, shogun = boss.equals("master_samurai");
        String core = "@n[tag=tm.dp_boss_core,tag=tm.bid." + boss + "]";
        String caster = "execute as " + core + " at @s run ";
        String tick = caster + V4 + (shogun ? "tick" : "arena/tick");
        command("kill @e[type=!player,distance=..48]");
        command("tp @a ~ ~ ~4");
        command("function trip_monogatari:dp_boss/spawn/" + boss);
        command(caster + "scoreboard players operation #c_uid tm.boss_uid = @s tm.boss_uid");
        command(caster + "tp @s ~ ~ ~ 0 0");
        if (!intro) command(tick);
        command("scoreboard players set #writes tm.misc 0");
        command("scoreboard players set #waves tm.misc 0");
        if (!intro) {
            command("tag @a add tm.v4.target");
            command(caster + V4 + begin);
            command("tag @a remove tm.v4.target");
            check("if score " + core + " v4.mode matches " + mode);
            check("if entity @e[tag=tm.v4.lock]");
        }
        boolean recovered = false, guarded = false;
        int steps = 0;
        while (++steps <= 150) {
            command(tick);
            if (id.equals("ImmortalBurrowAmbush")) {
                if (steps == 10) {
                    check("if entity @n[tag=tm.v4.buried,nbt={Invulnerable:1b}]");
                    check("if entity @n[tag=tm.hitbox_body,nbt={width:0.0f}]");
                }
                if (steps == 14) {
                    check("unless entity @e[tag=tm.v4.buried]");
                    check("if entity @n[tag=tm.hitbox_body,nbt={width:3.2f}]");
                }
            }
            if (id.equals("VoidWormRiftCollapse") && steps == 5)
                check("if entity @n[tag=tm.v4.shard7]");
            if (intro) {
                if (steps == 18) break;
                continue;
            }
            if (shogun && mode == 3 && command("execute if entity @e[tag=tm.v4.guard]")) guarded = true;
            if (command("execute if score " + core + " v4.mode matches " + (shogun ? 5 : 3))) recovered = true;
            if (command("execute if score " + core + " v4.mode matches 0")) break;
        }
        check("unless entity @e[tag=tm.v4.prop]");
        helper.assertTrue(intro || recovered, id + " skipped recovery");
        helper.assertTrue(steps <= 150, id + " did not release");
        if (shogun && mode == 3) helper.assertTrue(guarded, id + " missing parry window");
        if (!intro && !shogun) check("if score #waves tm.misc matches 1..");
        check("if score #writes tm.misc matches 2..");
        check("unless entity @e[tag=tm.v4.lock]");
        check("unless entity @e[tag=tm.v4.winding]");
        check("unless entity @e[tag=tm.v4.focus]");
        check("if score " + core + " v4.mode matches 0");
        System.out.println("OK move " + id + " / " + steps);
    }

    void contact(String row) {
        var fields = row.split(" ");
        String boss = fields[0], key = fields[1], aim = fields[2];
        int impact = Integer.parseInt(fields[3]);
        String core = "@n[tag=tm.dp_boss_core,tag=tm.bid." + boss + "]";
        String cast = "execute as " + core + " rotated 0 0 run " + V4 + "arena/" + boss + "/" + key + "/cast";
        // A blocked rush ends its cast. Probe occlusion and duplicate contacts
        // with the wave alone so these probes cannot advance the caster twice.
        String wave = "execute as " + core + " rotated 0 0 run " + V4 + "arena/" + boss + "/" + key
                + "/at_" + aim + "/wave_" + impact;
        String position = "tp @a ~" + fields[4] + " ~ ~" + fields[5];
        var player = helper.getLevel().players().getFirst();
        command("kill @e[type=!player,distance=..48]");
        command("effect clear @a");
        command("function trip_monogatari:dp_boss/spawn/" + boss);
        command("execute as " + core + " at @s run " + V4 + "arena/tick");
        command("tag " + core + " add tm.v4.casting");
        command("scoreboard players set " + core + " v4.aim " + aim);
        command("scoreboard players set " + core + " v4.hits 0");
        command("scoreboard players set " + core + " v4.time " + (impact - 2));
        player.setHealth(player.getMaxHealth());
        float before = player.getHealth();
        command(position);
        command(cast);
        check("if score " + core + " v4.hits matches 0");
        helper.assertTrue(player.getHealth() == before, "Early damage " + row);
        command("scoreboard players set " + core + " v4.time " + impact);
        command(position);
        if (Math.hypot(Double.parseDouble(fields[4]), Double.parseDouble(fields[5])) > 2.5) {
            command("fill ~-1 ~1 ~-1 ~1 ~1 ~1 stone");
            command("setblock ~ ~1 ~ air");
            command(wave);
            command("fill ~-1 ~1 ~-1 ~1 ~1 ~1 air");
            check("if score " + core + " v4.hits matches 0");
            helper.assertTrue(player.getHealth() == before, "Damage through wall " + row);
        }
        command(position);
        command(cast);
        check("if score " + core + " v4.hits matches 1");
        float after = player.getHealth();
        helper.assertTrue(Math.abs(before - after - Float.parseFloat(fields[6])) < 0.01f,
                "Unexpected health " + row + " " + before + " -> " + after);
        command(position);
        command(wave);
        check("if score " + core + " v4.hits matches 1");
        helper.assertTrue(player.getHealth() == after, "Duplicate damage " + row);
        check("unless entity @a[tag=tm.v4.pending]");
        command(V4 + "clear with storage trip_monogatari:v4");
        command("kill @e[type=!player,distance=..48]");
        command("effect clear @a");
        System.out.println("CONTACT " + row + " damage=" + (before - after));
    }

    void shogun(String move, double lane, int impact, int damage, boolean wall) {
        boolean broken = move.equals("break");
        if (broken) move = "guard";
        String core = "@n[tag=tm.dp_boss_core,tag=tm.bid.master_samurai]";
        String caster = "execute as " + core + " at @s run ";
        String test = (broken ? "broken guard" : move) + " lane=" + lane + " wall=" + wall;
        var player = helper.getLevel().players().getFirst();
        command("kill @e[type=!player,distance=..48]");
        command("effect clear @a");
        command("tp @a ~" + lane + " ~ ~5");
        command("function trip_monogatari:dp_boss/spawn/master_samurai");
        command(caster + "tp @s ~ ~ ~ 0 0");
        command(caster + V4 + "tick");
        command(caster + V4 + "begin/" + move);
        if (wall) command("fill ~-1 ~ ~3 ~1 ~2 ~3 stone");
        player.setHealth(player.getMaxHealth());
        float before = player.getHealth();
        for (int frame = 0; frame <= 62; frame++) {
            if (broken && frame == 22) {
                // Simulate only the notification from the Paper listener.
                command(caster + "tag @s remove tm.v4.guard");
                command(caster + "tag @s add tm.v4.broken");
            }
            command(caster + V4 + "tick");
            if (wall && move.equals("storm")) {
                // The wall first intersects the central blades on frame 30.
                if (frame == 30 && lane < 0) command("fill ~-1 ~ ~3 ~1 ~2 ~3 air");
                if (frame == 32 || frame == 40) {
                    command("execute store result score #z tm.misc run data get entity "
                            + "@n[tag=tm.v4.sword_01] transformation.translation[2] 100");
                    check("if score #z tm.misc matches 200");
                }
            }
            if (move.equals("guard")) {
                boolean guarding = command("execute as " + core + " if entity @s[tag=tm.v4.guard]");
                helper.assertTrue(guarding == (frame >= 16 && frame < (broken ? 22 : 40)), "Guard window at " + frame);
            }
            int expected = frame >= impact ? damage : 0;
            helper.assertTrue(before - player.getHealth() == expected,
                    test + " frame=" + frame + " damage=" + (before - player.getHealth()) + " expected=" + expected);
            check("if score " + core + " v4.hits matches " + (expected > 0 ? 1 : 0));
            if (command("execute if score " + core + " v4.mode matches 5")) break;
        }
        check("if score " + core + " v4.mode matches 5");
        if (move.equals("guard")) check("if score " + core + " v4.wait matches " + (broken ? 40 : 20));
        helper.assertTrue(before - player.getHealth() == damage, "Missed " + test);
        if (wall) command("fill ~-1 ~ ~3 ~1 ~2 ~3 air");
        command("kill @e[type=!player,distance=..48]");
        command("effect clear @a");
        System.out.println("OK Shogun " + test + " damage=" + damage);
    }

    void party() {
        var level = helper.getLevel();
        var first = level.players().getFirst();
        first.addTag("nearby");
        var partner = new ServerPlayer(level.getServer(), level,
            new com.mojang.authlib.GameProfile(java.util.UUID.randomUUID(), "raid-partner"),
            net.minecraft.server.level.ClientInformation.createDefault());
        var link = new Connection(PacketFlow.SERVERBOUND);
        new EmbeddedChannel(link);
        level.getServer().getPlayerList().placeNewPlayer(link, partner,
            CommonListenerCookie.createInitial(partner.getGameProfile(), false));
        partner.setGameMode(GameType.SURVIVAL);
        command("tp @a[tag=nearby] ~ ~ ~2");
        command("tp raid-partner ~4 ~ ~");
        String core = "@n[tag=tm.dp_boss_core]";
        String caster = "execute as " + core + " at @s run ";
        for (String boss : new String[]{"mimic", "master_samurai", "forsaken", "mega_knight"}) {
            command("kill @e[type=!player,distance=..48]");
            command("function trip_monogatari:dp_boss/spawn/" + boss);
            String path = boss.equals("master_samurai") ? "" : "arena/";
            String tick = caster + V4 + path + "tick";
            command(tick);
            command("scoreboard players set " + core + " tm.boss_pct 100");
            if (boss.equals("forsaken")) first.setPose(Pose.CROUCHING);
            if (boss.equals("mega_knight")) {
                command("fill ~-5 ~3 ~-5 ~5 ~3 ~5 stone");
                command("scoreboard players set " + core + " v4.prev 4");
            }
            for (int attempt = 0; attempt < 3; attempt++) {
                if (attempt == 2) command("fill ~1 ~ ~-1 ~1 ~2 ~1 stone");
                for (String timer : new String[]{"cd", "first", "second"})
                    command("scoreboard players set " + core + " v4." + timer + " 0");
                command(tick);
                boolean quiet = boss.equals("forsaken");
                if (attempt == 2 && quiet) {
                    check("if score " + core + " v4.mode matches 0");
                } else {
                    String chosen = quiet || attempt == 1 ? "raid-partner" : "@a[tag=nearby,limit=1]";
                    check("if score " + core + " v4.last = " + chosen + " v4.last");
                    check("unless score " + core + " v4.mode matches 0");
                    if (boss.equals("mega_knight")) check("if score " + core + " v4.mode matches 4");
                }
                check("unless entity @a[tag=tm.v4.again]");
                check("unless entity @a[tag=tm.v4.target]");
                check("unless entity @e[tag=tm.v4.grounded]");
                command(caster + V4 + path + "release");
            }
            command("fill ~1 ~ ~-1 ~1 ~2 ~1 air");
            command("fill ~-5 ~3 ~-5 ~5 ~3 ~5 air");
            first.setPose(Pose.STANDING);
            System.out.println("OK party " + boss);
        }
    }

    void setupMoves() {
        command("kill @e[type=!player,distance=..48]");
        command("fill ~-16 ~-1 ~-16 ~16 ~-1 ~16 stone");
        command("fill ~-16 ~ ~-16 ~16 ~14 ~16 air");
        command("effect give @a minecraft:resistance infinite 10 true");
        for (String name : new String[]{"v4.mode", "v4.last", "tm.boss_pct", "v4.time", "v4.cd", "v4.ult", "v4.prev", "v4.wait",
                "v4.hits", "v4.first", "v4.second", "v4.aim", "tm.boss_moving", "tm.plague", "tm.plague_exp"}) {
            command("scoreboard objectives add " + name + " dummy");
        }
    }

    void clickNodes(ServerPlayer player, int... indices) {
        for (int index : indices) {
            String target = "@n[type=interaction,tag=tm.tr_idx_" + index + ",distance=..96]";
            check("if entity " + target);
            command("tp @a " + target);
            var node = helper.getLevel().getEntitiesOfClass(net.minecraft.world.entity.Interaction.class,
                player.getBoundingBox().inflate(0.1)).stream()
                .filter(n -> n.position().distanceToSqr(player.position()) < 0.01).findFirst().orElseThrow();
            node.interact(player, net.minecraft.world.InteractionHand.MAIN_HAND, Vec3.ZERO);
            net.minecraft.advancements.triggers.CriteriaTriggers.PLAYER_INTERACTED_WITH_ENTITY.trigger(
                player, net.minecraft.world.item.ItemStack.EMPTY, node);
            check("unless entity @a[advancements={trip_monogatari:event/spirit_interact_npc=true}]");
            check("unless entity @e[type=interaction,tag=tm.tr_v3,distance=..96,nbt={interaction:{}}]");
            check("if score #nid tm.sr_node_id matches " + index);
        }
    }

    void checkJournal(String as) {
        command("scoreboard objectives add tm.eyes_count dummy");
        command("scoreboard objectives add tm.got_sh_map dummy");
        command("scoreboard players set @p tm.skill_pts_earned 1");
        command("scoreboard players set @p tm.skill_pts 1");
        String map = as + "end_remastered/claim_map_cmd";
        String twelve = "entity @p[advancements={trip_monogatari:end_remastered/all_12_eyes=true}]";
        int eyes = 0;
        for (String key : journal) {
            if (!key.startsWith("end_remastered/") || !key.endsWith("_eye")) continue;
            command("scoreboard objectives add tm.eye_" + key.substring(key.indexOf('/')+1) + " dummy");
            if (++eyes == 6) command("give @p stone 2304");
            command("advancement grant @p only trip_monogatari:" + key);
            check("if score @p tm.eyes_count matches " + eyes);
            if (eyes == 6) {
                check("unless score @p tm.got_sh_map matches 1");
                command("clear @p stone");
                command(map);
                command(map);
                check("if score @p tm.got_sh_map matches 1");
                command("execute store result score #maps tm.misc run clear @p map 0");
                check("if score #maps tm.misc matches 1");
            }
            check((eyes < 12 ? "unless " : "if ") + twelve);
        }
        helper.assertTrue(eyes == 16, "Missing eye criteria");
        for (String key : journal) {
            String grant = "advancement grant @p only trip_monogatari:" + key;
            command(grant);
            check("if entity @p[advancements={trip_monogatari:" + key + "=true}]");
            helper.assertTrue(!command(grant), "Duplicate advancement " + key);
            if (key.startsWith("boss_hunter/")) {
                command(as + "classes/check_milestones");
                command(as + "classes/check_milestones");
                check("unless score @p tm.skill_pts_earned matches 16..");
            }
        }
        check("if score @p tm.skill_pts_earned matches 15");
        check("if score @p tm.skill_pts matches 15");
        command("clear @p map");
        System.out.println("OK journal: 92 grants and repeats, 16 eyes, map retry, 15 SP");
    }

    void checkElements(ServerPlayer player, String as) {
        String ritual = as + "spirit_realm/ritual/";
        command("scoreboard objectives add tm.elem_id dummy");
        command(as + "ability/init");
        command("scoreboard objectives add tm.temp dummy");
        command("scoreboard objectives add tm.thirst dummy");
        command("scoreboard objectives add tm.hud_alert_cd dummy");
        String[] names = {"fire", "water", "air", "earth"};
        String[] souls = {"flame", "tide", "gale", "stone"};
        int[][] cooldowns = {{120, 280, 440}, {200, 400, 360}, {360, 240, 280}, {400, 320, 200}};
        for (int i = 0; i < names.length; i++) {
            // Isolate each binding like a fresh character with the matching trial complete.
            command("scoreboard players set @p tm.elem_id 0");
            for (int slot = 1; slot <= 3; slot++) {
                command("data remove storage trip_monogatari:skill_hud s" + slot);
                command("scoreboard players set @p tm.cd_b" + slot + " 0");
            }
            for (String element : names) command("scoreboard players set @p tm.elem_" + element + "_state 0");
            command("scoreboard players set @p tm.elem_" + names[i] + "_state 5");
            command("scoreboard players set #hud tm.misc 0");
            command(as + "survival/hud/render_actionbar");
            check("if score #hud tm.misc matches 5");
            command("scoreboard players set @p tm.elem_" + names[i] + "_state 7");
            command("scoreboard players reset @p tm.skill_slot");
            command("scoreboard players set @p tm.hud_alert_cd 0");
            System.out.println("Testing HUD for " + names[i]);
            command(as + "survival/hud/render_actionbar");
            check("if score #hud tm.misc matches 7");
            check("unless data storage trip_monogatari:skill_hud s1");
            command("scoreboard players set @p tm.hud_mode 2");
            command("scoreboard players set #hud tm.misc 0");
            command(as + "survival/hud/render_actionbar");
            check("if score #hud tm.misc matches 0");
            command("scoreboard players set @p tm.hud_mode 0");
            command("tp @a ~ ~ ~ 0 0");
            command("setblock ~ ~-1 ~ stone");
            command(ritual + "spawn_pedestal_" + names[i]);
            String soul = "loot replace entity @p weapon.mainhand loot trip_monogatari:item/spirit/spirit_soul_" + souls[i];
            command(soul);
            command(ritual + "on_interact_pedestal");
            check("if score @p tm.sr_ritual_t matches 6");
            command("item replace entity @p weapon.mainhand with air");
            for (int t = 0; t < 6; t++) command(ritual + "tick_1s");
            check("if score @p tm.elem_id matches 0");
            command(soul);
            command("give @p stone 2240");
            command(ritual + "on_interact_pedestal");
            for (int t = 0; t < 6; t++) command(ritual + "tick_1s");
            // Full inventory must not block a binding that grants no items.
            command("clear @p stone");
            check("if score @p tm.elem_id matches " + (i+1));
            check("if score @p tm.skill_slot matches 1");
            for (int slot = 1; slot <= 3; slot++) {
                char glyph = (char)((slot == 1 ? 0xE420 : 0xE410) + 3*i + slot-1);
                check("if data storage trip_monogatari:skill_hud {s" + slot + ":\"" + glyph + "\"}");
            }
            check("unless items entity @p container.* flint");
            check("unless items entity @p container.* carrot_on_a_stick");
            command("loot give @p loot trip_monogatari:item/bending/fire_1");
            command("give @p carrot_on_a_stick");
            command(as + "ability/migrate_items");
            command("execute store result score #kept tm.misc run clear @p carrot_on_a_stick");
            check("if score #kept tm.misc matches 1");
            for (int slot = 1; slot <= 3; slot++) {
                String cd = "tm.cd_b" + slot;
                command("scoreboard players set @p " + cd + " 0");
                command("scoreboard players set @p tm.b_fired_t 0");
                command("scoreboard players set @p tm_skill_cfg " + (10 + slot));
                boolean breath = i == 0 && slot == 3;
                if (i == 1) command("setblock ~ ~ ~ water");
                player.setPose(Pose.CROUCHING);
                var press = new Input(false, false, slot == 2, slot == 3, false, true, false);
                player.setLastClientInput(press);
                command(as + "ability/input");
                command(as + "ability/input");
                check("if score @p " + cd + " matches 0");
                check("if score @p tm.tap_time matches 10");
                player.setLastClientInput(Input.EMPTY);
                command(as + "ability/input");
                player.setLastClientInput(press);
                command(as + "ability/input");
                check("if score @p tm.skill_slot matches " + slot);
                player.setLastClientInput(Input.EMPTY);
                command(as + "ability/input");
                if (breath) {
                    check("if score @p tm.b_charge matches 20");
                    for (int t = 0; t < 20; t++) command(as + "ability/fire/dragons_breath_tick");
                }
                player.setPose(Pose.STANDING);
                check("if score @p " + cd + " matches " + cooldowns[i][slot-1]);
                command("scoreboard players set @p tm.b_fired_t 0");
                command("scoreboard players set #cd_ok tm.b_ok 1");
                command(as + "ability/skill_cfg_trigger");
                check("if score #cd_ok tm.b_ok matches 0");
            }
            if (i == 3) {
                check("if entity @e[type=block_display,tag=tm.temp_vfx,distance=..12]");
                command("scoreboard players set @e[tag=tm.temp_vfx] tm.temp_ttl 1");
                command("scoreboard players set @e[tag=tm.temp_block] tm.temp_ttl 1");
                command("function trip_monogatari:ability/tick_1t");
                check("unless entity @e[tag=tm.temp_vfx]");
                check("unless entity @e[tag=tm.temp_block]");
            }
            if (i == 1) command("setblock ~ ~ ~ air");
            command("clear @p carrot_on_a_stick");
            command("kill @e[tag=tm.spirit_pedestal]");
            command("kill @e[tag=tm.spirit_vis]");
            command("kill @e[tag=tm.bending_proj]");
            command("effect clear @a");
        }
        command("tp @a ~ ~ ~");
        System.out.println("OK HUD preview, hidden mode, 12 glyphs, 4 interrupted and completed bindings, 12 casts and cooldowns");
    }

    void progression(ServerPlayer player) {
        command("tp @a ~ ~ ~");
        command("scoreboard objectives add tm.pid dummy");
        command("scoreboard objectives add tm.cfg dummy");
        command("function trip_monogatari:classes/init");
        command("function trip_monogatari:spirit_realm/init");
        String as = "execute as @a at @s run function trip_monogatari:";
        command("scoreboard objectives add tm.lineage dummy");
        command("scoreboard objectives add tm_lineage trigger");
        for (int choice : new int[]{3, 8}) {
            command("scoreboard players set @a tm_lineage " + choice);
            command(as + "guide/lineage");
            check("if score @p tm.lineage matches 3");
            check("if score @p tm_lineage matches 0");
        }
        command("execute positioned ~8 ~ ~ run function trip_monogatari:spirit_realm/cartographer/spawn");
        check("if entity @e[type=villager,tag=tm.cart_body]");
        check("if entity @e[type=interaction,tag=tm.spirit_cartographer_interact]");
        check("unless entity @e[type=item_display,tag=tm.spirit_cartographer_vis]");
        command("kill @e[tag=tm.cart_body]");
        command("kill @e[tag=tm.spirit_cartographer_interact]");
        String trial = as + "spirit_realm/";
        String air = trial + "air/gale_sentinel/";
        String water = trial + "water/tideborn_warden/";
        String earth = trial + "earth/rootwarden/";
        command(air + "trial_start");
        check("unless score @p tm.sr_trial_stage matches 1..5");
        command("summon marker ~2 ~ ~3 {Tags:['tm.court.fire','tm.court.water','tm.court.air','tm.court.earth']}");
        command(air + "trial_start");
        check("if score @p tm.sr_trial_stage matches 1");
        check("if score @n[type=interaction,tag=tm.tr_idx_3] tm.pid = @p tm.pid");
        clickNodes(player, 1, 3, 2);
        check("unless score @p tm.trial_fails matches 1..");
        check("if score @p tm.cp_air matches 1");
        command(water + "trial_start");
        check("if score @p tm.sr_trial_stage matches 1");
        command(air + "trial_start");
        check("if score @p tm.sr_trial_stage matches 2");
        clickNodes(player, 1, 2, 3, 4);
        check("if score @p tm.sr_trial_stage matches 3");
        clickNodes(player, 1, 1, 2, 2, 3, 3);
        check("if score @p tm.sr_trial_stage matches 4");
        clickNodes(player, 1, 1, 2);
        check("if score @p tm.elem_air_state matches 5");
        command("tp @a ~ ~ ~");
        command(water + "trial_start");
        clickNodes(player, 1, 2, 3);
        clickNodes(player, 1, 1, 2, 2, 3, 3, 4, 4);
        check("if score @p tm.sr_trial_stage matches 3");
        clickNodes(player, 1, 2, 3, 4);
        check("if score @p tm.sr_trial_stage matches 4");
        for (int i = 0; i < 10; i++) {
            clickNodes(player, 2);
            command(water + "stage_d_tick");
        }
        check("if score @p tm.sr_trial_stage matches 5");
        for (int i = 1; i <= 3; i++) {
            for (int t = 0; t < 4; t++) command(water + "stage_e_tick");
            clickNodes(player, 1);
            if (i < 3) check("if score @p tm.sr_trial_prog matches " + i);
        }
        check("if score @p tm.elem_water_state matches 5");
        check("unless entity @a[tag=tm.spirit_soul_granted.WATER]");
        command("tp @a ~ ~ ~");
        command(earth + "trial_start");
        clickNodes(player, 1, 2, 3, 4);
        clickNodes(player, 1, 2, 3, 4, 5, 6);
        check("if score @p tm.sr_trial_stage matches 3");
        clickNodes(player, 1, 5, 1, 5, 2, 5, 3, 5, 4);
        check("if score @p tm.sr_trial_stage matches 4");
        for (int i : new int[]{2, 1, 2}) {
            command("scoreboard players set @a tm.trial_phase 4");
            command(earth + "stage_d_tick");
            check("if score @p tm.trial_sub matches " + i);
        }
        check("if score @p tm.trial_bal matches 3");
        for (int i : new int[]{2, 1, 2}) {
            clickNodes(player, i);
            for (int t = 0; t < 6; t++) command(earth + "stage_d_tick");
        }
        clickNodes(player, 1, 2);
        check("if score @p tm.elem_earth_state matches 5");
        command("tp @a ~ ~ ~");
        String fire = trial + "fire/ignis_warden/";
        command(fire + "trial_start");
        clickNodes(player, 3, 1, 2, 3, 1, 2, 3);
        check("if score @p tm.sr_trial_stage matches 4");
        for (int i = 0; i < 12; i++) {
            clickNodes(player, 2);
            command(fire + "stage_d_tick");
        }
        clickNodes(player, 1, 2, 3);
        check("if score @p tm.elem_fire_state matches 5");
        check("unless entity @e[tag=tm.trial_ent,distance=..96]");
        command("tp @a ~ ~ ~");
        command("effect clear @a");
        command("give @p stone 2304");
        command(trial + "trials/reward_air");
        check("if score @p tm.elem_air_state matches 5");
        check("unless entity @a[tag=tm.spirit_soul_granted.AIR]");
        command("clear @a stone");
        int souls = 0;
        for (String element : new String[]{"air", "earth", "fire", "water"}) {
            command(trial + "trials/reward_" + element);
            command(trial + "trials/reward_" + element);
            check("if score @p tm.elem_" + element + "_state matches 7");
            check("if entity @p[tag=tm.spirit_soul_granted." + element.toUpperCase(java.util.Locale.ROOT) + "]");
            command("execute store result score #count tm.misc run clear @p flint 0");
            check("if score #count tm.misc matches " + (++souls));
        }
        command("clear @a flint");
        checkElements(player, as);
        checkJournal(as);
        String award = "execute as " + player.getUUID() + " run function trip_monogatari:boss_system/party/";
        int before = player.totalExperience;
        command(award + "full");
        helper.assertTrue(player.totalExperience == before + 300, "Full party EXP");
        command(award + "half");
        helper.assertTrue(player.totalExperience == before + 450, "Half party EXP");
        command(award + "quarter");
        helper.assertTrue(player.totalExperience == before + 525, "Quarter party EXP");
        // GameTest mocks retain their constructor mode even after /gamemode.
        var spectator = (ServerPlayer)helper.makeMockServerPlayer(GameType.SPECTATOR);
        var server = helper.getLevel().getServer();
        var source = server.createCommandSourceStack().withEntity(spectator).withSuppressedOutput();
        var seen = new boolean[1];
        server.getCommands().performPrefixedCommand(source.withCallback((ok, result) -> seen[0] = ok),
            "execute if entity @s[gamemode=spectator]");
        helper.assertTrue(seen[0], "Spectator fixture");
        server.getCommands().performPrefixedCommand(source, "function trip_monogatari:boss_system/party/full");
        helper.assertTrue(spectator.totalExperience == 0, "Spectator received party EXP");
        System.out.println("OK party EXP 300/150/75 and spectator exclusion");
        String cls = as + "classes/";
        for (int branch = 0; branch < 15; branch++) {
            command("scoreboard players set @a tm.skill_pts_earned 15");
            command("scoreboard players set @a tm.skill_pts 15");
            int select = 11 + branch / 3, first = 101 + branch * 3, top = 146 + branch;
            for (int code : new int[]{select, top, first, first+1, first+2, top, top}) {
                command("scoreboard players set @a tm_class " + code);
                command(cls + "handle_trigger");
            }
            check("if score @p tm.skill_pts_spent matches 9");
            check("if score @p tm.skill_pts matches 6");
            // Give excess points to isolate the one-specialization rule from the cap.
            int sibling = (branch / 3) * 3 + (branch + 1) % 3;
            command("scoreboard players set @a tm.skill_pts 9");
            for (int code : new int[]{101 + sibling*3, 102 + sibling*3, 103 + sibling*3, 146 + sibling}) {
                command("scoreboard players set @a tm_class " + code);
                command(cls + "handle_trigger");
            }
            check("if score @p tm.skill_pts_spent matches 15");
            if (branch == 0) check("if entity @p[advancements={trip_monogatari:profession/war_sa_4=true}]");
            command(cls + "respec");
            check("unless entity @p[advancements={trip_monogatari:profession/war_sa_4=true}]");
            check("if score @p tm.skill_pts matches 15");
            check("if score @p tm.skill_pts_spent matches 0");
        }
        System.out.println("OK progression: 20 trial stages, checkpoints, 4 one-time souls and 15 specializations");
    }

    void run() {
        // The stock in-level helper hardcodes creative mode in 26.3. Use the
        // Survival mock with the same in-memory GameTest transport instead.
        var player = (ServerPlayer)helper.makeMockServerPlayer(GameType.SURVIVAL);
        var link = new Connection(PacketFlow.SERVERBOUND);
        new EmbeddedChannel(link);
        helper.getLevel().getServer().getPlayerList().placeNewPlayer(link, player,
            CommonListenerCookie.createInitial(player.getGameProfile(), false));
        for (String name : new String[]{"tm.misc", "tm.clock", "tm.sa_cd", "tm.boss_uid",
                "tm.boss_ai_cd", "tm.boss_state", "tm.boss_anim", "tm.boss_cast"}) {
            command("scoreboard objectives add " + name + " dummy");
        }
        // A missing core, a different kill, an admin cleanup and duplicate dispatches.
        command("summon marker ~ ~ ~ {Tags:['tm.dp_anchor','tm.bid.mimic','audit']}");
        String dispatch = "execute as @n[tag=audit] run function trip_monogatari:dp_boss/death_dispatch";
        command("scoreboard players set #loot tm.misc 0");
        command("scoreboard players set @n[tag=audit] tm.boss_uid 831");
        command("scoreboard players set #won.832 tm.boss_uid 1");
        command(dispatch);
        check("if score #loot tm.misc matches 0");
        command("scoreboard players set #won.831 tm.boss_uid 1");
        command("tag @n[tag=audit] add tm.dp_despawning");
        command(dispatch);
        check("if score #loot tm.misc matches 0");
        command("tag @n[tag=audit] remove tm.dp_despawning");
        command(dispatch);
        command(dispatch);
        check("if score #loot tm.misc matches 1");
        check("if score #won.832 tm.boss_uid matches 1");
        command("kill @e[tag=audit]");
        System.out.println("OK single-use boss kill receipt");
        // Forsaken must ignore crouching players but still hear standing ones.
        player.setPose(Pose.CROUCHING);
        check("if entity @a[predicate=trip_monogatari:v4_quiet]");
        player.setPose(Pose.STANDING);
        check("unless entity @a[predicate=trip_monogatari:v4_quiet]");
        // Vanilla place checks the unrotated extent from each rotated origin.
        command("forceload add ~-32 ~-32 ~56 ~76");
        helper.runAtTickTime(10, () -> progression(player));
        for (var scene : Scenario.values()) {
            int base = 12 + 64 * scene.ordinal();
            helper.runAtTickTime(base, () -> start(scene));
            for (int t = 1; t <= 60; t++) {
                int tick = t;
                helper.runAtTickTime(base + t, () -> {
                    if (tick == 30 && scene == Scenario.WALL) command("setblock ~ ~1 ~ stone");
                    if (tick == 30 && scene == Scenario.AWAY) command("tp @a ~40 ~ ~");
                    command(TICK);
                    if (tick == 59) {
                        check("if score #attempt tm.misc matches 0");
                        check("if entity @e[tag=tm.sa_cast]");
                    }
                });
            }
            helper.runAtTickTime(base + 61, () -> finish(scene));
        }
        int end = 11 + 64 * Scenario.values().length;
        helper.runAtTickTime(end, () -> rotatedArena("clockwise_90", 23, -25, 0, 26));
        helper.runAtTickTime(end + 2, () -> rotatedArena("180", 25, 23, -26, 0));
        helper.runAtTickTime(end + 4, () -> rotatedArena("counterclockwise_90", -23, 25, 0, -26));
        int t = end + 6;
        for (var rig : rigs.values()) {
            if (!rig.guardian()) continue;
            helper.runAtTickTime(t, () -> court(rig.name()));
            t += 3;
        }
        helper.runAtTickTime(t++, this::setupMoves);
        for (var row : moves) {
            helper.runAtTickTime(t, () -> move(row));
            t += 2;
        }
        helper.runAtTickTime(t, () -> {
            command("kill @e[type=!player,distance=..48]");
            command("effect clear @a");
            command("attribute @a[limit=1] minecraft:max_health base set 200");
        });
        t += 22;
        for (int side : new int[]{-1, 1}) {
            helper.runAtTickTime(t, () -> shogun("storm", side * 0.75, 32, 28, false));
            helper.runAtTickTime(t + 22, () -> shogun("storm", side * 5.25, 35, 28, false));
            helper.runAtTickTime(t + 44, () -> shogun("storm", side * 6.75, 37, 28, false));
            helper.runAtTickTime(t + 66, () -> shogun("storm", side * 3, 0, 0, false));
            t += 88;
        }
        helper.runAtTickTime(t, () -> shogun("guard", 0, 0, 0, false));
        helper.runAtTickTime(t + 22, () -> shogun("dash", 0, 20, 20, false));
        helper.runAtTickTime(t + 44, () -> shogun("dash", 0, 0, 0, true));
        helper.runAtTickTime(t + 66, () -> shogun("storm", 5.25, 35, 28, true));
        helper.runAtTickTime(t + 88, () -> shogun("storm", 0.75, 0, 0, true));
        helper.runAtTickTime(t + 110, () -> shogun("storm", -0.75, 52, 28, true));
        helper.runAtTickTime(t + 132, () -> shogun("break", 0, 0, 0, false));
        // The center lies between both sword lanes. The finishing cut sweeps it.
        helper.runAtTickTime(t + 154, () -> shogun("storm", 0, 52, 28, false));
        t += 176;
        for (var row : contacts) {
            helper.runAtTickTime(t, () -> contact(row));
            // Leave a full damage cooldown between independent contacts.
            t += 22;
        }
        helper.runAtTickTime(t, () -> {
            party();
            helper.assertTrue(checked.equals(rigs.keySet()), "Not all 22 rigs were verified");
            helper.succeed();
        });
    }

    static java.util.List<String> moves, contacts, journal;

    public static void main(String[] args) throws Exception {
        journal = java.nio.file.Files.readAllLines(java.nio.file.Path.of("journal.txt"));
        contacts = java.nio.file.Files.readAllLines(java.nio.file.Path.of("contacts.txt"));
        moves = java.nio.file.Files.readAllLines(java.nio.file.Path.of("moves.txt"));
        for (var row : java.nio.file.Files.readAllLines(java.nio.file.Path.of("rigs.txt"))) {
            String[] fields = row.split(" ");
            rigs.put(fields[0], new Rig(fields[0], Integer.parseInt(fields[1]),
                Integer.parseInt(fields[2]), fields[3].equals("1")));
        }
        TestFunctionLoader.registerLoader(register -> register.accept(
            ResourceKey.create(Registries.TEST_FUNCTION, Identifier.parse("v4:rituals")),
            helper -> new CheckV4Rituals(helper).run()));
        // GameTest replaces its universe on startup. Use a fresh directory
        // even if the source is launched outside the Python wrapper.
        var world = java.nio.file.Files.createTempDirectory(java.nio.file.Path.of("."), "ritual-");
        net.minecraft.gametest.Main.main(new String[]{"--universe", world.toString(),
            "--packs", "packs", "--tests", "v4:rituals", "--report", "report.xml"});
    }
}
