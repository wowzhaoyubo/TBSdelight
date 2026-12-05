package com.tbsdelight.entity;

import com.tbsdelight.registry.ModItems;
import net.minecraft.core.BlockPos;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.Difficulty;
import net.minecraft.world.DifficultyInstance;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.entity.SpawnGroupData;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.FloatGoal;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.world.entity.ai.goal.RandomLookAroundGoal;
import net.minecraft.world.entity.ai.goal.WaterAvoidingRandomStrollGoal;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.ServerLevelAccessor;
import org.jetbrains.annotations.Nullable;

/**
 * 破碎残影（Fractured One）。
 *
 * 存在的理由：The Broken Script 的实体大量是无敌的剧情实体，普通武器砍不动，
 * 拿不到它身上那些"食材"。这个实体是本模组自己造的、可正常击杀的替身：
 * 同样是人形、同样的故障气质，胸口一道红色叉号表示"这个能打死"。
 *
 * 它不走 GeckoLib，不用 TBS 的任何模型或贴图，完全用原版人形骨架 + 自制贴图，
 * 所以既不依赖 TBS，也不会碰到别人的资产。
 */
public class FracturedOne extends Monster {

    /** 只在离玩家这个距离以内刷新。 */
    public static final double SPAWN_NEAR_PLAYER = 35.0D;

    public FracturedOne(EntityType<? extends FracturedOne> type, Level level) {
        super(type, level);
        this.xpReward = 15;
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes()
                .add(Attributes.MAX_HEALTH, 90.0D)
                .add(Attributes.ATTACK_DAMAGE, 8.0D)
                .add(Attributes.ATTACK_KNOCKBACK, 0.6D)
                .add(Attributes.MOVEMENT_SPEED, 0.31D)
                .add(Attributes.FOLLOW_RANGE, 40.0D)
                .add(Attributes.ARMOR, 4.0D)
                .add(Attributes.KNOCKBACK_RESISTANCE, 0.6D);
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.25D, false));
        this.goalSelector.addGoal(7, new WaterAvoidingRandomStrollGoal(this, 1.0D));
        this.goalSelector.addGoal(8, new LookAtPlayerGoal(this, Player.class, 16.0F));
        this.goalSelector.addGoal(9, new RandomLookAroundGoal(this));

        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
    }

    /**
     * 自然生成条件：只在离某个玩家 35 格以内刷，和平难度不刷。
     *
     * 35 格这个限制在 checkSpawnRules 里做，所以刷怪蛋和 /summon 不受影响 ——
     * 你想在哪儿放就在哪儿放。
     */
    public static boolean checkSpawnRules(EntityType<FracturedOne> type, ServerLevelAccessor level,
                                          MobSpawnType spawnType, BlockPos pos, RandomSource random) {
        if (level.getDifficulty() == Difficulty.PEACEFUL) {
            return false;
        }
        Player near = level.getLevel().getNearestPlayer(
                pos.getX() + 0.5D, pos.getY() + 0.5D, pos.getZ() + 0.5D, SPAWN_NEAR_PLAYER, false);
        if (near == null) {
            return false;
        }
        return Monster.checkMonsterSpawnRules(type, level, spawnType, pos, random);
    }

    /**
     * 出场音效。只在真正"生成"的时候响一次，区块重新加载不会重复触发。
     */
    @Override
    public SpawnGroupData finalizeSpawn(ServerLevelAccessor level, DifficultyInstance difficulty,
                                        MobSpawnType reason, @Nullable SpawnGroupData spawnData,
                                        @Nullable CompoundTag dataTag) {
        SpawnGroupData data = super.finalizeSpawn(level, difficulty, reason, spawnData, dataTag);
        level.getLevel().playSound(null, this.getX(), this.getY(), this.getZ(),
                SoundEvents.WARDEN_EMERGE, SoundSource.HOSTILE, 2.0F, 0.55F);
        return data;
    }

    /**
     * 掉落。走原版掉落管线，所以抢夺附魔、/kill、玩家击杀全部有效。
     */
    @Override
    protected void dropCustomDeathLoot(DamageSource source, int looting, boolean recentlyHit) {
        super.dropCustomDeathLoot(source, looting, recentlyHit);

        RandomSource rnd = this.getRandom();
        int bonus = recentlyHit ? looting : 0;

        this.spawnAtLocation(new ItemStack(ModItems.CIRCUIT_FLESH.get(),
                1 + rnd.nextInt(2) + bonus));
        this.spawnAtLocation(new ItemStack(ModItems.CIRCUIT_PORK.get(),
                1 + rnd.nextInt(2) + bonus));

        if (rnd.nextFloat() < 0.55F) {
            this.spawnAtLocation(new ItemStack(ModItems.NULL_RESIDUE.get(),
                    1 + rnd.nextInt(2) + bonus));
        }
        if (rnd.nextFloat() < 0.25F) {
            this.spawnAtLocation(new ItemStack(ModItems.VOID_EYE.get(), 1));
        }
        if (rnd.nextFloat() < 0.12F) {
            this.spawnAtLocation(new ItemStack(ModItems.BROKEN_HEART.get(), 1));
        }
        if (rnd.nextFloat() < 0.30F) {
            this.spawnAtLocation(new ItemStack(ModItems.HETZER_BONE.get(),
                    1 + rnd.nextInt(2) + bonus));
        }
    }
}