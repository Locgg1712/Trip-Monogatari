import java.nio.file.FileSystem;
import java.nio.file.FileSystems;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.SharedConstants;
import net.minecraft.commands.Commands;
import net.minecraft.commands.functions.CommandFunction;
import net.minecraft.data.registries.VanillaRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.Bootstrap;
import net.minecraft.server.permissions.PermissionSet;

/** Run with the unbundled Vanilla 26.3 server and libraries on the Java 25 classpath. */
class CheckBossCommands {
    static List<Path> inputs(FileSystem pack) throws Exception {
        var base = pack.getPath("/data/trip_monogatari/function");
        var inputs = new ArrayList<Path>();
        for (var section : List.of("dp_boss", "summon_altar", "structure_boss", "loop/marker")) {
            try (var files = Files.walk(base.resolve(section))) {
                var group = files.filter(Files::isRegularFile)
                    .filter(p -> p.toString().endsWith(".mcfunction")).sorted().toList();
                if (group.isEmpty()) throw new IllegalStateException("Missing functions in " + section);
                inputs.addAll(group);
                System.out.println(section + " inputs: " + group.size());
            }
        }
        return inputs;
    }

    public static void main(String[] args) throws Exception {
        SharedConstants.tryDetectVersion();
        Bootstrap.bootStrap();
        var context = Commands.createValidationContext(VanillaRegistries.createWorldLookup());
        var dispatcher = new Commands(Commands.CommandSelection.ALL, context).getDispatcher();
        var source = Commands.createCompilationContext(PermissionSet.ALL_PERMISSIONS);
        int failed = 0, total = 0;
        try (var pack = FileSystems.newFileSystem(Path.of(args[0]))) {
            for (Path path : inputs(pack)) {
                total++;
                try {
                    var lines = Files.readAllLines(path);
                    var id = Identifier.parse("trip_monogatari:trial");
                    CommandFunction.fromLines(id, dispatcher, source, lines);
                    if (path.toString().contains("/v4/") && lines.stream().anyMatch(l -> l.startsWith("$"))) {
                        // Compile macro bodies a second time with a representative numeric boss UID.
                        var expanded = lines.stream().map(l -> l.startsWith("$")
                            ? l.substring(1).replace("$(uid)", "101") : l).toList();
                        CommandFunction.fromLines(id, dispatcher, source, expanded);
                    }
                } catch (Exception ex) {
                    System.err.println(path + " " + ex.getMessage());
                    failed++;
                }
            }
        }
        System.out.println(total + " boss functions, " + failed + " failed");
        System.exit(total > 0 && failed == 0 ? 0 : 1);
    }
}
