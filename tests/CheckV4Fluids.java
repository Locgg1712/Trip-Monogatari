import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.Registries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.TestFunctionLoader;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.phys.Vec3;

/** Fluid ticks around the actual packed templates, on an isolated GameTest level. */
class CheckV4Fluids {
    record Probe(BlockPos source, BlockPos inside, Block fluid) {}
    final GameTestHelper test;
    final ServerLevel level;
    final BlockPos origin;
    final List<Probe> probes = new ArrayList<>();
    final List<Probe> controls = new ArrayList<>();

    CheckV4Fluids(GameTestHelper test) {
        this.test = test;
        level = test.getLevel();
        origin = test.absolutePos(new BlockPos(0, 12, 0));
    }

    void command(BlockPos center, String line) {
        var server = level.getServer();
        var source = server.createCommandSourceStack().withPosition(Vec3.atBottomCenterOf(center));
        server.getCommands().performPrefixedCommand(source, line);
    }

    void set(BlockPos p, Block block) {
        level.setBlockAndUpdate(p, block.defaultBlockState());
    }

    void pocket(BlockPos inside, Direction outward, Block fluid, boolean control) {
        // Seal the other five faces so a leak can only occur at the test face.
        BlockPos source = inside.relative(outward);
        for (Direction dir : Direction.values()) {
            if (dir != outward.getOpposite()) set(source.relative(dir), Blocks.STONE);
        }
        if (control) {
            for (Direction dir : Direction.values()) {
                if (dir != outward) set(inside.relative(dir), Blocks.STONE);
            }
            set(inside, Blocks.AIR);
        }
        set(source, fluid);
        (control ? controls : probes).add(new Probe(source, inside, fluid));
    }

    void court(String name, BlockPos floor, int rim) {
        command(floor, "place template trip_monogatari:court_" + name + " ~-23 ~-1 ~-23");
        test.assertTrue(!level.getBlockState(floor).isAir(), name + " missing floor");
        for (var dir : Direction.Plane.HORIZONTAL) {
            Block fluid = dir.getAxisDirection() == Direction.AxisDirection.POSITIVE ? Blocks.WATER : Blocks.LAVA;
            var edge = floor.relative(dir, rim);
            // Test over the gate, on a straight side, at a bevel and on the roof.
            pocket(edge.above(12), dir, fluid, false);
            pocket(edge.relative(dir.getClockWise(), 8).above(9), dir, fluid, false);
            pocket(floor.relative(dir, rim - 3).relative(dir.getClockWise(), rim - 3).above(9), dir, fluid, false);
            pocket(floor.relative(dir, 6).above(16), Direction.UP, fluid, false);
            pocket(floor.relative(dir, 10).above(20), dir, fluid, true);
        }
    }

    void verifyGates(BlockPos floor, int rim) {
        for (var dir : Direction.Plane.HORIZONTAL) {
            for (int lane = -2; lane <= 2; lane++) {
                for (int y = 1; y <= 6; y++) {
                    var p = floor.relative(dir, rim).relative(dir.getClockWise(), lane).above(y);
                    test.assertTrue(level.getBlockState(p).isAir(), "Gate obstructed at " + p);
                }
            }
        }
    }

    void verify() {
        for (var probe : controls) {
            test.assertTrue(level.getBlockState(probe.inside()).is(probe.fluid()), "No control flow " + probe);
        }
        test.assertTrue(probes.size() == 48 && controls.size() == 12, "Incomplete probe set");
        int leaks = 0;
        for (var probe : probes) {
            test.assertTrue(level.getBlockState(probe.source()).is(probe.fluid()), "Lost source " + probe);
            if (!level.getFluidState(probe.inside()).isEmpty()) leaks++;
        }
        System.out.println("Wet test faces: " + leaks + "/" + probes.size() + ", controls: " + controls.size());
        test.assertTrue(leaks == 0, "Water or lava entered " + leaks + " test faces");
        verifyGates(origin, 21);
        verifyGates(origin.above(25), 22);
        verifyGates(origin.above(50), 22);
        verifyGates(origin.above(100), 23);
        verifyGates(origin.above(140), 23);
    }

    void shallowFlow(int stage) {
        probeSill(stage, origin, 21, Blocks.CUT_COPPER.waxed().unaffected());
        probeSill(stage, origin.above(25), 22, Blocks.POLISHED_DEEPSLATE);
        probeSill(stage, origin.above(50), 22, Blocks.POLISHED_BLACKSTONE_BRICKS);
        probeSill(stage, origin.above(100), 23, Blocks.WARPED_PLANKS);
        probeSill(stage, origin.above(140), 23, Blocks.POLISHED_BLACKSTONE_BRICKS);
    }

    void probeSill(int stage, BlockPos floor, int rim, Block material) {
        // One source beside each sill, with a dry control behind it. Remove a
        // single sill block after the first check to verify active fluid ticks.
        for (var dir : Direction.Plane.HORIZONTAL) {
            Block fluid = dir.getAxisDirection() == Direction.AxisDirection.POSITIVE ? Blocks.WATER : Blocks.LAVA;
            var source = floor.above().relative(dir, rim);
            var sill = source.relative(dir.getOpposite());
            if (stage == 0) {
                test.assertTrue(level.getBlockState(sill).is(material),
                    "Missing sill " + sill);
                set(source.relative(dir), Blocks.STONE);
                // Keep the breach as the only outlet for the control source.
                set(source.below(), Blocks.STONE);
                set(source.relative(dir.getClockWise()), Blocks.STONE);
                set(source.relative(dir.getCounterClockWise()), Blocks.STONE);
                set(source, fluid);
                continue;
            }
            test.assertTrue(level.getBlockState(source).is(fluid), "Missing source " + source);
            if (stage == 1) {
                for (int lane = -2; lane <= 2; lane++) {
                    var inside = sill.relative(dir.getOpposite()).relative(dir.getClockWise(), lane);
                    test.assertTrue(level.getBlockState(inside).isAir(), "Wet or obstructed landing " + inside);
                }
                set(sill, Blocks.AIR);
            } else {
                test.assertTrue(level.getBlockState(sill).is(fluid), "No flow through breach " + sill);
            }
        }
    }

    final List<ItemEntity> relics = new ArrayList<>();
    BlockPos temple() {
        return origin.above(75);
    }

    void dropRelic(int sign) {
        var cell = temple().offset(7 * sign, 2, 16 * sign);
        var pos = Vec3.atCenterOf(cell);
        Block medium = sign == 0 ? Blocks.WATER : Blocks.BUBBLE_COLUMN;
        test.assertTrue(level.getBlockState(cell).is(medium), "Wrong water block at " + cell);
        var item = new ItemEntity(level, pos.x, pos.y, pos.z, new ItemStack(Items.FLINT), 0, 0, 0);
        test.assertTrue(level.addFreshEntity(item), "Cannot drop flint");
        relics.add(item);
        // Exercise Vanilla's contact handling, without simulating a client trajectory.
        var player = test.makeMockPlayer(GameType.SURVIVAL);
        player.setPos(pos);
        player.setDeltaMovement(Vec3.ZERO);
        player.applyEffectsFromBlocks(pos, pos);
        System.out.println("Mock " + sign + " server motion " + player.canSimulateMovement() +
            " velocity " + player.getDeltaMovement().y);
        test.assertTrue(player.canSimulateMovement(), "Cannot measure the mock's bubble impulse");
        test.assertTrue((player.getDeltaMovement().y > 0) == (sign != 0), "Wrong bubble impulse");
    }

    void checkRelics() {
        double start = temple().getY() + 2.5;
        var plain = relics.getFirst();
        for (var item : relics) {
            System.out.println("Flint height gain " + (item.getY() - start));
            test.assertTrue(item.isAlive() && item.getY() > start, "Flint did not float");
            if (item != plain) test.assertTrue(item.getY() > plain.getY(), "No bubble acceleration");
        }
    }

    void run() {
        command(origin, "forceload add ~-32 ~-32 ~32 ~32");
        test.runAtTickTime(10, () -> {
            court("magnetron", origin, 21);
            court("forsaken", origin.above(25), 22);
            court("blazing_devil", origin.above(50), 22);
        });
        test.runAtTickTime(15, () -> command(temple(),
            "place template trip_monogatari:sanctuary_hullbreaker ~-23 ~-2 ~-23"));
        test.runAtTickTime(20, () -> command(origin.above(100),
            "place template trip_monogatari:sanctuary_warped_mosco ~-23 ~-2 ~-23"));
        test.runAtTickTime(30, () -> command(origin.above(140),
            "place template trip_monogatari:sanctuary_luxtructosaurus ~-23 ~-2 ~-23"));
        test.runAtTickTime(70, () -> {
            dropRelic(0);
            dropRelic(-1);
            dropRelic(1);
        });
        test.runAtTickTime(110, () -> {
            verify();
            checkRelics();
            shallowFlow(0);
        });
        test.runAtTickTime(190, () -> shallowFlow(1));
        test.runAtTickTime(270, () -> {
            shallowFlow(2);
            test.succeed();
        });
    }

    public static void main(String[] args) throws Exception {
        TestFunctionLoader.registerLoader(reg -> reg.accept(
            ResourceKey.create(Registries.TEST_FUNCTION, Identifier.parse("v4:fluids")),
            helper -> new CheckV4Fluids(helper).run()));
        var world = Files.createTempDirectory(Path.of("."), "fluids-");
        net.minecraft.gametest.Main.main(new String[]{"--universe", world.toString(),
            "--packs", "packs", "--tests", "v4:fluids", "--report", "report.xml"});
    }
}
