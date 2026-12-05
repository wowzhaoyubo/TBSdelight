package com.tbsdelight.client;

import com.tbsdelight.TBSDelight;
import com.tbsdelight.entity.FracturedOne;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.builders.CubeDeformation;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.resources.ResourceLocation;

/**
 * 标准 64x64 人形模型，比例与 TBS 那些类人实体一致（身高 1.95 格）。
 */
public class FracturedOneModel<T extends FracturedOne> extends HumanoidModel<T> {

    public static final ModelLayerLocation LAYER = new ModelLayerLocation(
            new ResourceLocation(TBSDelight.MODID, "fractured_one"), "main");

    public FracturedOneModel(ModelPart root) {
        super(root);
    }

    public static LayerDefinition createBodyLayer() {
        MeshDefinition mesh = HumanoidModel.createMesh(CubeDeformation.NONE, 0.0F);
        return LayerDefinition.create(mesh, 64, 64);
    }
}