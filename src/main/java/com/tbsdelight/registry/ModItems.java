package com.tbsdelight.registry;

import com.tbsdelight.TBSDelight;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.Item;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

/**
 * 全部物品注册。命名空间固定为 tbsdelight，注册名全部小写下划线，
 * 与 Farmer's Delight / The Broken Script 的既有 ID 无任何重叠。
 */
public class ModItems {

    public static final DeferredRegister<Item> ITEMS =
            DeferredRegister.create(ForgeRegistries.ITEMS, TBSDelight.MODID);

    // ==================== 食材：不能直接吃，用于砧板和锅 ====================

    /** Circuit 的碎肉。生吃会有代价，但确实能吃。 */
    public static final RegistryObject<Item> CIRCUIT_FLESH = food("circuit_flesh",
            new FoodProperties.Builder().nutrition(2).saturationMod(0.2f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 100, 0), 1.0f)
                    .build());

    /** Null 系列留下的残渣。 */
    public static final RegistryObject<Item> NULL_RESIDUE = simple("null_residue");

    /** Herobrine 的空无之眼。 */
    public static final RegistryObject<Item> VOID_EYE = simple("void_eye");

    /** The Broken End 的破碎之心。 */
    public static final RegistryObject<Item> BROKEN_HEART = simple("broken_heart");

    /** 伪村民的肉。 */
    public static final RegistryObject<Item> FALSE_VILLAGER_MEAT = food("false_villager_meat",
            new FoodProperties.Builder().nutrition(3).saturationMod(0.3f)
                    .effect(() -> new MobEffectInstance(MobEffects.HUNGER, 200, 0), 1.0f)
                    .build());

    /** Hetzer 的骨头。 */
    public static final RegistryObject<Item> HETZER_BONE = simple("hetzer_bone");

    /** 电路猪的肉。 */
    public static final RegistryObject<Item> CIRCUIT_PORK = food("circuit_pork",
            new FoodProperties.Builder().nutrition(4).saturationMod(0.4f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 80, 0), 0.5f)
                    .build());

    // ==================== 成品料理 ====================

    public static final RegistryObject<Item> CIRCUIT_STEW = food("circuit_stew",
            new FoodProperties.Builder().nutrition(8).saturationMod(0.7f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 160, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> NULL_SOUP = food("null_soup",
            new FoodProperties.Builder().nutrition(6).saturationMod(0.5f)
                    .effect(() -> new MobEffectInstance(MobEffects.BLINDNESS, 100, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> EYE_SOUP = food("eye_soup",
            new FoodProperties.Builder().nutrition(7).saturationMod(0.6f)
                    .effect(() -> new MobEffectInstance(MobEffects.NIGHT_VISION, 1200, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 160, 1), 1.0f)
                    .build());

    public static final RegistryObject<Item> BROKEN_STEAK = food("broken_steak",
            new FoodProperties.Builder().nutrition(10).saturationMod(0.9f)
                    .effect(() -> new MobEffectInstance(MobEffects.HEALTH_BOOST, 600, 1), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.HUNGER, 400, 1), 1.0f)
                    .build());

    public static final RegistryObject<Item> FALSE_VILLAGER_SANDWICH = food("false_villager_sandwich",
            new FoodProperties.Builder().nutrition(9).saturationMod(0.8f).build());

    public static final RegistryObject<Item> BONE_BROTH = food("bone_broth",
            new FoodProperties.Builder().nutrition(5).saturationMod(0.6f)
                    .effect(() -> new MobEffectInstance(MobEffects.DAMAGE_BOOST, 600, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> VOID_JELLY = food("void_jelly",
            new FoodProperties.Builder().nutrition(4).saturationMod(0.3f)
                    .effect(() -> new MobEffectInstance(MobEffects.LEVITATION, 80, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> GLITCH_COOKIE = food("glitch_cookie",
            new FoodProperties.Builder().nutrition(2).saturationMod(0.2f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 120, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.MOVEMENT_SPEED, 200, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> NULLED_TEA = food("nulled_tea",
            new FoodProperties.Builder().nutrition(3).saturationMod(0.4f)
                    .effect(() -> new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 400, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 100, 0), 1.0f)
                    .build());

    public static final RegistryObject<Item> CIRCUIT_BREAD_SLICE = food("circuit_bread_slice",
            new FoodProperties.Builder().nutrition(5).saturationMod(0.6f).build());

    /** 终局料理：代价最大，回报也最大。 */
    public static final RegistryObject<Item> WATCHED_STEW = food("watched_stew",
            new FoodProperties.Builder().nutrition(12).saturationMod(1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.BLINDNESS, 120, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 200, 1), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.HEALTH_BOOST, 1200, 2), 1.0f)
                    .build());

    // ==================== 刷怪蛋 ====================

    /** 破碎残影刷怪蛋。用本模组自己的实体，方便单机直接召唤测试。 */
    public static final RegistryObject<Item> FRACTURED_ONE_SPAWN_EGG = ITEMS.register(
            "fractured_one_spawn_egg",
            () -> new net.minecraftforge.common.ForgeSpawnEggItem(
                    com.tbsdelight.registry.ModEntities.FRACTURED_ONE,
                    0x1A0F22, 0xFF2B2B, new Item.Properties()));

    // ==================== 注册辅助 ====================

    private static RegistryObject<Item> simple(String name) {
        return ITEMS.register(name, () -> new Item(new Item.Properties()));
    }

    private static RegistryObject<Item> food(String name, FoodProperties properties) {
        return ITEMS.register(name, () -> new Item(new Item.Properties().food(properties)));
    }

    public static void register(IEventBus bus) {
        ITEMS.register(bus);
    }
}