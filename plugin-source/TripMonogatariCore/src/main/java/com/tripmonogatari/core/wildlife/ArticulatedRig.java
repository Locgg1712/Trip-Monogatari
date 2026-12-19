package com.tripmonogatari.core.wildlife;

import io.papermc.paper.datacomponent.DataComponentTypes;
import net.kyori.adventure.key.Key;
import org.bukkit.Bukkit;
import org.bukkit.Location;
import org.bukkit.Material;
import org.bukkit.World;
import org.bukkit.entity.Entity;
import org.bukkit.entity.ItemDisplay;
import org.bukkit.inventory.ItemStack;
import org.bukkit.util.Transformation;
import org.joml.Quaternionf;
import org.joml.Vector3f;

import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Compact, zero-BetterModel articulated ItemDisplay rig manager.
 *
 * Each bone model JSON puts its anatomical joint pivot identically at [8,8,8] with
 * display.none = {rotation:[0,180,0], translation:[0,0,0], scale:[s,s,s]}.
 * Therefore applying Transformation(offset, eulerXYZ, [1,1,1], identity) rotates strictly
 * around the joint with ZERO orbit drift or part detachment, smoothly interpolated by
 * the Vanilla 26.3 client across 3 ticks!
 */
public final class ArticulatedRig {

    public static final String DISPLAY_TAG = "tm.wildlife_display";

    public record PartPose(
        String modelPath,
        float offsetX,
        float offsetY,
        float offsetZ,
        float rotXRad,
        float rotYRad,
        float rotZRad,
        float scale
    ) {
        public static PartPose of(String modelPath, float ox, float oy, float oz, float rx, float ry, float rz) {
            return new PartPose(modelPath, ox, oy, oz, rx, ry, rz, 1.0f);
        }

        public static PartPose hidden() {
            return new PartPose(null, 0f, 0f, 0f, 0f, 0f, 0f, 0.0f);
        }
    }

    private final Map<String, UUID> partIds = new LinkedHashMap<>();
    private final Map<String, String> lastModels = new LinkedHashMap<>();

    public Collection<UUID> allDisplayIds() {
        return new ArrayList<>(partIds.values());
    }

    public boolean ownsDisplay(UUID displayId) {
        return displayId != null && partIds.containsValue(displayId);
    }

    public void update(Location baseLoc, float yawDeg, Map<String, PartPose> poses) {
        World world = baseLoc.getWorld();
        if (world == null) {
            return;
        }
        Location target = baseLoc.clone();
        target.setYaw(yawDeg);
        target.setPitch(0f);

        for (Map.Entry<String, PartPose> entry : poses.entrySet()) {
            String partName = entry.getKey();
            PartPose pose = entry.getValue();

            if (pose.modelPath() == null || pose.scale() <= 0.001f) {
                UUID existingId = partIds.remove(partName);
                lastModels.remove(partName);
                if (existingId != null) {
                    removeEntity(existingId);
                }
                continue;
            }

            UUID dispId = partIds.get(partName);
            Entity ent = dispId != null ? Bukkit.getEntity(dispId) : null;
            ItemDisplay display;
            if (ent instanceof ItemDisplay existing && existing.isValid()) {
                display = existing;
            } else {
                display = spawnPart(world, target, pose.modelPath(), "body".equals(partName));
                partIds.put(partName, display.getUniqueId());
                lastModels.put(partName, pose.modelPath());
            }

            if (!pose.modelPath().equals(lastModels.get(partName))) {
                display.setItemStack(buildModelItem(pose.modelPath()));
                lastModels.put(partName, pose.modelPath());
            }

            Quaternionf rot = new Quaternionf().rotateXYZ(pose.rotXRad(), pose.rotYRad(), pose.rotZRad());
            Transformation tr = new Transformation(
                new Vector3f(pose.offsetX(), pose.offsetY(), pose.offsetZ()),
                rot,
                new Vector3f(pose.scale(), pose.scale(), pose.scale()),
                new Quaternionf()
            );
            display.setInterpolationDelay(0);
            display.setInterpolationDuration(3);
            display.setTransformation(tr);
            display.teleport(target);
        }
    }

    public void destroyAll() {
        List<UUID> ids = new ArrayList<>(partIds.values());
        partIds.clear();
        lastModels.clear();
        for (UUID id : ids) {
            removeEntity(id);
        }
    }

    private ItemDisplay spawnPart(World world, Location loc, String modelPath, boolean castShadow) {
        return world.spawn(loc, ItemDisplay.class, d -> {
            d.setItemDisplayTransform(ItemDisplay.ItemDisplayTransform.NONE);
            d.setTeleportDuration(3);
            d.setInterpolationDuration(3);
            d.setShadowRadius(castShadow ? 0.28f : 0.0f);
            d.setShadowStrength(castShadow ? 0.4f : 0.0f);
            d.setPersistent(false);
            d.addScoreboardTag(DISPLAY_TAG);
            d.setItemStack(buildModelItem(modelPath));
        });
    }

    private static ItemStack buildModelItem(String modelPath) {
        ItemStack stack = new ItemStack(Material.FLINT);
        stack.setData(DataComponentTypes.ITEM_MODEL, Key.key("trip_monogatari", modelPath));
        return stack;
    }

    private static void removeEntity(UUID id) {
        Entity e = Bukkit.getEntity(id);
        if (e != null && e.isValid()) {
            e.remove();
        }
    }
}
