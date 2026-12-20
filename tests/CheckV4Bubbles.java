import java.lang.reflect.Proxy;
import java.nio.file.FileSystems;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.List;
import net.minecraft.SharedConstants;
import net.minecraft.core.BlockPos;
import net.minecraft.core.RegistryAccess;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.NbtAccounter;
import net.minecraft.nbt.NbtIo;
import net.minecraft.server.Bootstrap;
import net.minecraft.server.packs.PackType;
import net.minecraft.server.packs.repository.ServerPacksSource;
import net.minecraft.server.packs.resources.MultiPackResourceManager;
import net.minecraft.tags.TagLoader;
import net.minecraft.util.datafix.DataFixers;
import net.minecraft.util.datafix.DataFixTypes;
import net.minecraft.world.level.LevelAccessor;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.BubbleColumnBlock;
import net.minecraft.world.level.block.Rotation;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.structure.templatesystem.StructurePlaceSettings;
import net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate;

/** Run Vanilla's column update on actual template blocks. No world or player needed. */
class CheckV4Bubbles {
    static void simulate(StructureTemplate temple, Rotation rotation, boolean obstruct) {
        var placement = new StructurePlaceSettings().setRotation(rotation);
        var sources = temple.filterBlocks(BlockPos.ZERO, placement, Blocks.SOUL_SAND);
        if (sources.size() != 2) throw new AssertionError("Expected two vents");
        var cells = new HashMap<BlockPos, BlockState>();
        for (var water : temple.filterBlocks(BlockPos.ZERO, placement, Blocks.WATER)) {
            cells.put(water.pos().immutable(), water.state());
        }
        // Non-water template blocks and terrain outside the template stop propagation.
        var level = (LevelAccessor) Proxy.newProxyInstance(CheckV4Bubbles.class.getClassLoader(),
            new Class<?>[]{LevelAccessor.class}, (proxy, method, args) -> {
                switch (method.getName()) {
                    case "getBlockState":
                        return cells.getOrDefault(args[0], Blocks.STONE.defaultBlockState());
                    case "setBlock":
                        cells.put(((BlockPos)args[0]).immutable(), (BlockState)args[1]);
                        return true;
                    default:
                        throw new UnsupportedOperationException(method.getName());
                }
            });
        for (var source : sources) {
            var floor = source.pos();
            if (obstruct) cells.put(floor.above(6), Blocks.PRISMARINE_BRICKS.defaultBlockState());
            BubbleColumnBlock.updateColumn(Blocks.BUBBLE_COLUMN, level, floor.above(), source.state());
            for (int h = 1; h <= 12; h++) {
                var state = level.getBlockState(floor.above(h));
                var expected = !obstruct || h < 6;
                if (state.is(Blocks.BUBBLE_COLUMN) != expected ||
                    (expected && state.getValue(BubbleColumnBlock.DRAG_DOWN))) {
                    throw new AssertionError(rotation + " " + floor + " +" + h + " " + state);
                }
            }
        }
    }

    public static void main(String[] args) throws Exception {
        SharedConstants.tryDetectVersion();
        Bootstrap.bootStrap();
        try (var resources = new MultiPackResourceManager(PackType.SERVER_DATA,
                 List.of(ServerPacksSource.createVanillaPackSource().fullResources()));
             var pack = FileSystems.newFileSystem(Path.of(args[0]))) {
            var access = RegistryAccess.fromRegistryOfRegistries(BuiltInRegistries.REGISTRY);
            for (var tags : TagLoader.loadTagsForExistingRegistries(resources, access)) tags.apply();
            var path = pack.getPath("/data/trip_monogatari/structure/sanctuary_hullbreaker.nbt");
            var template = new StructureTemplate();
            try (var stream = Files.newInputStream(path)) {
                // Match the template loader: the source NBT uses an older palette format.
                var raw = NbtIo.readCompressed(stream, NbtAccounter.unlimitedHeap());
                var current = DataFixTypes.STRUCTURE.updateToCurrentVersion(
                    DataFixers.getDataFixer(), raw, raw.getInt("DataVersion").orElseThrow());
                template.load(BuiltInRegistries.BLOCK, current);
            }
            for (var rotation : Rotation.values()) {
                simulate(template, rotation, false);
                simulate(template, rotation, true);
            }
        }
        System.out.println("OK: Vanilla 26.3, two 12-block upward columns, four rotations, blocked controls");
    }
}
