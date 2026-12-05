package com.tbsdelight.client;

import com.tbsdelight.TBSDelight;
import com.tbsdelight.entity.FracturedOne;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;

public class FracturedOneRenderer extends MobRenderer<FracturedOne, FracturedOneModel<FracturedOne>> {

    private static final ResourceLocation TEXTURE =
            new ResourceLocation(TBSDelight.MODID, "textures/entity/fractured_one.png");

    public FracturedOneRenderer(EntityRendererProvider.Context ctx) {
        super(ctx, new FracturedOneModel<>(ctx.bakeLayer(FracturedOneModel.LAYER)), 0.5F);
    }

    @Override
    public ResourceLocation getTextureLocation(FracturedOne entity) {
        return TEXTURE;
    }
}