package com.tbsdelight.client;

import com.tbsdelight.TBSDelight;
import com.tbsdelight.registry.ModEntities;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.EntityRenderersEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;

/**
 * 纯客户端注册：模型层 + 渲染器。
 * 只在 Dist.CLIENT 生效，服务端不会加载这个类。
 */
@Mod.EventBusSubscriber(modid = TBSDelight.MODID, bus = Mod.EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientSetup {

    @SubscribeEvent
    public static void onRegisterLayers(EntityRenderersEvent.RegisterLayerDefinitions event) {
        event.registerLayerDefinition(FracturedOneModel.LAYER, FracturedOneModel::createBodyLayer);
    }

    @SubscribeEvent
    public static void onRegisterRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ModEntities.FRACTURED_ONE.get(), FracturedOneRenderer::new);
    }
}