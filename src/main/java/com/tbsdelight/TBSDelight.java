package com.tbsdelight;

import com.tbsdelight.registry.ModItems;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

/**
 * TBS 乐事 —— 农夫乐事与 The Broken Script 的联动模组。
 *
 * 设计原则：
 * 1. 不硬依赖 The Broken Script。所有对 TBS 生物的引用都通过“注册名字符串”完成，
 *    模组没有 import 任何 thebrokenscript 的类，所以 TBS 缺席时本模组照常加载。
 * 2. 不硬依赖农夫乐事。砧板/锅配方写在 forge:conditional 里，由 mod_loaded 条件控制。
 * 3. 所有注册名统一走 tbsdelight 命名空间，不会和任何其它模组抢 ID。
 */
@Mod(TBSDelight.MODID)
public class TBSDelight {

    public static final String MODID = "tbsdelight";
    private static final Logger LOGGER = LogManager.getLogger();

    public TBSDelight() {
        IEventBus modBus = FMLJavaModLoadingContext.get().getModEventBus();
        ModItems.register(modBus);
        com.tbsdelight.registry.ModEntities.register(modBus);
        com.tbsdelight.registry.ModTabs.register(modBus);
        LOGGER.info("TBS Delight loaded. The kitchen is listening.");
    }
}