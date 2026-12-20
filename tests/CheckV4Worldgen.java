import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import net.minecraft.core.registries.Registries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.TestFunctionLoader;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.dimension.LevelStem;
import net.minecraft.world.level.levelgen.NoiseBasedChunkGenerator;
import net.minecraft.world.level.levelgen.structure.StructurePiece;
import net.minecraft.world.level.levelgen.RandomState;
import net.minecraft.world.level.levelgen.densityfunction.SamplerContext;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.minecraft.world.level.levelgen.structure.PoolElementStructurePiece;
import net.minecraft.world.level.levelgen.structure.placement.RandomSpreadStructurePlacement;

class CheckV4Worldgen {
    static List<String> sites;

    static void inspect(GameTestHelper test, ServerLevel level, LevelStem stem, long seed, String dimension) {
        var access = level.registryAccess();
        var generator = (NoiseBasedChunkGenerator)stem.generator();
        var random = RandomState.create(access.lookupOrThrow(Registries.NOISE), seed,
            generator.generatorSettings().value());
        var sets = access.lookupOrThrow(Registries.STRUCTURE_SET);
        var state = generator.createState(sets, random, seed);
        var climate = random.createClimateSampler(SamplerContext.EMPTY_UNCACHED);
        for (String row : sites) {
            String[] fields = row.split(" ");
            if (!fields[0].equals(dimension)) continue;
            String name = fields[1];
            var set = sets.getValue(Identifier.parse("trip_monogatari:" + name));
            var placement = (RandomSpreadStructurePlacement)set.placement();
            var holder = set.structures().getFirst().structure();
            test.assertTrue(state.possibleStructureSets().stream().anyMatch(h -> h.value() == set),
                "Biome unavailable " + name);
            int tried = 0;
            boolean found = false;
            search: for (int radius = 0; radius <= 64; radius++) {
                for (int rx = -radius; rx <= radius; rx++) {
                    for (int rz = -radius; rz <= radius; rz++) {
                        if (Math.max(Math.abs(rx), Math.abs(rz)) != radius) continue;
                        var pos = placement.getPotentialStructureChunk(seed, rx * placement.spacing(),
                            rz * placement.spacing());
                        if (!placement.isStructureChunk(state, pos.x(), pos.z())) continue;
                        tried++;
                        var start = holder.value().generate(holder, level.dimension(), access, generator,
                            generator.getBiomeSource(), climate, random, level.getStructureTemplateManager(),
                            seed, pos, 0, level, holder.value().biomes()::contains);
                        if (!start.isValid()) continue;
                        var pieces = start.getPieces();
                        var piece = (PoolElementStructurePiece)pieces.getFirst();
                        boolean split = name.equals("tremorzilla_arena");
                        test.assertTrue(pieces.size() == (split ? 2 : 1), "Wrong piece count: " + name);
                        var box = StructurePiece.createBoundingBox(pieces.stream());
                        int width = Math.max(box.getXSpan(), box.getZSpan());
                        int length = Math.min(box.getXSpan(), box.getZSpan());
                        test.assertTrue(width == (split ? 51 : 47) && length == 47, "Wrong footprint: " + name);
                        if (split) {
                            var other = pieces.get(1).getBoundingBox();
                            test.assertTrue(piece.getBoundingBox().minY() == other.minY() &&
                                !piece.getBoundingBox().intersects(other), "Misaligned Colosseum halves");
                        }
                        System.out.println("SITE " + seed + " " + name + " " + tried + " " + pos + " " +
                            pieces.size() + " " + piece.getRotation() + " " + box);
                        found = true;
                        break search;
                    }
                }
            }
            test.assertTrue(found, "No valid start for " + name + " on seed " + seed + " in " + tried + " candidates");
        }
    }

    static void run(GameTestHelper test) {
        var level = test.getLevel();
        var presets = level.registryAccess().lookupOrThrow(Registries.WORLD_PRESET);
        var foundation = presets.getValue(Identifier.parse("v4:foundation"));
        var dims = (foundation == null ? presets.getValueOrThrow(WorldPresets.NORMAL) : foundation)
            .createWorldDimensions();
        System.out.println("Terrain preset: " + (foundation == null ? "vanilla" : "foundation"));
        for (long seed : new long[]{0, 263}) {
            inspect(test, level, dims.get(LevelStem.OVERWORLD).orElseThrow(), seed, "overworld");
            inspect(test, level.getServer().getLevel(Level.NETHER),
                dims.get(LevelStem.NETHER).orElseThrow(), seed, "nether");
            inspect(test, level.getServer().getLevel(Level.END),
                dims.get(LevelStem.END).orElseThrow(), seed, "end");
        }
        test.succeed();
    }

    public static void main(String[] args) throws Exception {
        sites = Files.readAllLines(Path.of("sites.txt"));
        TestFunctionLoader.registerLoader(reg -> reg.accept(
            ResourceKey.create(Registries.TEST_FUNCTION, Identifier.parse("v4:worldgen")), CheckV4Worldgen::run));
        var world = Files.createTempDirectory(Path.of("."), "worldgen-");
        net.minecraft.gametest.Main.main(new String[]{"--universe", world.toString(),
            "--packs", "packs", "--tests", "v4:worldgen", "--report", "report.xml"});
    }
}
