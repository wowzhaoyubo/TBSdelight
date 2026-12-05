package com.tbsdelight.event;

import com.tbsdelight.TBSDelight;
import com.tbsdelight.registry.ModItems;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.entity.living.LivingDropsEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.registries.ForgeRegistries;

/**
 * 给 The Broken Script 的生物补上“食材掉落”。
 *
 * 这里刻意不 import 任何 thebrokenscript 的类，全部靠注册名字符串匹配。
 * 原因是：TBS 在 1.20.1 与 1.21.1 两套版本里的类路径并不完全一致，
 * 只要写死类引用，换一个小版本就可能 NoClassDefFoundError。
 * 用字符串匹配，TBS 缺席时这个监听器永远不命中，等于零成本。
 */
@Mod.EventBusSubscriber(modid = TBSDelight.MODID)
public class TBSDrops {

    private static final String TBS = "thebrokenscript";

    @SubscribeEvent
    public static void onLivingDrops(LivingDropsEvent event) {
        LivingEntity entity = event.getEntity();

        ResourceLocation id = ForgeRegistries.ENTITY_TYPES.getKey(entity.getType());
        if (id == null || !TBS.equals(id.getNamespace())) {
            return;
        }
        // 这里曾经写成 "if (!event.isRecentlyHit()) return;"，是错的。
        // TBS 的大量实体是无敌/剧情实体，/kill 与 genericKill 伤害源都不带攻击者，
        // isRecentlyHit() 会返回 false，导致怎么打都不掉。改成"死了就掉"。
        // 抢夺只在玩家亲手击杀时才计入。
        String path = id.getPath();
        RandomSource rnd = entity.getRandom();
        int looting = event.isRecentlyHit() ? event.getLootingLevel() : 0;

        switch (path) {
            case "circuit" ->
                    drop(event, entity, ModItems.CIRCUIT_FLESH.get(), 1 + rnd.nextInt(3) + looting);
            case "pig_circuit" ->
                    drop(event, entity, ModItems.CIRCUIT_PORK.get(), 1 + rnd.nextInt(3) + looting);
            case "herobrine" ->
                    drop(event, entity, ModItems.VOID_EYE.get(), 1);
            case "the_broken_end" ->
                    drop(event, entity, ModItems.BROKEN_HEART.get(), 1);
            case "false_villager" ->
                    drop(event, entity, ModItems.FALSE_VILLAGER_MEAT.get(), 1 + rnd.nextInt(2) + looting);
            case "hetzer" ->
                    drop(event, entity, ModItems.HETZER_BONE.get(), 1 + rnd.nextInt(2) + looting);
            case "null_is_here", "null_watching", "nulll", "deceiver",
                 "null_flying", "null_endgame", "nothingiswatching" ->
                    drop(event, entity, ModItems.NULL_RESIDUE.get(), 1 + rnd.nextInt(2) + looting);
            default -> {
                // 其它 TBS 实体不掉任何东西，保持原样
            }
        }
    }

    private static void drop(LivingDropsEvent event, LivingEntity entity, Item item, int count) {
        if (count <= 0) {
            return;
        }
        ItemStack stack = new ItemStack(item, Math.min(count, 64));
        ItemEntity itemEntity = new ItemEntity(
                entity.level(),
                entity.getX(),
                entity.getY() + 0.4D,
                entity.getZ(),
                stack);
        itemEntity.setDefaultPickUpDelay();
        event.getDrops().add(itemEntity);
    }
}