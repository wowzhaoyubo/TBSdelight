package com.tbsdelight.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.tbsdelight.TBSDelight;
import com.tbsdelight.entity.FracturedOne;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.RenderGuiEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import org.lwjgl.glfw.GLFW;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * 破碎残影出现／死亡时的客户端表现。
 *
 * 全部在客户端本地判断，不发网络包：
 *   - 附近出现了 FracturedOne  -> 渲染距离压到 2 区块
 *   - 它被打死               -> 文字突脸 + 窗口抖动 1 秒，然后渲染距离恢复正常
 *   - 玩家被它打死            -> 全屏突脸
 *
 * 渲染距离的恢复有三条路，任一条先到就复位：
 *   1. 它死了（正常路径）
 *   2. 玩家死了（防止复活后一直被锁在 2 区块）
 *   3. 90 秒硬超时（防止实体在跟踪范围外死掉、客户端收不到，视野永久锁死）
 */
@Mod.EventBusSubscriber(modid = TBSDelight.MODID, bus = Mod.EventBusSubscriber.Bus.FORGE, value = Dist.CLIENT)
public final class ClientEffects {

    private static final ResourceLocation JUMPSCARE =
            new ResourceLocation(TBSDelight.MODID, "textures/gui/jumpscare.png");

    private static final int OPPRESS_DISTANCE = 2;
    private static final int NORMAL_DISTANCE = 16;
    private static final long OPPRESS_TIMEOUT_MS = 90_000L;
    private static final long PLAYER_DEATH_GRACE_MS = 6_000L;

    /** 生成/死亡判定的扫描半径。 */
    private static final double SCAN_RADIUS = 64.0D;
    /** 玩家死亡时，多远之内有这东西才算"被它打死"。 */
    private static final double JUMPSCARE_RADIUS = 24.0D;

    private static boolean oppressed = false;
    private static long restoreAt = 0L;
    private static long hardStopAt = 0L;

    private static long flashUntil = 0L;
    private static String flashText = "";

    private static long jumpscareUntil = 0L;

    private static int[] shakeBase = null;
    private static long shakeUntil = 0L;

    private static boolean wasPlayerDying = false;

    private static final Set<Integer> seenAlive = new HashSet<>();
    private static final Set<Integer> deathFired = new HashSet<>();

    private ClientEffects() {
    }

    /* ------------------------------------------------------------------ tick */

    @SubscribeEvent
    public static void onClientTick(TickEvent.ClientTickEvent event) {
        if (event.phase != TickEvent.Phase.END) {
            return;
        }
        Minecraft mc = Minecraft.getInstance();
        if (mc.level == null || mc.player == null) {
            hardReset();
            return;
        }

        long now = System.currentTimeMillis();

        if (oppressed && restoreAt > 0L && now >= restoreAt) {
            restore();
        }
        if (oppressed && hardStopAt > 0L && now >= hardStopAt) {
            restore();
        }

        scanEntities(mc, now);
        handlePlayerDeath(mc, now);
        tickShake(mc, now);
    }

    private static void scanEntities(Minecraft mc, long now) {
        List<FracturedOne> found = mc.level.getEntitiesOfClass(
                FracturedOne.class, mc.player.getBoundingBox().inflate(SCAN_RADIUS));

        boolean fresh = false;
        Set<Integer> stillThere = new HashSet<>();

        for (FracturedOne e : found) {
            int id = e.getId();
            stillThere.add(id);

            if (e.isDeadOrDying()) {
                if (deathFired.add(id)) {
                    onEntityDeath(now);
                }
            } else if (seenAlive.add(id)) {
                fresh = true;
            }
        }

        // 已经走远或消失的实体，从记录里清掉，免得 id 被复用后误判
        seenAlive.retainAll(stillThere);
        deathFired.retainAll(stillThere);

        if (fresh && !oppressed) {
            oppress(now);
        }
    }

    private static void handlePlayerDeath(Minecraft mc, long now) {
        boolean dying = mc.player.isDeadOrDying();

        if (dying && !wasPlayerDying) {
            boolean killedByIt = !mc.level.getEntitiesOfClass(
                    FracturedOne.class,
                    mc.player.getBoundingBox().inflate(JUMPSCARE_RADIUS)).isEmpty();
            if (killedByIt) {
                jumpscareUntil = now + 2_500L;
            }
            // 玩家死了就别再把视野锁在 2 区块了，给他几秒缓过来
            if (oppressed) {
                restoreAt = now + PLAYER_DEATH_GRACE_MS;
            }
        }

        wasPlayerDying = dying;
    }

    /* -------------------------------------------------------------- 效果实现 */

    private static void oppress(long now) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.options == null) {
            return;
        }
        mc.options.renderDistance().set(OPPRESS_DISTANCE);
        if (mc.levelRenderer != null) {
            mc.levelRenderer.allChanged();
        }
        oppressed = true;
        restoreAt = 0L;
        hardStopAt = now + OPPRESS_TIMEOUT_MS;
    }

    private static void restore() {
        Minecraft mc = Minecraft.getInstance();
        if (mc.options != null) {
            mc.options.renderDistance().set(NORMAL_DISTANCE);
            if (mc.levelRenderer != null) {
                mc.levelRenderer.allChanged();
            }
        }
        oppressed = false;
        restoreAt = 0L;
        hardStopAt = 0L;
    }

    private static void onEntityDeath(long now) {
        flashText = "它裂开了";
        flashUntil = now + 1_000L;
        startShake(1_000L);
        if (oppressed) {
            restoreAt = now + 1_000L;
        }
    }

    private static void startShake(long ms) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.getWindow() == null) {
            return;
        }
        if (shakeBase == null) {
            int[] x = new int[1];
            int[] y = new int[1];
            GLFW.glfwGetWindowPos(mc.getWindow().getWindow(), x, y);
            shakeBase = new int[]{x[0], y[0]};
        }
        shakeUntil = System.currentTimeMillis() + ms;
    }

    private static void tickShake(Minecraft mc, long now) {
        if (shakeBase == null) {
            return;
        }
        long handle = mc.getWindow().getWindow();
        if (now < shakeUntil) {
            int dx = mc.level.random.nextInt(11) - 5;
            int dy = mc.level.random.nextInt(9) - 4;
            GLFW.glfwSetWindowPos(handle, shakeBase[0] + dx, shakeBase[1] + dy);
        } else {
            GLFW.glfwSetWindowPos(handle, shakeBase[0], shakeBase[1]);
            shakeBase = null;
        }
    }

    private static void hardReset() {
        if (oppressed) {
            restore();
        }
        restoreAt = 0L;
        hardStopAt = 0L;
        flashUntil = 0L;
        jumpscareUntil = 0L;

        if (shakeBase != null) {
            Minecraft mc = Minecraft.getInstance();
            if (mc.getWindow() != null) {
                GLFW.glfwSetWindowPos(mc.getWindow().getWindow(), shakeBase[0], shakeBase[1]);
            }
            shakeBase = null;
        }

        seenAlive.clear();
        deathFired.clear();
        wasPlayerDying = false;
    }

    /* ---------------------------------------------------------------- render */

    @SubscribeEvent
    public static void onRenderGui(RenderGuiEvent.Post event) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.font == null) {
            return;
        }

        long now = System.currentTimeMillis();
        GuiGraphics g = event.getGuiGraphics();
        int w = mc.getWindow().getGuiScaledWidth();
        int h = mc.getWindow().getGuiScaledHeight();

        if (now < jumpscareUntil) {
            long left = jumpscareUntil - now;
            float alpha = left < 600L ? left / 600.0F : 1.0F;
            g.setColor(1.0F, 1.0F, 1.0F, alpha);
            // 贴图是 256x256，拉到整个屏幕
            g.blit(JUMPSCARE, 0, 0, 0, 0, w, h, 256, 256);
            g.setColor(1.0F, 1.0F, 1.0F, 1.0F);
            return;
        }

        if (now < flashUntil) {
            long left = flashUntil - now;
            float fade = Math.min(1.0F, left / 400.0F);

            int bgAlpha = (int) (0xC0 * fade);
            g.fill(0, 0, w, h, (bgAlpha << 24) | 0x3A0000);

            PoseStack pose = g.pose();
            pose.pushPose();
            float s = 4.0F;
            pose.scale(s, s, 1.0F);
            int textAlpha = (int) (255 * fade);
            int color = (textAlpha << 24) | 0xFF2B2B;
            g.drawCenteredString(mc.font, Component.literal(flashText),
                    (int) (w / 2.0F / s), (int) (h / 2.0F / s), color);
            pose.popPose();
        }
    }
}