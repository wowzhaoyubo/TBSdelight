package com.tbsdelight.registry;

import com.tbsdelight.TBSDelight;
import com.tbsdelight.entity.FracturedOne;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.entity.SpawnPlacements;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraftforge.event.entity.EntityAttributeCreationEvent;
import net.minecraftforge.event.entity.SpawnPlacementRegisterEvent;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

/**
 * 实体注册。命名空间固定 tbsdelight，不会与任何模组撞 ID。
 */
public class ModEntities {

    public static final DeferredRegister<EntityType<?>> ENTITIES =
            DeferredRegister.create(ForgeRegistries.ENTITY_TYPES, TBSDelight.MODID);

    public static final RegistryObject<EntityType<FracturedOne>> FRACTURED_ONE =
            ENTITIES.register("fractured_one", () -> EntityType.Builder
                    .of(FracturedOne::new, MobCategory.MONSTER)
                    .sized(0.6F, 1.95F)
                    .clientTrackingRange(8)
                    .build("tbsdelight:fractured_one"));

    public static void register(IEventBus bus) {
        ENTITIES.register(bus);
        bus.addListener(ModEntities::onAttributes);
        bus.addListener(ModEntities::onSpawnPlacement);
    }

    private static void onAttributes(EntityAttributeCreationEvent event) {
        event.put(FRACTURED_ONE.get(), FracturedOne.createAttributes().build());
    }

    private static void onSpawnPlacement(SpawnPlacementRegisterEvent event) {
        event.register(FRACTURED_ONE.get(),
                SpawnPlacements.Type.ON_GROUND,
                Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                FracturedOne::checkSpawnRules,
                SpawnPlacementRegisterEvent.Operation.REPLACE);
    }
}