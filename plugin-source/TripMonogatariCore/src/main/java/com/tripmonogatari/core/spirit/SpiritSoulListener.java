package com.tripmonogatari.core.spirit;

import com.tripmonogatari.core.TripMonogatariPlugin;
import net.kyori.adventure.text.Component;
import net.kyori.adventure.text.format.NamedTextColor;
import net.kyori.adventure.text.format.TextDecoration;
import org.bukkit.Bukkit;
import org.bukkit.Sound;
import org.bukkit.entity.Interaction;
import org.bukkit.entity.Item;
import org.bukkit.entity.Player;
import org.bukkit.event.EventHandler;
import org.bukkit.event.EventPriority;
import org.bukkit.event.Listener;
import org.bukkit.event.entity.EntityDamageEvent;
import org.bukkit.event.entity.PlayerDeathEvent;
import org.bukkit.event.inventory.InventoryClickEvent;
import org.bukkit.event.inventory.InventoryDragEvent;
import org.bukkit.event.inventory.InventoryType;
import org.bukkit.event.player.PlayerDropItemEvent;
import org.bukkit.event.player.PlayerInteractAtEntityEvent;
import org.bukkit.event.player.PlayerJoinEvent;
import org.bukkit.event.player.PlayerQuitEvent;
import org.bukkit.inventory.EquipmentSlot;
import org.bukkit.inventory.ItemStack;
import org.bukkit.scheduler.BukkitTask;

import java.util.Iterator;
import java.util.Optional;
import java.util.Set;

/**
 * Protects Spirit Souls & Bending Skill Gems from loss/trade/destruction,
 * keeps Datapack scoreboard {@code tm.elem_id} synchronized with SQLite,
 * watches {@code tm.spirit_trial_done.<elem>} tags, and executes atomic pedestal binding.
 */
public final class SpiritSoulListener implements Listener {

    private final TripMonogatariPlugin plugin;
    private final SpiritProfileManager spiritManager;
    private BukkitTask trialWatcherTask;

    public SpiritSoulListener(TripMonogatariPlugin plugin, SpiritProfileManager spiritManager) {
        this.plugin = plugin;
        this.spiritManager = spiritManager;
    }

    public void startTrialTagWatcher() {
        stopTrialTagWatcher();
        this.trialWatcherTask = Bukkit.getScheduler().runTaskTimer(plugin, () -> {
            for (Player player : Bukkit.getOnlinePlayers()) {
                Set<SpiritElement> doneTags = SpiritProfileManager.extractCompletedTrialElements(player.getScoreboardTags());
                if (doneTags.isEmpty()) {
                    continue;
                }
                SpiritProfile cached = spiritManager.getCached(player.getUniqueId());
                if (cached == null) {
                    continue;
                }
                for (SpiritElement elem : doneTags) {
                    if (cached.trialProgress(elem) != SpiritProfile.TrialState.COMPLETED) {
                        spiritManager.recordTrialCompleted(player.getUniqueId(), elem, "DATAPACK:TAG_SYNC");
                    }
                }
            }
        }, 40L, 40L);
    }

    public void stopTrialTagWatcher() {
        if (trialWatcherTask != null) {
            try {
                trialWatcherTask.cancel();
            } catch (IllegalStateException ignored) {
            }
            trialWatcherTask = null;
        }
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onJoin(PlayerJoinEvent event) {
        Player player = event.getPlayer();
        spiritManager.loadOrCreateAsync(player.getUniqueId()).thenAccept(profile ->
            Bukkit.getScheduler().runTask(plugin, () -> {
                if (!player.isOnline()) {
                    return;
                }
                spiritManager.syncElementScoreboard(player, profile.element());
                spiritManager.syncTrialTagsFromPlayer(player);
                if (profile.needsMigration() && profile.legacyElement() != null && profile.element() == null) {
                    player.sendMessage(Component.text(
                        "✦ [Linh Giới] Nguyên tố cũ (" + profile.legacyElement()
                            + ") của bạn đã được bảo toàn trong hồ sơ. Hãy bước vào Spirit Realm và chọn một trong 4 Linh Thể (Hỏa/Thủy/Phong/Thổ) để thức tỉnh!",
                        NamedTextColor.AQUA
                    ));
                }
            })
        );
    }

    @EventHandler(priority = EventPriority.MONITOR)
    public void onQuit(PlayerQuitEvent event) {
        spiritManager.evictFromCache(event.getPlayer().getUniqueId());
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onDrop(PlayerDropItemEvent event) {
        if (SpiritProfileManager.isProtectedSpiritItem(event.getItemDrop().getItemStack())) {
            event.setCancelled(true);
            event.getPlayer().sendMessage(Component.text(
                "✦ [Linh Hồn] Không thể vứt bỏ Spirit Soul hoặc Ấn Kỹ Năng Nguyên Tố!",
                NamedTextColor.RED
            ));
        }
    }

    // Run at LOW priority so protected items are moved to itemsToKeep BEFORE external grave plugins snapshot drops.
    @EventHandler(priority = EventPriority.LOW)
    public void onDeath(PlayerDeathEvent event) {
        if (event.getKeepInventory()) return;
        Iterator<ItemStack> it = event.getDrops().iterator();
        while (it.hasNext()) {
            ItemStack drop = it.next();
            if (SpiritProfileManager.isProtectedSpiritItem(drop) || com.tripmonogatari.core.curios.CuriosGuiManager.isCuriosPouch(drop)) {
                it.remove();
                event.getItemsToKeep().add(drop);
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onItemEntityDamage(EntityDamageEvent event) {
        if (event.getEntity() instanceof Item itemEntity
            && SpiritProfileManager.isProtectedSpiritItem(itemEntity.getItemStack())) {
            event.setCancelled(true);
            itemEntity.setInvulnerable(true);
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onVillagerTradeClick(InventoryClickEvent event) {
        if (event.getView().getTopInventory().getType() != InventoryType.MERCHANT) {
            return;
        }
        int topSize = event.getView().getTopInventory().getSize();
        ItemStack current = event.getCurrentItem();
        ItemStack cursor = event.getCursor();
        ItemStack hotbar = (event.getHotbarButton() >= 0 && event.getWhoClicked() instanceof Player p)
            ? p.getInventory().getItem(event.getHotbarButton())
            : null;

        boolean touchingProtected = SpiritProfileManager.isProtectedSpiritItem(current)
            || SpiritProfileManager.isProtectedSpiritItem(cursor)
            || SpiritProfileManager.isProtectedSpiritItem(hotbar);
        if (!touchingProtected) {
            return;
        }
        if (event.getRawSlot() < topSize || event.isShiftClick()) {
            event.setCancelled(true);
            if (event.getWhoClicked() instanceof Player p) {
                p.sendMessage(Component.text(
                    "✦ [Linh Hồn] Không thể giao dịch Spirit Soul hoặc Ấn Kỹ Năng với dân làng!",
                    NamedTextColor.RED
                ));
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGHEST, ignoreCancelled = true)
    public void onVillagerTradeDrag(InventoryDragEvent event) {
        if (event.getView().getTopInventory().getType() != InventoryType.MERCHANT) {
            return;
        }
        if (!SpiritProfileManager.isProtectedSpiritItem(event.getOldCursor())) {
            return;
        }
        int topSize = event.getView().getTopInventory().getSize();
        for (int slot : event.getRawSlots()) {
            if (slot < topSize) {
                event.setCancelled(true);
                return;
            }
        }
    }

    @EventHandler(priority = EventPriority.HIGH, ignoreCancelled = true)
    public void onPedestalInteract(PlayerInteractAtEntityEvent event) {
        if (event.getHand() != EquipmentSlot.HAND) {
            return;
        }
        if (!(event.getRightClicked() instanceof Interaction interaction)) {
            return;
        }
        Optional<SpiritElement> pedestalOpt = SpiritProfileManager.extractPedestalElement(interaction.getScoreboardTags());
        if (pedestalOpt.isEmpty()) {
            return;
        }
        event.setCancelled(true);

        SpiritElement pedestalElement = pedestalOpt.get();
        Player player = event.getPlayer();

        // Sync any newly earned Datapack trial completion tag before validating
        spiritManager.syncTrialTagsFromPlayer(player);
        SpiritProfile profile = spiritManager.getOrLoadSync(player.getUniqueId());

        if (profile.element() == pedestalElement) {
            spiritManager.syncElementScoreboard(player, pedestalElement);
            int recovered = spiritManager.recoverMissingBendingSkillGems(player, pedestalElement);
            if (SpiritProfileManager.missingGems(player, pedestalElement) > 0) {
                player.sendMessage(Component.text("Chưa nhận đủ ấn. Hãy dọn chỗ và chạm lại bệ.", NamedTextColor.YELLOW));
            } else if (recovered > 0) {
                player.sendMessage(Component.text(
                    "✦ [Điện Tâm Linh] Đã khôi phục " + recovered + " Ấn Kỹ Năng " + pedestalElement.displayName + " bị thiếu!",
                    pedestalElement.color
                ));
                player.playSound(player.getLocation(), Sound.ENTITY_EXPERIENCE_ORB_PICKUP, 1.0f, 1.2f);
            } else {
                player.sendMessage(Component.text(
                    "✦ [Điện Tâm Linh] Bạn đã liên kết nguyên tố " + pedestalElement.displayName + " và đang sở hữu đủ 3 Ấn Kỹ Năng.",
                    pedestalElement.color
                ));
            }
            return;
        }

        if (profile.element() != null) {
            player.sendMessage(Component.text(
                "✖ [Điện Tâm Linh] Bạn đã liên kết với nguyên tố " + profile.element().displayName
                    + ". Mỗi người chơi chỉ có thể liên kết một Linh Hồn Nguyên Tố!",
                NamedTextColor.RED
            ));
            player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 1.0f, 0.9f);
            return;
        }

        ItemStack mainHand = player.getInventory().getItemInMainHand();
        ItemStack offHand = player.getInventory().getItemInOffHand();
        ItemStack heldSoul = SpiritProfileManager.isSpiritSoul(mainHand, pedestalElement)
            ? mainHand
            : (SpiritProfileManager.isSpiritSoul(offHand, pedestalElement) ? offHand : mainHand);

        // Off-hand consumption does not free a storage slot.
        if (SpiritProfileManager.isSpiritSoul(heldSoul, pedestalElement)) {
            int free = 0;
            for (ItemStack stack : player.getInventory().getStorageContents()) {
                if (stack == null || stack.getType().isAir()) free++;
            }
            if (heldSoul == mainHand && mainHand.getAmount() == 1) free++;
            int needed = SpiritProfileManager.missingGems(player, pedestalElement) - free;
            if (needed > 0) {
                player.sendMessage(Component.text("Cần trống thêm " + needed
                    + " ô để nhận đủ ấn. Bạn vẫn giữ linh hồn.", NamedTextColor.YELLOW));
                return;
            }
        }

        SpiritProfileManager.BindResult result = spiritManager.bindElementAtomically(player, pedestalElement, heldSoul);
        switch (result.outcome()) {
            case SUCCESS -> {
                player.sendMessage(Component.text(
                    "✦ [ĐIỆN TÂM LINH] Thức tỉnh thành công nguyên tố " + pedestalElement.displayName
                        + (SpiritProfileManager.missingGems(player, pedestalElement) == 0
                            ? "! Bạn đã có đủ ba ấn kỹ năng."
                            : "! Chưa nhận đủ ấn. Hãy dọn chỗ và chạm lại bệ."),
                    pedestalElement.color,
                    TextDecoration.BOLD
                ));
                player.playSound(player.getLocation(), Sound.UI_TOAST_CHALLENGE_COMPLETE, 1.0f, 1.0f);
            }
            case INVALID_SOUL_ITEM -> {
                player.sendMessage(Component.text(
                    "✖ [Điện Tâm Linh] Hãy cầm đúng " + pedestalElement.soulDisplayTitle
                        + " (nhận từ thử thách Linh Thể) để thực hiện nghi thức liên kết!",
                    NamedTextColor.RED
                ));
                player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 1.0f, 1.0f);
            }
            case TRIAL_NOT_COMPLETED -> {
                player.sendMessage(Component.text(
                    "✖ [Điện Tâm Linh] Hồ sơ của bạn chưa ghi nhận hoàn thành thử thách Linh Thể "
                        + pedestalElement.displayName + "!",
                    NamedTextColor.RED
                ));
                player.playSound(player.getLocation(), Sound.ENTITY_VILLAGER_NO, 1.0f, 0.9f);
            }
            case ALREADY_BOUND_SAME, ALREADY_BOUND_OTHER -> player.sendMessage(Component.text(
                "✖ [Điện Tâm Linh] Bạn đã liên kết một nguyên tố rồi!",
                NamedTextColor.RED
            ));
            case BUSY_CONCURRENT_BIND -> {
                // Ignore rapid double-click while transaction lock is held
            }
            case SOUL_CONSUME_FAILED_ROLLED_BACK, DB_ERROR -> player.sendMessage(Component.text(
                "✖ [Điện Tâm Linh] Nghi thức liên kết bị gián đoạn và đã được hoàn tác an toàn. Vui lòng giữ Spirit Soul trên tay và thử lại!",
                NamedTextColor.RED
            ));
        }
    }

    static int skillTrigger(boolean left, boolean right) {
        return skillTrigger(true, false, left, right, true);
    }

    static int skillTrigger(boolean sneak, boolean backward, boolean left, boolean right, boolean fSwapOnly) {
        if (fSwapOnly) {
            if (!sneak && !backward) return 0;
            if (sneak && left) return 12;
            if (sneak && (right || backward)) return 13;
            if (sneak) return 11;
            return 12;
        }
        if (sneak && left) return 12;
        if (sneak && right) return 13;
        if (backward) return 13;
        if (sneak) return 12;
        return 11;
    }

    // Vanilla has no swap-hand criterion. Leave eligibility and damage to the datapack.
    @EventHandler(ignoreCancelled = true)
    public void onSkillSwap(org.bukkit.event.player.PlayerSwapHandItemsEvent event) {
        var player = event.getPlayer();
        if (player.getGameMode() == org.bukkit.GameMode.SPECTATOR) return;
        var board = player.getServer().getScoreboardManager().getMainScoreboard();
        var element = board.getObjective("tm.elem_id");
        var trigger = board.getObjective("tm_skill_cfg");
        if (element == null || trigger == null) return;
        int id = element.getScore(player.getName()).getScore();
        if (id < 1 || id > 4) return;
        var input = player.getCurrentInput();
        boolean fSwapOnly = player.getScoreboardTags().contains("tm.f_swap_only");
        int code = skillTrigger(player.isSneaking(), input.isBackward(), input.isLeft(), input.isRight(), fSwapOnly);
        if (code == 0) return;
        event.setCancelled(true);
        trigger.getScore(player.getName()).setScore(code);
        var tap = board.getObjective("tm.tap_time");
        if (tap != null) tap.getScore(player.getName()).setScore(0);
    }
}
