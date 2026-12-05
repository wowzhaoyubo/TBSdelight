package com.tbsdelight.registry;

import com.tbsdelight.TBSDelight;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.RegistryObject;

/**
 * 独立创造模式物品栏。不往农夫乐事的页签里塞东西，
 * 避免和别的乐事附属在同一个页签里挤成一团。
 */
public class ModTabs {

    public static final DeferredRegister<CreativeModeTab> TABS =
            DeferredRegister.create(Registries.CREATIVE_MODE_TAB, TBSDelight.MODID);

    public static final RegistryObject<CreativeModeTab> MAIN = TABS.register("main", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup.tbsdelight"))
            .icon(() -> new ItemStack(ModItems.CIRCUIT_STEW.get()))
            .displayItems((params, output) -> {
                output.accept(ModItems.CIRCUIT_FLESH.get());
                output.accept(ModItems.CIRCUIT_PORK.get());
                output.accept(ModItems.NULL_RESIDUE.get());
                output.accept(ModItems.VOID_EYE.get());
                output.accept(ModItems.BROKEN_HEART.get());
                output.accept(ModItems.FALSE_VILLAGER_MEAT.get());
                output.accept(ModItems.HETZER_BONE.get());

                output.accept(ModItems.CIRCUIT_STEW.get());
                output.accept(ModItems.NULL_SOUP.get());
                output.accept(ModItems.EYE_SOUP.get());
                output.accept(ModItems.BROKEN_STEAK.get());
                output.accept(ModItems.FALSE_VILLAGER_SANDWICH.get());
                output.accept(ModItems.BONE_BROTH.get());
                output.accept(ModItems.VOID_JELLY.get());
                output.accept(ModItems.GLITCH_COOKIE.get());
                output.accept(ModItems.NULLED_TEA.get());
                output.accept(ModItems.CIRCUIT_BREAD_SLICE.get());
                output.accept(ModItems.WATCHED_STEW.get());

                output.accept(ModItems.FRACTURED_ONE_SPAWN_EGG.get());
            })
            .build());

    public static void register(IEventBus bus) {
        TABS.register(bus);
    }
}