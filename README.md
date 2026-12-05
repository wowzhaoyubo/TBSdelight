# TBS 乐事（TBS Delight）

农夫乐事 × The Broken Script 的联动模组。把 TBS 那些不该存在的东西做成菜。

- **模组 ID**：`tbsdelight`
- **目标版本**：Minecraft 1.20.1 / Forge 47.4.3
- **依赖**：农夫乐事（可选）、The Broken Script（可选）—— 两个都不装也能正常启动

---

## 它做了什么

TBS 的所有生物原版掉落表都是空的（`data/thebrokenscript/loot_table/entities/*.json` 里只有 `random_sequence`，没有 `pools`），
也就是说把它们打死什么都不掉。本模组不改 TBS 的任何文件，而是在 Forge 的 `LivingDropsEvent` 里按**实体注册名**给它们补上食材掉落。

因为全程用注册名字符串匹配、不 import 任何 `thebrokenscript` 的类，所以：

- TBS 缺席时，这个监听器永远不命中，零成本、零报错；
- TBS 从小版本更新导致类路径变化时，本模组不会 `NoClassDefFoundError`。

玩家的直接攻击、弓、掉落伤害、`/kill` 都会触发掉落。抢夺等级只在有攻击者时才计算。

---

## 掉落表

| TBS 生物（注册名） | 掉落物 | 数量 |
| --- | --- | --- |
| `circuit` | 电路碎肉 | 1–3 + 抢夺 |
| `pig_circuit` | 电路猪肉 | 1–3 + 抢夺 |
| `false_villager` | 伪村民肉 | 1–2 + 抢夺 |
| `hetzer` | 猎手骨 | 1–2 + 抢夺 |
| `null_is_here` / `null_watching` / `nulll` / `deceiver` / `null_flying` / `null_endgame` / `nothingiswatching` | 虚无残渣 | 1–2 + 抢夺 |
| `herobrine` | 空无之眼 | 1 |
| `the_broken_end` | 破碎之心 | 1 |

---

## 破碎残影（`fractured_one`）

TBS 的怪默认打不死，`/kill` 也不掉东西。为了让食材链有个稳定的获取来源，本模组加了一个**自己的**敌人。

- **外观**：原版 64×64 人形骨架，深紫黑底 + 故障噪点，两只青白发光眼，**胸口一个红色 ×** —— 看到红叉就说明这个能打。
- **生命值**：90
- **攻击力**：8（僵尸是 3）　**护甲**：4　**移速**：0.31（比僵尸快）　**击退抗性**：0.6
- **刷新**：只在**离某个玩家 35 格以内**刷；黑暗处 / 地面判定与普通怪物相同；权重 20，每次 1–2 只；和平难度不刷。刷怪蛋和 `/summon` 不受 35 格限制
- **出场音效**：监守者钻地那一声（`warden_emerge`），音调压到 0.55
- **刷新蛋**：创造页签「TBS 乐事」最后一格
- **死亡掉落**（不需要抢夺也能出）：

| 掉落物 | 数量 | 概率 |
| --- | --- | --- |
| 电路碎肉 | 1–2 + 抢夺 | 必掉 |
| 电路猪肉 | 1–2 + 抢夺 | 必掉 |
| 虚无残渣 | 1 | 55% |
| 猎手骨 | 1 | 30% |
| 空无之眼 | 1 | 25% |
| 破碎之心 | 1 | 12% |

它不引用 TBS 的任何贴图、模型或类。贴图是本模组自己画的（原版人形 UV 布局），所以既不会碰上 TBS 的授权问题，也不会因为 TBS 更新而失效。

---

## 它出现时会发生什么

| 时机 | 表现 |
| --- | --- |
| 它刷出来 | 渲染距离被压到 **2 区块**，视野只剩身边一圈 |
| 它被打死 | 全屏暗红 + 大字「它裂开了」+ 窗口抖动，持续 1 秒，然后渲染距离恢复 16 |
| 你被它打死 | 全屏突脸：一张脸糊满屏幕，2.5 秒，最后 0.6 秒淡出 |

渲染距离的恢复有三条路，任一条先到就复位：

1. 它被打死（1 秒后）
2. 你被它打死（6 秒后）
3. **90 秒硬超时**

第三条是保险：万一它在跟踪范围外死掉、客户端收不到死亡，不至于让你永久卡在 2 区块出不来。

> 恢复值是写死的 **16**。你平时如果用别的渲染距离，每次它都会覆盖成 16，得自己去设置里改回来。这个值在 `ClientEffects.NORMAL_DISTANCE` 里，想换直接改。

窗口抖动只在窗口模式下生效，全屏时 GLFW 改不了窗口位置，那一项会被静默跳过（不影响其它效果）。

---

## 物品

### 食材（7）

| 注册名 | 中文名 | 直接吃的效果 |
| --- | --- | --- |
| `circuit_flesh` | 电路碎肉 | 2 饥饿，反胃 5s |
| `circuit_pork` | 电路猪肉 | 4 饥饿，反胃 4s |
| `false_villager_meat` | 伪村民肉 | 3 饥饿，饥饿 10s |
| `null_residue` | 虚无残渣 | 不能吃 |
| `void_eye` | 空无之眼 | 不能吃 |
| `broken_heart` | 破碎之心 | 不能吃 |
| `hetzer_bone` | 猎手骨 | 不能吃 |

### 料理（11）

| 注册名 | 中文名 | 饥饿 | 效果 |
| --- | --- | --- | --- |
| `circuit_stew` | 电路炖菜 | 8 | 反胃 8s |
| `null_soup` | 虚无浓汤 | 6 | 失明 5s |
| `eye_soup` | 凝视之汤 | 7 | 夜视 60s + 缓慢 II 8s |
| `broken_steak` | 破碎牛排 | 10 | 生命提升 II 30s + 饥饿 II 20s |
| `false_villager_sandwich` | 伪村民三明治 | 9 | 无 |
| `bone_broth` | 猎手骨汤 | 5 | 力量 30s |
| `void_jelly` | 虚空果冻 | 4 | 飘浮 4s |
| `glitch_cookie` | 乱码曲奇 | 2 | 反胃 6s + 速度 10s |
| `nulled_tea` | 归零茶 | 3 | 抗性提升 20s + 缓慢 5s |
| `circuit_bread_slice` | 电路面包片 | 5 | 无 |
| `watched_stew` | 受注视的炖菜 | 12 | 失明 6s + 反胃 II 10s + 生命提升 III 60s |

所有效果都只用原版 `MobEffect`，没有自定义药水效果，所以不会和其它模组的药水逻辑打架。

---

## 配方（14 条）

### 砧板（需要农夫乐事，刀）

| 输入 | 产出 |
| --- | --- |
| 电路猪肉 | 2 × 电路碎肉 |
| 空无之眼 | 2 × 虚无残渣 |
| 破碎之心 | 2 × 虚无残渣 |

### 锅（需要农夫乐事）

| 材料 | 产出 | 时间 |
| --- | --- | --- |
| 电路碎肉 ×2 + 胡萝卜 + 土豆 | 电路炖菜 | 200 |
| 虚无残渣 ×2 + 土豆 | 虚无浓汤 | 200 |
| 空无之眼 + 虚无残渣 + 胡萝卜 | 凝视之汤 | 200 |
| 猎手骨 + 虚无残渣 + 土豆 | 猎手骨汤 | 200 |
| 伪村民肉 ×2 + 电路碎肉 + 虚无残渣 | 受注视的炖菜 | 300 |

### 熔炉

| 输入 | 产出 |
| --- | --- |
| 电路碎肉 | 破碎牛排（0.35 经验） |

### 工作台（不需要任何前置，只用原版材料）

| 配方 | 产出 |
| --- | --- |
| 面包 / 伪村民肉 / 面包（竖排） | 伪村民三明治 |
| 小麦 ×2 + 虚无残渣 + 糖（无序） | 乱码曲奇 ×8 |
| 玻璃瓶 + 虚无残渣 + 糖（无序） | 归零茶 |
| 虚无残渣 ×2 + 黏液球 + 糖（无序） | 虚空果冻 ×2 |
| 面包 + 电路碎肉（无序） | 电路面包片 ×2 |

砧板（`farmersdelight:cutting`）和锅（`farmersdelight:cooking`）的配方直接使用农夫乐事的原生格式，**没有**再套 `forge:conditional` —— 在 1.20.1 上两者一起用会导致整条配方被静默丢弃。没装农夫乐事时，这两类配方会因为找不到配方类型而被跳过，日志里只会有一条提示，不影响启动。

---

## 兼容性

- **ID 冲突**：所有注册名都在 `tbsdelight:` 命名空间下，和 `farmersdelight:`、`thebrokenscript:`、`minecraft:` 无任何重叠。
- **可选依赖**：`mods.toml` 里农夫乐事和 TBS 都标了 `mandatory=false`，缺席不影响启动。
- **创造模式物品栏**：独立页签「TBS 乐事」，不挤占农夫乐事的页签。

---

## 构建

```bat
set JAVA_HOME=C:\Users\<你>\AppData\Roaming\.minecraft\runtime\java-runtime-beta
gradlew.bat build
```

产物在 `build/libs/tbsdelight-1.2.0.jar`。

### 关于依赖下载

ForgeGradle 6.x 的坐标是 `net.minecraftforge.gradle:ForgeGradle`，**用精确版本号**（本工程用 `6.0.53`）。
不要用 `[6.0,6.2)` 这种版本范围 —— 它需要请求 `maven-metadata.xml`，而那个文件在 Forge 官方 maven 上会超时 60 秒以上，
在国内网络下会让构建卡死很久。本工程已经把 ForgeGradle 用 `buildscript { classpath }` 的方式引入，
仓库顺序是 Cleanroom 镜像优先、Forge 官方次之。

---

## 测试前提

要吃 TBS 的怪物，需要 **1.20.1 Forge 版的 The Broken Script**。
当前实测用的是 `SAFE-TheBrokenScript-1.9.3+community.jar`（1.9.3 是 1.20.1 的最后一版），前置 GeckoLib 4.7.2 与 Kotlin for Forge 4.12.0 已装在同一个 mods 目录。
`versions\破碎的脚本\mods` 里那份 `thebrokenscript-1.10.1+mc1.21.1` 是 NeoForge 1.21.1 的，**不能**用在 1.20.1 上。

只测本模组本身（物品、配方、创造页签）不需要 TBS，装进任意 1.20.1 Forge 实例即可。

---

## 许可

源码公开，但**不是开源项目**。

- **可以**：下载 jar 自己玩、Fork 提 PR、在视频或直播里展示
- **不可以**：重新分发（打包进整合包、转网盘、镜像站）、商用

完整条款见 `LICENSE`。

本项目不包含 The Broken Script 与 Farmer's Delight 的任何代码或美术资源。
两者都是运行时可选依赖，版权归各自作者。

---

## 从源码构建

```bat
set JAVA_HOME=<你的 JDK 17>
gradlew.bat build
```

产物在 `build/libs/tbsdelight-1.2.0.jar`。

> `build.gradle` 里有一条 `maven { url = uri('local-maven') }`，是给离线环境准备的
> 本地 Forge userdev 缓存。目录不存在时 Gradle 会直接跳过，联网环境不需要它。
> 如果你的构建卡在 `Downloading net.minecraftforge:forge:...:userdev`，
> 说明到 Forge maven 的网络不通，需要自己把 userdev jar 放进 `local-maven/`。
