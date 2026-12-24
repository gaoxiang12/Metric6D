<div align="center">

# Metric6D

**毫米级精度零样本 6DoF 物体感知与实时追踪框架**

[English](README.md) | **简体中文**

[![6D Det Classic RGB: #1 (72.2 AP)](https://img.shields.io/badge/6D%20Det%20Classic%20RGB-%231%20%2872.2%20AP%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/)
[![6D Det Classic RGB-D: 84.1 AP (Zero-Train)](https://img.shields.io/badge/6D%20Det%20Classic%20RGB--D-84.1%20AP%20%28Zero--Train%29-3498DB.svg)](https://bop.felk.cvut.cz/method_info/2087/)
[![6D Det Industrial: #2 (88.6 AP)](https://img.shields.io/badge/6D%20Det%20Industrial-%232%20Overall%20%2888.6%20AP%29-2ECC71.svg)](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-industrial/None/)
[![XYZ-IBD: #1 Overall (91.0 AP)](https://img.shields.io/badge/XYZ--IBD-%231%20Overall%20%2891.0%20AP%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/xyz-ibd/None/)
<br/>
[![2D Det Classic: #1 (80.2 / 75.6 AP)](https://img.shields.io/badge/2D%20Det%20Classic-%231%20%2880.2%20%2F%2075.6%20AP%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-classic-core/None/)
[![2D Det Industrial: #1 (85.4 AP)](https://img.shields.io/badge/2D%20Det%20Industrial-%231%20%2885.4%20AP%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-industrial/None/)
[![2D Seg Classic: #1 (70.4 / 59.3 AP)](https://img.shields.io/badge/2D%20Seg%20Classic-%231%20%2870.4%20%2F%2059.3%20AP%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/segmentation-unseen-bop23/bop-classic-core/None/)
[![6D Loc Classic RGB: #1 (72.2 AR)](https://img.shields.io/badge/6D%20Loc%20Classic%20RGB-%231%20%2872.2%20AR%29-F5B041.svg)](https://bop.felk.cvut.cz/leaderboards/pose-localization-unseen-bop23/bop-classic-core/None/)
<br/>
[![Code License: MIT](https://img.shields.io/badge/Code%20License-MIT-green.svg)](#开源协议)
[![Weights License: DINOv3](https://img.shields.io/badge/Weights-DINOv3%20License-blue.svg)](#开源协议)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](#安装与环境配置)

*基于任意未见 3D CAD 模型的零样本 6DoF 物体位姿估计与单目视频实时追踪系统，覆盖工业密集料箱与日常桌面场景——仅需纯 RGB 输入（单视图 / 多视图），并可选零训练 RGB-D 几何精修。*

</div>

---

## 最新进展 · BOP Challenge 官方测试集登榜亮点

> **BOP Challenge 官方 6 大隐藏测试集榜单成绩全面上线（`2026-12`，[bop.felk.cvut.cz](https://bop.felk.cvut.cz/)）：** 在**纯光追合成 RGB 训练**（零 BOP 真实图、零 `train_pbr`、零深度传感器、零逐物体微调）下，**同一份 `Metric6D.pt` 权重**横跨 **6D 检测、6D 定位、2D 检测与 2D 分割**四大任务全面刷新官方 SOTA：
>
> - **🥇 [BOP-Classic-Core 6D 检测](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/) · 纯 RGB 总榜 #1 & 零训练 RGB-D 杀入前十：**
>   - **[Metric6D（单视图纯 RGB）](https://bop.felk.cvut.cz/method_info/2077/)（`72.2 AP_Core`，`8.6 s`）：** 7/7 严格仅用单视图纯 RGB 登顶**纯 RGB 总榜 #1**，反超 CoRL 2026 `3PTv2`（`70.2`，**`+2.0`**）、CVPR 2026 `3PT-Pose`（`68.9`，**`+3.3`**）与原单视图纯 RGB 榜首 `Co-op`（`60.6`，**`+11.6`**）。
>   - **[Metric6D（零训练 RGB-D 多视图）](https://bop.felk.cvut.cz/method_info/2087/)（`84.1 AP_Core`，`全榜 #9`，`16.7 s`）& [单视图](https://bop.felk.cvut.cz/method_info/2080/)（`83.1 AP_Core`，`全榜 #12`，`17.5 s`）：** 复用**同一份纯 RGB 权重、零 RGB-D 重训**（仅推理期启用 `--use-depth`），即超越 `FreeZeV2.2`（`83.3`）、`WAPR.v2 Default`（`83.3`）与 `FRTPose.v1`（`82.4`）等有训练 RGB-D 方案。
> - **🥇 [XYZ-IBD](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/xyz-ibd/None/) 全榜世界 #1（`91.0 AP`）& 🥈 [BOP-Industrial 6D 检测](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-industrial/None/) 总榜 #2（`88.6 AP_Industrial`）：** **[Metric6D（多视图纯 RGB）](https://bop.felk.cvut.cz/method_info/2081/)** 斩获 `XYZ-IBD` 全模态世界第一（`91.0` vs. `3PTv2 90.2`、`3PT-Pose 81.6`、最强 RGB-D `SAM-FP 76.5`），总榜反超 CVPR 2026 `3PT-Pose`（`88.1`）并**力压工业榜全部 RGB-D 方案**（超 RGB-D 第一 `FRTPose-WAPR.v2` `83.4` 达 **`+5.2 AP` 且提速 5.0×**，超 `FoundationPose` **`+39.1 AP`**）。
> - **🥇 BOP 2D 检测双榜世界第一（[Classic-Core](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-classic-core/None/) & [Industrial](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-industrial/None/)，`2026-12-23`）：** 直接基于同一套 6D CAD 位姿投影生成 Amodal 2D 框：
>   - **BOP-Classic-Core：** 包揽**全榜 #1 `80.2 AP_Core`**（[零训练 RGB-D](https://bop.felk.cvut.cz/method_info/2080/)，超原 #1 `3PTv2 68.2` **`+12.0 AP`**）与**全榜 #2 / 纯 RGB #1 `75.6 AP_Core`**（[单视图纯 RGB](https://bop.felk.cvut.cz/method_info/2077/)，超 `3PTv2` **`+7.4 AP`**、超 `SD 66.2` **`+9.4 AP`**），**7/7 全集全面超越既往全部方法**。
>   - **BOP-Industrial：** 登顶**全榜 #1 `85.4 AP_Industrial`**（[多视图纯 RGB](https://bop.felk.cvut.cz/method_info/2081/)：`IPD 93.0`、`XYZ-IBD 90.0`、`ITODD-MV 73.4`），领先原 #1 `3PTv2`（`70.7`）**`+14.7 AP`**、领先 RGB-D 第一 `CadGeoH2-MVMax-v5`（`60.7`）**`+24.7 AP`**，**3/3 全集横扫第一**。
> - **🥇 [BOP-Classic-Core 2D 分割](https://bop.felk.cvut.cz/leaderboards/segmentation-unseen-bop23/bop-classic-core/None/) 包揽全榜 #1 & #2（`2026-12-23`）：** 直接基于同一套 6D 位姿做遮挡裁剪渲染输出 Modal 掩码，斩获**全榜 #1 `70.4 AP_Core`**（[零训练 RGB-D](https://bop.felk.cvut.cz/method_info/2080/)，超原 #1 `SPOT / 3PTv2 56.9` **`+13.5 AP`**、超原 RGB-D 第一 `CLON 54.3` **`+16.1 AP`**，**7/7 全集横扫第一**）与**全榜 #2 / 纯 RGB #1 `59.3 AP_Core`**（[单视图纯 RGB](https://bop.felk.cvut.cz/method_info/2077/)，超 `SPOT / 3PTv2` **`+2.4 AP`**）。
> - **🥇 [BOP-Classic-Core 6D 定位（`AR`）](https://bop.felk.cvut.cz/leaderboards/pose-localization-unseen-bop23/bop-classic-core/None/) 纯 RGB #1 & 零训练 RGB-D 前十（`2026-12-23`）：** 直接复用盲 6D 检测结果按目标数筛选，斩获**纯 RGB 总榜 #1 `72.2 AR_Core`**（[单视图纯 RGB](https://bop.felk.cvut.cz/method_info/2077/)，7/7 全集领先原纯 RGB 第一 `Co-op 68.2` **`+4.0 AR`**）与**全榜 #10 `83.1 AR_Core`**（[零训练 RGB-D](https://bop.felk.cvut.cz/method_info/2080/)，`16.6 s`）——零 RGB-D 训练即反超 `LingBot-PoseV2(MUSE)`（`83.0`）与 `SRTP-FoundationPose-Unseen`（`82.9`，`125.8 s`，**慢 7.6×**）。
> - **📦 推理与评测代码现已开源：** 统一的 `metric6d` 网络架构、BOP 单视图 / 多视图 / 零训练 RGB-D 官方复现流程、手机单目视频追踪 Demo CLI 以及与官方榜单比特级一致的 `Metric6D.pt` 纯推理权重（`1.43 GB`）使用说明见下方。

---

## 演示视频（Demo Showcase）

以下全部演示均基于**未见 3D CAD 模型**与**纯 RGB 输入（无深度传感器、无逐物体微调）**实测生成。点击动图预览或下方链接即可观看 / 下载完整 1080p MP4 视频。

### 1. 全 13 个 BOP 基准数据集 · 无深度 360° 空间环绕揭秘

<p align="center">
  <a href="https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/metric6d_all13_datasets_orbit_demo.mp4">
    <img src="assets/demos/metric6d_all13_datasets_orbit_preview.webp" alt="Metric6D 全 13 个 BOP 基准 360° 空间环绕演示" width="100%" />
  </a>
</p>

- **全集覆盖：** 单套纯 RGB 零样本流水线覆盖全部 **13 个 BOP 基准数据集**——**BOP-Industrial**（`XYZ-IBD`、`IPD`、`ITODD-MV`）、**BOP-Classic-Core**（`ITODD`、`T-LESS`、`HB`、`IC-BIN`、`LM-O`、`YCB-V`、`TUD-L`）以及 **BOP-H3**（`HOPE`、`HANDAL`、`HOT3D`）。
- **亮点表现：** 37/37 密集互锁金属星形齿轮全量检出（中位 MSSD `1.04 mm`）、9/9 亚毫米工业支架（`0.70 mm`）、高反光金属三通阀（`0.85 mm`）、无纹理机械零件，以及杂乱日常桌面与第一视角场景。
- **完整 1080p 视频（2 分 07 秒）：** [观看 / 下载 `metric6d_all13_datasets_orbit_demo.mp4`](https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/metric6d_all13_datasets_orbit_demo.mp4)（[在仓库中查看](assets/demos/metric6d_all13_datasets_orbit_demo.mp4)）

---

### 2. 6 瓶同款半透明饮料 · 水平瓶盖搭桥与双层 3D 堆叠追踪（手机纯 RGB）

<p align="center">
  <a href="https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/six_bottles_ar_overlay.mp4">
    <img src="assets/demos/six_bottles_ar_overlay_preview.webp" alt="Metric6D 6 瓶同款半透明饮料双层 3D 堆叠追踪演示" width="100%" />
  </a>
</p>

- **测试条件：** 45 秒连续手机单目 RGB 实拍，**6 瓶完全相同的半透明东方树叶**（`B1`–`B6`）经手持实时搬移、横置与叠放，完整覆盖 5 个连续阶段。
- **亮点表现：** 6 实例零样本同时锁定 → 空中 90° 翻转与双瓶水平瓶盖对顶搭桥 → 强手部及瓶身互遮挡重连恢复 → 竖直瓶盖对顶搭建 `3×2` 双层 3D 瓶塔 → 多角度环绕移动保持全实例稳定贴合。
- **完整 1080p 视频（45 秒）：** [观看 / 下载 `six_bottles_ar_overlay.mp4`](https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/six_bottles_ar_overlay.mp4)（[在仓库中查看](assets/demos/six_bottles_ar_overlay.mp4)）

---

### 3. 商超冷柜 9 瓶同款饮品 · 对称锁偏航多实例追踪与 3D 环绕重建（手机纯 RGB）

<p align="center">
  <a href="https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/jasmine_honey_tea_9obj_6dof_yawlock_demo.mp4">
    <img src="assets/demos/jasmine_honey_tea_9obj_6dof_yawlock_preview.webp" alt="Metric6D 冷柜 9 瓶同款饮品多实例追踪与 3D 环绕重建" width="100%" />
  </a>
</p>

- **测试条件：** 手机手持单目 RGB 拍摄冷柜内紧密排布的 **9 瓶同款圆柱半透明茉莉蜜茶**（含反光玻璃/金属柜体与强互遮挡）。
- **亮点表现：** 首帧 `9/9` 同款实例零样本初始化，在货架静止状态下启用 Swing-Twist 对称偏航锁定、手持拿起时动态解锁自旋，并于片尾通过无深度 3D 虚拟相机环绕真实还原 3D 空间布局（8 瓶直立 + 1 瓶横放）。
- **完整 1080p 视频（30 秒）：** [观看 / 下载 `jasmine_honey_tea_9obj_6dof_yawlock_demo.mp4`](https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/jasmine_honey_tea_9obj_6dof_yawlock_demo.mp4)（[在仓库中查看](assets/demos/jasmine_honey_tea_9obj_6dof_yawlock_demo.mp4)）

---

### 4. 手机单目高速手持翻转 6DoF 追踪与实时 3D 数字孪生

<p align="center">
  <a href="https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/oriental_leaf_fast_spin_6dof_demo.mp4">
    <img src="assets/demos/oriental_leaf_fast_spin_6dof_preview.webp" alt="Metric6D 手机单目高速手持翻转 6DoF 追踪与实时 3D 数字孪生" width="100%" />
  </a>
</p>

- **测试条件：** 未标定普通手机 30fps 单目 RGB 视频（无深度相机）+ 单个未见饮料瓶带纹理 3D 网格。
- **亮点表现：** 首帧零样本检测初始化，后续帧纯位姿连续追踪；在高速端到端翻滚、轴向疾转（峰值角速度 `796 °/s`）、剧烈运动模糊与手部遮挡下实现 **`375 / 375` 全程锁死、0 对称跳变**，右侧实时同步呈现 3D 数字孪生。
- **完整 1080p 视频（13 秒）：** [观看 / 下载 `oriental_leaf_fast_spin_6dof_demo.mp4`](https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/oriental_leaf_fast_spin_6dof_demo.mp4)（[在仓库中查看](assets/demos/oriental_leaf_fast_spin_6dof_demo.mp4)）

---

### 5. 手机单目多物体桌面 6DoF 追踪与手部遮挡处理

<p align="center">
  <a href="https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/desk_tea_and_bell_demo.mp4">
    <img src="assets/demos/desk_tea_and_bell_preview.webp" alt="Metric6D 多物体桌面 6DoF 追踪演示" width="100%" />
  </a>
</p>

- **测试条件：** 手持手机在杂乱办公桌面移动拍摄，包含**多个同款实例**（3 瓶东方树叶）与不同物体（桌面按铃）。
- **亮点表现：** 单目纯 RGB 同时完成多实例零样本初始化、连续 6DoF 追踪、手部遮挡自动隐退恢复以及实时 3D 数字孪生画中画与结尾 360° 场景重建展示。
- **完整 1080p 视频（21 秒）：** [观看 / 下载 `desk_tea_and_bell_demo.mp4`](https://github.com/gaoxiang12/Metric6D/raw/main/assets/demos/desk_tea_and_bell_demo.mp4)（[在仓库中查看](assets/demos/desk_tea_and_bell_demo.mp4)）

---

## 核心特性

- **毫米级纯 RGB 零样本感知：** 结合零样本 `SAM 3 + DINOv3` 前端、紧致极线多视图 3D 三角化与定向 3D NMS、真 UV 纹理可微渲染，以及带校准打分头的迭代密集对应 ViT-L/16 精修网络。
- **单视图 / 多视图 / 视频追踪一体化：** 同一套模型无缝支持工业多相机料箱分拣、日常单视图 6D 检测与带高速运动学前瞻的单目视频 Detect-and-Track。
- **零训练 RGB-D 扩展（`--use-depth`）：** 提供可选的纯 PyTorch GPU 几何精修模块（遮挡门控射线保持深度对齐、RGB 视线线性锚定 Point-to-Plane ICP 与遮挡感知深度重打分），无需任何 RGB-D 重新训练。
- **百万级光追合成训练管线：** 基于 27,874 个多源 3D CAD 资产构建约 98 万帧多视角物理光追场景，覆盖工业暗光反光料箱、同款紧密堆叠与日常杂乱桌面。

---

## BOP Challenge 官方测试集榜单成绩

> 以下榜单成绩均同步自 **[bop.felk.cvut.cz](https://bop.felk.cvut.cz/)** 官方隐藏测试集评测（`2026-12-24`），全部基于**同一份纯 RGB 合成训练权重 `Metric6D.pt`**（零 BOP 真实/PBR 训练图、零测试物体 CAD 重叠、零 RGB-D 重训、零逐物体微调），`AP` / `AR` 均以百分制列示。

### 总览 · 单份权重横扫 BOP 6 大官方榜单

| BOP 赛道与基准 | Metric6D 提交项 | 模态 | 官方成绩 | 官方排名亮点 |
| :--- | :--- | :---: | :---: | :--- |
| **[6D 检测 · BOP-Industrial](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-industrial/None/)** | [Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/) | 纯 RGB（多视） | **`88.6 AP`** | 🥈 **全榜 #2** · 🥇 **`XYZ-IBD` 世界 #1（`91.0`）** · 力压全部 RGB-D |
| **[6D 检测 · BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/)** | [Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/) | 纯 RGB（单视） | **`72.2 AP`** | 🥇 **纯 RGB #1**（7/7 单视图纯 RGB 全满贯） |
| **[6D 检测 · BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/)** | [Metric6D (RGB-D, MV / SV)](https://bop.felk.cvut.cz/method_info/2087/) | RGB-D<sup>\*</sup> | **`84.1 / 83.1 AP`** | 🔥 **全榜 #9 / #12**（零 RGB-D 训练，超 `FreeZeV2.2 83.3`） |
| **[2D 检测 · BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-classic-core/None/)** | [Metric6D (RGB-D / RGB, SV)](https://bop.felk.cvut.cz/method_info/2080/) | RGB-D<sup>\*</sup> / 纯 RGB | **`80.2 / 75.6 AP`** | 🥇🥈 **包揽全榜 #1 & #2**（超原 #1 `3PTv2 68.2` `+12.0 / +7.4`） |
| **[2D 检测 · BOP-Industrial](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-industrial/None/)** | [Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/) | 纯 RGB（多视） | **`85.4 AP`** | 🥇 **全榜 #1**（超原 #1 `3PTv2 70.7` `+14.7`，3/3 全集横扫） |
| **[2D 分割 · BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/segmentation-unseen-bop23/bop-classic-core/None/)** | [Metric6D (RGB-D / RGB, SV)](https://bop.felk.cvut.cz/method_info/2080/) | RGB-D<sup>\*</sup> / 纯 RGB | **`70.4 / 59.3 AP`** | 🥇🥈 **包揽全榜 #1 & #2**（超原 #1 `SPOT / 3PTv2 56.9` `+13.5 / +2.4`） |
| **[6D 定位 · BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/pose-localization-unseen-bop23/bop-classic-core/None/)** | [Metric6D (RGB / RGB-D, SV)](https://bop.felk.cvut.cz/method_info/2077/) | 纯 RGB / RGB-D<sup>\*</sup> | **`72.2 / 83.1 AR`** | 🥇 **纯 RGB #1**（超 `Co-op` `+4.0`）· 🔥 **RGB-D 全榜 #10** |

*<sup>\*</sup>零训练 RGB-D（`--use-depth`）：完全复用同一份纯 RGB `Metric6D.pt` 权重，仅在推理端叠加几何深度精修。*

---

### 1. 6D 检测 · BOP-Industrial（`全榜 #2` · `XYZ-IBD 世界 #1`）

实时官方榜单：**[BOP-Industrial](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-industrial/None/)** | 官方提交页：**[Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/)**

| 排名 | 方法 | 模态 | 视角 | **`AP_Industrial`** | `IPD` | `XYZ-IBD` | `ITODD-MV` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `#1` | `3PTv2` *(CoRL 2026)* | RGB | 多视图 | `91.6` | `98.5` | `90.2` | `86.0` | `19.8 s` |
| **`#2`** | **[Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/)（Ours）** | **RGB** | **多视图** | **`88.6`** | **`97.5`** | **`91.0` (#1)** | `77.2` | `32.6 s` |
| `#3` | `3PT-Pose` *(CVPR 2026)* | RGB | 多视图 | `88.1` | `98.4` | `81.6` | `84.4` | `30.5 s` |
| `#4` | `3PT-Pose-Industrial (IPT)` | RGB | 多视图 | `85.0` | `92.3` | `79.2` | `83.3` | `515.8 s` |
| `#5` | `FRTPose-WAPR.v2 (Multi View)` *（RGB-D #1）* | RGB-D | 多视图 | `83.4` | `92.6` | `74.4` | `83.1` | `161.5 s` |
| `#7` | `AlignPose` | RGB | 多视图 | `74.4` | `79.8` | `66.5` | `76.8` | — |
| `#10` | `FreeZeV2.2` | RGB-D | 单视图 | `61.7` | `43.9` | `63.6` | `77.5` | `16.8 s` |
| `#13` | `SAM-6D (SAM)` | RGB-D | 单视图 | `52.9` | `41.5` | `57.8` | `59.5` | `2.9 s` |
| `#15` | `FoundationPose (CNOS-SAM)` | RGB-D | 单视图 | `49.5` | `40.8` | `56.4` | `51.2` | `21.8 s` |

- **`XYZ-IBD` 全模态世界 #1（`91.0 AP`，`MSSD 91.3` / `MSPD 90.8`）：** 超越官方榜单全部 RGB 与 RGB-D 方法（领先 `3PTv2` `+0.8`、领先 `3PT-Pose` `+9.4`、领先最强 RGB-D `SAM-FP 76.5` `+14.5`、领先 `FRTPose-WAPR.v2` `+16.6`）。
- **无深度纯 RGB 全面反超所有 RGB-D 方法：** 相比工业榜 RGB-D 第一名 `FRTPose-WAPR.v2 (Multi View)` 精度高 **`+5.2 AP`** 且速度快 **5.0×**（`32.6 s` vs. `161.5 s`），分别领先 `FreeZeV2.2` **`+26.9 AP`** 与 `FoundationPose` **`+39.1 AP`**。
- **毫米级高精度参考（`AP-mm`，2–20 mm）：** 同套权重在本地 BOP-Industrial 全量 `val` 集（892 帧 / 20,621 GT）达到 **`83.96 AP-mm`**（`IPD 91.87` / `XYZ-IBD 80.49` / `ITODD-MV 79.52`）及 `90.69 AP_Industrial`。

---

### 2. 6D 检测 · BOP-Classic-Core（`纯 RGB #1` · `零训练 RGB-D 全榜前十`）

#### 2a. 纯 RGB 榜单（`纯 RGB 总榜 #1` · `7/7 全集单视图纯 RGB #1`）

实时官方榜单：**[BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/)** | 官方提交页：**[Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/)**

| RGB 排名 | 方法 | 模态 | 视角 | **`AP_Core`** | `LM-O` | `T-LESS` | `TUD-L` | `IC-BIN` | `ITODD` | `HB` | `YCB-V` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`#1`** | **[Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/)（Ours）** | **RGB** | **单视图** | **`72.2`** | **`73.1` (#1)** | `73.9` *(单视 #1)* | **`85.1` (#1)** | **`61.2` (#1)** | `57.5` *(单视 #1)* | **`84.0` (#1)** | **`70.4` (#1)** | **`8.6 s`** |
| `#2` | `3PTv2` *(CoRL 2026)* | RGB | 多视图<sup>†</sup> | `70.2` | `66.4` | `68.4` | `78.0` | `49.3` | `86.0`<sup>†</sup> | `77.2` | `66.1` | — |
| `#3` | `3PT-Pose` *(CVPR 2026)* | RGB | 多视图<sup>†</sup> | `68.9` | `64.2` | **`77.5`** | `71.8` | `37.1` | `84.4`<sup>†</sup> | `79.6` | `67.5` | `9.0 s` |
| `#4` | `Co-op (F3DT2D, 5 Hypo)` | RGB | 单视图 | `60.6` | `63.7` | `61.6` | `65.8` | `46.7` | `50.4` | `73.2` | `62.6` | `8.7 s` |
| `#5` | `Co-op (CNOS, 1 Hypo)` | RGB | 单视图 | `57.7` | `61.5` | `58.8` | `64.1` | `40.9` | `46.5` | `72.7` | `59.2` | `6.4 s` |
| `#6` | `GigaPose+GenFlow (5 Hypo)` | RGB | 单视图 | `57.5` | `59.7` | `56.5` | `68.8` | `43.9` | `42.5` | `70.7` | `60.7` | `15.5 s` |
| `#9` | `GigaPose + GenFlow` | RGB | 单视图 | `50.4` | `55.4` | `43.6` | `60.8` | `35.3` | `36.7` | `66.8` | `54.6` | `4.7 s` |
| *对照* | *`FreeZeV2 (SAM6D, Coarse-to-Fine)`* | *RGB-D* | *单视图* | *`70.7`* | *`74.3`* | *`60.1`* | *`90.2`* | *`53.1`* | *`57.3`* | *`74.1`* | *`85.8`* | *`12.9 s`* |
| *对照* | *`Co-op (F3DT2D, Coarse, RGBD)`* | *RGB-D* | *单视图* | *`69.3`* | *`69.8`* | *`62.0`* | *`84.1`* | *`56.4`* | *`57.6`* | *`74.6`* | *`80.8`* | *`0.9 s`* |

- **严格单视图纯 RGB 登顶总榜第一：** <sup>†</sup>`3PTv2`（`70.2`）与 `3PT-Pose`（`68.9`）在 `ITODD` 列提交的是多视图 `ITODD-MV` 成绩（`86.0` / `84.4`）；**Metric6D 全程 7 个数据集严格仅用单视图纯 RGB**，依然夺得**纯 RGB 总榜 #1（`72.2`）**——在其余 6 个单视图数据集上均值领先 `3PTv2` 高达 **`+7.05 AP`**（`74.62` vs. `67.57`），并较原严格单视图纯 RGB 榜首 `Co-op` 大幅提升 **`+11.6 AP`**！
- **7/7 单视图纯 RGB 全满贯 & 5/7 纯 RGB 总榜第一：** 在全部 7 个经典数据集上包揽单视图纯 RGB #1，并在 `LM-O`（较 `3PTv2` `+6.7`）、`TUD-L`（`+7.1`）、`IC-BIN`（较 `3PTv2` `+11.9` / 较 `3PT-Pose` `+24.1`）、`HB`（较 `3PT-Pose` `+4.4`）与 `YCB-V`（较 `3PT-Pose` `+2.9`）5 项刷新纯 RGB 榜单历史新高。
- **纯 RGB 越级超越多款 RGB-D 基线：** 仅凭单帧 RGB（`72.2`，`8.6 s/f`）即超越官方榜单上多款使用深度图的 RGB-D 方法（如 `FreeZeV2 Coarse-to-Fine 70.7`、`Co-op RGB-D 69.3`、`GigaPose+GenFlow RGB-D 56.7`）。

#### 2b. 零训练 RGB-D 扩展（`--use-depth`，官方隐藏测试集已核验上线）

实时官方榜单：**[BOP-Classic-Core](https://bop.felk.cvut.cz/leaderboards/pose-detection-unseen-bop24/bop-classic-core/None/)** | 官方提交页：**[Metric6D (RGB-D, Multi-View)](https://bop.felk.cvut.cz/method_info/2087/)** & **[Metric6D (RGB-D, Single-View)](https://bop.felk.cvut.cz/method_info/2080/)**

**复用同一份纯 RGB ViT-L/16 权重、零 RGB-D 重训**（仅推理期开启 `--use-depth` 几何深度精修），即在官方隐藏测试集直接跻身全模态 **Top 10**（单帧仅 `16.7–17.5 s`）：

| 全榜排名 | 方法 | 是否经 RGB-D 训练 | **`AP_Core`** | `LM-O` | `T-LESS` | `TUD-L` | `IC-BIN` | `ITODD` | `HB` | `YCB-V` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `#1` | `Auto-6DPose` | 是 | `87.3` | `82.4` | `86.4` | `98.8` | `74.1` | `87.6` | `89.1` | `92.5` | `118.9 s` |
| `#2` | `CIPE-6D++ (Multi 2D Det)` | 是 | `86.0` | `80.9` | `83.7` | `98.2` | `76.5` | `82.3` | `89.4` | `90.8` | `35.8 s` |
| `#3` | `FRTPose-WAPR.v2 (Multi 2D Det)` | 是 | `85.6` | `82.0` | `83.1` | `97.8` | `75.9` | `79.0` | `89.6` | `91.8` | `193.8 s` |
| `#4` | `WAPR.v2 (Multi 2D Det)` | 是 | `85.3` | `80.7` | `82.5` | `98.7` | `75.0` | `82.2` | `88.7` | `89.6` | `50.8 s` |
| **`#9`** | **[Metric6D (RGB-D, Multi-View<sup>†</sup>)](https://bop.felk.cvut.cz/method_info/2087/)（Ours）** | **否（零训练）** | **`84.1`** | `80.7` | **`84.5`** | `96.7` | `71.3` | `77.2`<sup>†</sup> | `86.7` | `91.7` | **`16.7 s`** |
| `#10` | `WAPR.v2 (Default Det)` | 是 | `83.3` | `78.8` | `82.9` | `95.7` | `70.9` | `77.6` | `86.3` | `91.1` | `43.1 s` |
| `#11` | `FreeZeV2.2` | 是 | `83.3` | `80.2` | `77.7` | `98.8` | `72.0` | `77.5` | `85.4` | `91.1` | `27.8 s` |
| **`#12`** | **[Metric6D (RGB-D, Single-View)](https://bop.felk.cvut.cz/method_info/2080/)（Ours）** | **否（零训练）** | **`83.1`** | `80.7` | **`84.3`** | `96.6` | `72.1` | `70.9` | `86.4` | `90.8` | **`17.5 s`** |
| `#13` | `FRTPose.v1` | 是 | `82.4` | `80.8` | `77.2` | `93.5` | `72.7` | `77.7` | `88.1` | `86.9` | `45.4 s` |
| `#14` | `FreeZeV2.1` | 是 | `82.3` | `79.7` | `75.1` | `99.1` | `69.6` | `76.9` | `85.3` | `90.5` | `37.3 s` |

- *<sup>†</sup>`Metric6D (RGB-D, Multi-View)` 在 `ITODD` 列采用多视图 `ITODD-MV`（与 `3PTv2` / `3PT-Pose` 口径一致），其余 6 集严格单视图；`Metric6D (RGB-D, Single-View)` 全部 7/7 集严格单视图。*
- **零训练超越多款有训练 RGB-D 基线：** 在零深度训练数据下超越 `WAPR.v2 (Default)`（`83.3`，`43.1 s`）、`FreeZeV2.2`（`83.3`，`27.8 s`）、`FRTPose.v1`（`82.4`，`45.4 s`）与 `FreeZeV2.1`（`82.3`，`37.3 s`），推理速度较头部多检测器 RGB-D 流水线快 **1.6–11.6×**。

---

### 3. 2D 检测（Model-based 2D Detection）· 双榜世界第一

> Amodal 2D 外接框直接由同一套 `Metric6D.pt` 预测的 6D CAD 位姿三维顶点投影得到，无需独立 2D 回归头。

#### 3a. BOP-Classic-Core 2D 检测（`包揽全榜 #1 & #2` · `7/7 全集横扫`）

实时官方榜单：**[BOP-Classic-Core 2D 检测](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-classic-core/None/)** | 官方提交页：**[Metric6D (RGB-D, SV)](https://bop.felk.cvut.cz/method_info/2080/)** & **[Metric6D (RGB, SV)](https://bop.felk.cvut.cz/method_info/2077/)**

| 排名 | 方法 | 模态 | **`AP_Core`** | `LM-O` | `T-LESS` | `TUD-L` | `IC-BIN` | `ITODD` | `HB` | `YCB-V` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`#1`** | **[Metric6D (RGB-D, Single-View)](https://bop.felk.cvut.cz/method_info/2080/)（Ours）** | **RGB-D<sup>\*</sup>** | **`80.2`** | **`71.5`** | **`80.0`** | **`94.2`** | **`71.7`** | **`66.8`** | **`87.0`** | **`90.4`** | `16.5 s` |
| **`#2`** | **[Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/)（Ours，纯 RGB #1）** | **RGB** | **`75.6`** | `69.5` | `76.3` | `87.6` | `67.3` | `60.1` | `85.9` | `82.3` | `8.6 s` |
| `#3` | `3PTv2` *(CoRL 2026)* | RGB | `68.2` | `61.6` | `66.9` | `83.4` | `56.0` | `56.4` | `79.6` | `73.2` | — |
| `#4` | `SD` | RGB | `66.2` | `66.6` | `62.5` | `73.0` | `59.6` | `46.6` | `80.9` | `74.2` | `0.9 s` |
| `#5` | `3PT-Detection (f.k.a. IPT)` | RGB | `58.0` | `57.6` | `52.1` | `66.8` | `44.2` | `51.5` | `68.5` | `65.3` | `7.5 s` |
| `#6` | `3PT-Detection (Nov 2025)` | RGB | `57.9` | `56.8` | `54.5` | `63.6` | `38.9` | `52.8` | `71.3` | `67.2` | `1.6 s` |
| `#7` | `CLON` *（原 RGB-D #1）* | RGB-D | `55.2` | `52.9` | `55.2` | `66.4` | `35.8` | `46.0` | `62.8` | `67.1` | `5.5 s` |
| `#8` | `MUSE` | RGB | `53.3` | `51.1` | `49.4` | `60.1` | `33.7` | `49.0` | `61.6` | `68.4` | `0.5 s` |

- **大幅断层领先既往 SOTA：** 零训练 RGB-D（**`80.2`**，**`+12.0 AP`**）与严格单视图纯 RGB（**`75.6`**，**`+7.4 AP`**）双双大幅超越原世界第一 `3PTv2`（`68.2`），且在**全部 7/7 经典数据集**上全面超越既往全部 RGB 与 RGB-D 方法。

#### 3b. BOP-Industrial 2D 检测（`全榜 #1` · `3/3 全集横扫`）

实时官方榜单：**[BOP-Industrial 2D 检测](https://bop.felk.cvut.cz/leaderboards/detection-unseen-bop23/bop-industrial/None/)** | 官方提交页：**[Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/)**

| 排名 | 方法 | 模态 | **`AP_Industrial`** | `IPD` | `XYZ-IBD` | `ITODD-MV` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`#1`** | **[Metric6D (RGB, Multi-View)](https://bop.felk.cvut.cz/method_info/2081/)（Ours）** | **RGB** | **`85.4`** | **`93.0`** | **`90.0`** | **`73.4`** | `32.6 s` |
| `#2` | `3PTv2` *(CoRL 2026)* | RGB | `70.7` | `74.5` | `82.6` | `54.9` | `1.4 s` |
| `#3` | `CadGeoH2-MVMax-v5` *（RGB-D #1）* | RGB-D | `60.7` | `62.6` | `61.6` | `58.0` | `4.9 s` |
| `#6` | `3PT-Detection (Nov 2025)` | RGB | `57.9` | `63.4` | `57.5` | `52.8` | `2.1 s` |
| `#8` | `SD` | RGB | `54.5` | `56.3` | `60.5` | `46.6` | `0.8 s` |
| `#9` | `SPOT` | RGB | `52.8` | `53.7` | `49.0` | `55.8` | `0.2 s` |
| `#13` | `SAM6D (SAM)` | RGB-D | `33.6` | `31.7` | `29.6` | `39.4` | `2.2 s` |

- **工业料箱基准领先 +14.7 AP 夺冠：** 包揽 **3/3 工业数据集全榜 #1**，较原第一 `3PTv2` 在 `IPD`、`XYZ-IBD`、`ITODD-MV` 分别领先 **`+18.5`**、**`+7.4`**、**`+18.5`**，领先最强 RGB-D 方法达 **`+24.7 AP`**。

---

### 4. 2D 分割（Model-based 2D Segmentation）· BOP-Classic-Core（`包揽全榜 #1 & #2`）

> Modal 可见区域掩码直接由同一份 `Metric6D.pt` 预测的 6D CAD 位姿经共享 Z-buffer 遮挡裁剪（RGB-D 模式下叠加实测深度遮挡剔除）渲染得到。

实时官方榜单：**[BOP-Classic-Core 2D 分割](https://bop.felk.cvut.cz/leaderboards/segmentation-unseen-bop23/bop-classic-core/None/)** | 官方提交页：**[Metric6D (RGB-D, SV)](https://bop.felk.cvut.cz/method_info/2080/)** & **[Metric6D (RGB, SV)](https://bop.felk.cvut.cz/method_info/2077/)**

| 排名 | 方法 | 模态 | **`AP_Core`** | `LM-O` | `T-LESS` | `TUD-L` | `IC-BIN` | `ITODD` | `HB` | `YCB-V` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`#1`** | **[Metric6D (RGB-D, Single-View)](https://bop.felk.cvut.cz/method_info/2080/)（Ours）** | **RGB-D<sup>\*</sup>** | **`70.4`** | **`59.6`** | **`71.4`** | **`85.8`** | **`60.8`** | **`54.4`** | **`78.7`** | **`82.2`** | `16.5 s` |
| **`#2`** | **[Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/)（Ours，纯 RGB #1）** | **RGB** | **`59.3`** | `46.0` | `60.3` | `73.5` | `44.6` | `46.3` | `71.3` | `72.9` | `8.6 s` |
| `#3` | `SPOT` | RGB | `56.9` | `49.9` | `57.2` | `60.1` | `43.8` | `46.7` | `68.7` | `72.2` | `0.1 s` |
| `#4` | `3PTv2` *(CoRL 2026)* | RGB | `56.9` | `49.3` | `57.2` | `69.7` | `42.7` | `46.4` | `68.7` | `64.2` | — |
| `#5` | `CLON` *（原 RGB-D #1）* | RGB-D | `54.3` | `48.8` | `53.5` | `61.9` | `46.5` | `36.3` | `64.0` | `69.3` | `5.5 s` |
| `#6` | `3PT-Segmentation` | RGB | `53.6` | `47.4` | `64.0` | `56.0` | `31.9` | `43.1` | `68.0` | `64.7` | — |
| `#7` | `MUSE` | RGB | `52.5` | `47.7` | `47.8` | `57.3` | `43.3` | `39.1` | `63.5` | `69.0` | `0.5 s` |

- **7/7 全集横扫第一（`70.4 AP_Core`）：** 结合深度遮挡门控的 6D CAD 渲染掩码超原世界第一 `SPOT / 3PTv2`（`56.9`）**`+13.5 AP`**、超原 RGB-D 第一 `CLON`（`54.3`）**`+16.1 AP`**；纯 RGB 版本（**`59.3`**）亦拿下**纯 RGB #1 / 全榜 #2**（超 `SPOT / 3PTv2` `+2.4 AP`，超 `3PT-Segmentation` `+5.7 AP`）。

---

### 5. 6D 定位（Model-based 6D Localization, `AR`, BOP23 ViVo）· BOP-Classic-Core（`纯 RGB #1` · `RGB-D #10`）

> 直接复用盲 6D 检测预测并按 `test_targets_bop19.json` 已知目标数筛选输出，零定位重跑、零 RGB-D 重训。

实时官方榜单：**[BOP-Classic-Core 6D 定位](https://bop.felk.cvut.cz/leaderboards/pose-localization-unseen-bop23/bop-classic-core/None/)** | 官方提交页：**[Metric6D (RGB-D, SV)](https://bop.felk.cvut.cz/method_info/2080/)** & **[Metric6D (RGB, SV)](https://bop.felk.cvut.cz/method_info/2077/)**

| 排名 | 方法 | 模态 | **`AR_Core`** | `LM-O` | `T-LESS` | `TUD-L` | `IC-BIN` | `ITODD` | `HB` | `YCB-V` | 单帧耗时 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `#1` | `LingBot-PoseV2 (Multi Det)` | RGB-D | `86.0` | `80.1` | `88.4` | `95.4` | `72.7` | `79.4` | `94.0` | `92.1` | `5.9 s` |
| `#2` | `CIPE-6D++-LODO (Multi 2D Det)` | RGB-D | `85.4` | `79.2` | `83.2` | `95.1` | `75.4` | `80.8` | `92.8` | `90.8` | `35.8 s` |
| `#3` | `CIPE-6D++ (Multi 2D Det)` | RGB-D | `85.2` | `79.1` | `84.0` | `95.1` | `75.6` | `79.6` | `92.5` | `90.6` | `35.8 s` |
| `#9` | `FreeZeV2.2` | RGB-D | `83.3` | `77.7` | `79.9` | `97.5` | `71.1` | `75.4` | `89.5` | `91.8` | `21.7 s` |
| **`#10`** | **[Metric6D (RGB-D, Single-View)](https://bop.felk.cvut.cz/method_info/2080/)（Ours）** | **RGB-D<sup>\*</sup>** | **`83.1`** | `78.3` | `84.3` | `94.7` | `72.7` | `71.0` | `89.7` | `91.2` | `16.6 s` |
| `#11` | `LingBot-PoseV2 (MUSE)` | RGB-D | `83.0` | `77.7` | `85.7` | `92.8` | `68.8` | `73.1` | `91.7` | `91.4` | `0.9 s` |
| `#12` | `SRTP-FoundationPose-Unseen` | RGB-D | `82.9` | `77.9` | `83.9` | `94.3` | `67.8` | `75.9` | `89.2` | `91.2` | `125.8 s` |
| `#13` | `FRTPose.v1` | RGB-D | `82.5` | `79.5` | `76.8` | `94.0` | `71.9` | `74.4` | `90.4` | `90.9` | `45.4 s` |
| **`#35`（纯 RGB #1）** | **[Metric6D (RGB, Single-View)](https://bop.felk.cvut.cz/method_info/2077/)（Ours）** | **RGB** | **`72.2`** | **`70.3`** | **`74.7`** | **`82.8`** | **`63.5`** | **`56.4`** | **`87.1`** | **`70.7`** | `8.6 s` |
| `#42`（纯 RGB #2） | `Co-op (F3DT2D, 5 Hypo)` | RGB | `68.2` | `67.5` | `68.2` | `76.7` | `58.9` | `50.6` | `85.6` | `69.7` | `3.9 s` |
| `#46`（纯 RGB #3） | `Co-op (CNOS, 5 Hypo)` | RGB | `65.8` | `65.5` | `64.8` | `72.9` | `54.4` | `49.1` | `85.0` | `68.9` | `4.2 s` |
| `#48`（纯 RGB #4） | `Co-op (CNOS, 1 Hypo)` | RGB | `64.0` | `64.2` | `63.5` | `71.7` | `51.2` | `47.3` | `83.2` | `67.0` | `1.7 s` |
| `#54`（纯 RGB #5） | `GigaPose+GenFlow (5 Hypo)` | RGB | `60.5` | `63.1` | `58.2` | `66.4` | `49.8` | `45.3` | `75.6` | `65.2` | `10.6 s` |

- **刷新纯 RGB 6D 定位历史纪录（`72.2 AR_Core`）：** 7/7 全集超越原纯 RGB 榜首 `Co-op (F3DT2D, 5 Hypo)`（`68.2`），总均值领先 **`+4.0 AR`**（`T-LESS +6.5`、`TUD-L +6.1`、`ITODD +5.8`、`IC-BIN +4.6`）。
- **零训练 RGB-D 杀入全榜前十（`83.1 AR_Core`）：** 在零 RGB-D 训练且未针对定位赛道重跑检测的条件下，超越 `LingBot-PoseV2(MUSE)`（`83.0`）、`SRTP-FoundationPose-Unseen`（`82.9`，`125.8 s`，**慢 7.6×**）与 `FRTPose.v1`（`82.5`）。

---

## 安装与环境配置

### 1. 基础环境与依赖

Metric6D 依赖 **Python >= 3.10**、**PyTorch（CUDA）** 以及用于 GPU 可微光栅化渲染的 **[`nvdiffrast`](https://github.com/NVlabs/nvdiffrast)**：

```bash
git clone https://github.com/gaoxiang12/Metric6D.git
cd Metric6D

# 1. 安装与本机 CUDA 匹配的 PyTorch（如 CUDA 12.x）
pip install torch torchvision

# 2. 安装 nvdiffrast（需要 CUDA toolkit 与 ninja）
pip install --no-build-isolation git+https://github.com/NVlabs/nvdiffrast.git

# 3. 以可编辑模式安装 metric6d（如需实时摄像头 Web Demo 请使用 `.[live]`）
pip install -e ".[live]"
```

### 2. 模型权重与冻结前端放置

将 `Metric6D.pt` 纯推理权重及冻结前端基础模型按如下目录放置（详见 [weights/README.md](weights/README.md)）：

```text
Metric6D/
├── weights/
│   ├── Metric6D.pt                      # Metric6D ViT-L/16 纯推理权重（1.43 GB，FP32）
│   └── Metric6D.pt.sha256               # 官方 SHA-256 校验文件
├── pretrained/
│   ├── dinov3-vitl16-pretrain-lvd1689m/ # 冻结 DINOv3 ViT-L/16（用于前端 CAD 检索）
│   └── sam3/                            # 冻结 SAM 3（用于零样本前景掩码提议）
└── datasets/                            # BOP 评测数据集（lmo, tless, ipd, xyzibd, itoddmv 等）
```

- **Metric6D 权重下载与校验（`Metric6D.pt`，`1.43 GB`）：** 从 [GitHub Releases (`v1.0.0`)](https://github.com/gaoxiang12/Metric6D/releases/tag/v1.0.0) 直接下载并校验完整性：
  ```bash
  curl -L -o weights/Metric6D.pt https://github.com/gaoxiang12/Metric6D/releases/download/v1.0.0/Metric6D.pt
  (cd weights && sha256sum -c Metric6D.pt.sha256)
  ```
  *（官方 SHA-256：`bdd4dfc0e968d16676d66bfc804eb6ed352da91478cd54550cecc7f9d60380a5`。）*
- **自定义路径环境变量：** 可随时通过 `METRIC6D_WEIGHTS`、`METRIC6D_PRETRAINED_DIR`、`METRIC6D_SAM3_DIR` 与 `METRIC6D_DATASETS_DIR` 指定外部目录。

---

## 官方 BOP Challenge 榜单结果一键复现

上方榜单中的全部官方结果均基于同一份 `weights/Metric6D.pt` 权重与 [configs/](configs/) 中的标准预设配置直接复现：

### 1. BOP-Classic-Core · 纯 RGB 总榜 #1（`72.2 AP_Core`，严格单视图）

```bash
# 单集评测示例（如 LM-O 官方 test 集）
python tools/eval_bop.py \
  --preset configs/bop_classic_rgb.yaml \
  --dataset lmo --split test \
  --weights weights/Metric6D.pt \
  --sha256 weights/Metric6D.pt.sha256 \
  --run-name Metric6D_lmo-test

# 全 7 集批量复现 + BOP 官方格式合规校验
METRIC6D_DATASETS_DIR=/path/to/bop_datasets bash scripts/eval_bop_classic_rgb.sh
```

### 2. BOP-Industrial · 全榜 #2（`88.6 AP`）& `XYZ-IBD` 世界 #1（`91.0 AP`）

```bash
# 单集评测示例（如 XYZ-IBD 官方 test 集，多视图纯 RGB）
python tools/eval_bop.py \
  --preset configs/bop_industrial_rgb.yaml \
  --dataset xyzibd --split test \
  --weights weights/Metric6D.pt \
  --run-name Metric6D_xyzibd-test

# 工业 3 集批量复现 + BOP 官方格式合规校验
METRIC6D_DATASETS_DIR=/path/to/bop_datasets bash scripts/eval_bop_industrial_rgb.sh
```

### 3. BOP-Classic-Core · 零训练 RGB-D 扩展（单视 `83.1` / 多视 `84.1 AP_Core`，复用同一份纯 RGB 权重）

```bash
# 100% 数据集无关统一配置（覆盖全部 7 个经典数据集）
python tools/eval_bop.py \
  --preset configs/bop_classic_rgbd.yaml \
  --dataset ycbv --split test \
  --weights weights/Metric6D.pt \
  --run-name Metric6D-RGBD_ycbv-test

# 全 7 集批量复现
METRIC6D_DATASETS_DIR=/path/to/bop_datasets bash scripts/eval_bop_classic_rgbd.sh
```

> **多卡分片加速与提交校验：** 可在多张 GPU 上传入 `--num-shards N --shard-index i --skip-metrics` 并行推理，再用 `python tools/merge_bop_shards.py` 合并计算全集 AP，并通过 `python tools/validate_bop_submission.py <csv_or_zip>` 校验 BOP24/25 提交规范。

---

## 交互式实时摄像头 6DoF 追踪与 3D 资产管理工作台（Live Demo）

接上任意普通 **纯 RGB 摄像头**（笔记本自带摄像头、普通 USB 摄像头或 Intel RealSense RGB 流——**无需深度相机**），即可在浏览器中浏览/导入 3D 物体，以影棚级 WebGL 发光轮廓 AR 叠加与实时 360° 3D 数字孪生进行 **30+ FPS 实时 6DoF 追踪**：

```bash
# 安装实时 Demo 依赖（FastAPI + Uvicorn + WebSockets）
pip install -e ".[live]"

# 启动 Web 工作台（仓库 assets/curated/ 已内置 8 件毫米级实拍 3D 资产，开箱即用）
python tools/live_demo.py serve \
  --host 127.0.0.1 --port 8000 \
  --weights weights/Metric6D.pt \
  --vram-profile auto
```

随后在 Chrome / Edge 打开 **`http://localhost:8000`** 即可体验（支持 **自动 Auto / 点击 Click / 零 SAM 3 引导框 Guide** 三种锁姿模式、6–8 GB 笔记本 BF16 低显存优化、遮挡后 70–200 ms 原位快速找回，以及 ModelScope / HuggingFace 远程资产按需拉取）。

📖 **完整读者操作说明**：[实时 Demo 中文操作指南（`docs/LIVE_DEMO_ZH.md`）](docs/LIVE_DEMO_ZH.md) | [English Guide（`docs/LIVE_DEMO.md`）](docs/LIVE_DEMO.md)

---

## 快速体验：离线单目视频追踪与 360° 空间环绕 Demo

支持对任意手机实拍视频/照片 + 未见 3D CAD 网格（`.glb` / `.obj` / `.ply` / `.stl`；米制模型加 `--mesh-scale 1000 --center-mesh`）一键运行零样本 6DoF 追踪与渲染：

```bash
# 1. 手机单目实时 6DoF 追踪 + 1080p 3D 数字孪生
#    （`--realtime` 启用跨物体合批 1-iter 追踪 + LM-First PnP：ViT-L/16 单物体 ~45–48 FPS，4–6 物体 ~23–26 FPS）
python tools/video_demo.py track \
  --video my_object.mp4 \
  --meshes object.glb --mesh-scale 1000 --center-mesh \
  --fov-deg 41 --prompts bottle "tea bottle" object \
  --realtime --fast-motion --layout dual_twin \
  --weights weights/Metric6D.pt \
  --output result/my_object_dual_twin.mp4

# 2. 单张实拍照片无深度 360° 空间环绕揭秘
python tools/video_demo.py orbit \
  --image desk.jpg --meshes object.glb --mesh-scale 1000 --center-mesh \
  --fov-deg 65 --orbit-mode full360 \
  --weights weights/Metric6D.pt \
  --output result/desk_orbit.mp4
```

### Python API 示例

```python
from metric6d import Metric6DPipeline, load_metric6d

model, cfg, step = load_metric6d("weights/Metric6D.pt", device="cuda")
```

### 仓库结构总览

```text
Metric6D/
├── assets/
│   ├── curated/             # 仓库内置 8 件毫米级精选实拍 3D 资产与缩略图（Live Demo 开箱即用）
│   └── demos/               # 1080p 演示视频与动图预览
├── configs/                 # BOP 官方复现预设（Classic 纯 RGB、Industrial 多视图 RGB、零训练 RGB-D）
├── docs/                    # 实时摄像头 Live Demo 中英文操作指南
├── scripts/                 # BOP 全集一键复现脚本
├── src/metric6d/
│   ├── apps/                # CLI 应用后端（eval_bop、video_demo、live_demo）
│   ├── backbones/           # DINOv3 视觉骨干（支持内置配置构建及 HF/ModelScope/本地加载）
│   ├── detector/            # 零样本 SAM 3 + DINOv3 前端、CAD 模板库与 3D NMS
│   ├── objgen/              # 多视图极线三角化、单视图 3D 抬升与 SO(3) 模板采样
│   ├── refiner/             # Metric6D 核心网络、权重加载、密集对应精修、MV-PnP、复核器与零训练 RGB-D
│   ├── renderer/            # 真 UV 纹理 GPU 可微光栅化渲染器（nvdiffrast）与 CPU 参考渲染器
│   ├── pipeline/            # 单视图 / 多视图一体化 Metric6DPipeline
│   ├── eval/                # BOP 数据集加载器（含 12-bit TIFF 修复）与 MSSD/MSPD/AP/AP-mm 指标
│   └── demo/                # 实时单目视频追踪、3D 资产库管理与实时摄像头追踪引擎
├── tools/                   # eval_bop.py、live_demo.py（含 live_demo_ui/）、video_demo.py 及 BOP 校验工具
├── tests/                   # 核心单元测试（运行 `pytest -q tests/`）
└── weights/                 # Metric6D.pt 权重说明与官方 SHA-256 校验文件
```

---

## 发布计划

- [x] 项目主页上线与 1080p 实测演示视频发布（13 个 BOP 数据集 + 手机单目追踪）
- [x] 完成 BOP Challenge 纯 RGB 官方隐藏测试集登榜（BOP-Classic-Core **纯 RGB #1**、BOP-Industrial **全榜 #2 / XYZ-IBD 世界 #1**）
- [x] 开源 `metric6d` 核心网络架构、BOP 可复现评测流程、零训练 RGB-D 与视频追踪 Demo CLI
- [x] 导出并在 [GitHub Releases (`v1.0.0`)](https://github.com/gaoxiang12/Metric6D/releases/tag/v1.0.0) 发布与官方榜单比特级一致的 `Metric6D.pt` 纯推理权重（`1.43 GB`）
- [x] 完成 BOP Challenge 零训练 RGB-D（`84.1 / 83.1 AP_Core`）与全赛道官方核验（2D 检测 Classic-Core / Industrial **双榜 #1**、2D 分割 Classic-Core **全榜 #1**、6D 定位 **纯 RGB #1 & RGB-D #10**）
- [x] 发布交互式实时摄像头 6DoF 追踪与 3D 资产管理 Web Demo（`tools/live_demo.py`、内置 8 件精选 3D 资产、6–8 GB 笔记本 BF16 低显存优化、RealSense 适配与中英文操作手册）

---

## 开源协议

为严格遵循上游基础模型与渲染库的许可条款，Metric6D 对源码、模型权重与第三方依赖采用分离式许可说明：

- **源代码：** 采用 **[MIT License](LICENSE)** 开源（独立运行的 Blender / BlenderProc 数据合成脚本依赖 GPL-3.0 运行环境）。
- **模型权重：** 基于 DINOv3 微调衍生的权重将沿用 **Meta DINOv3 License** 分发。训练所使用的 CAD 资产库包含部分非商用学术数据集，下游商业使用者需自行评估相关数据许可。
- **第三方依赖：** 运行时调用 **SAM 3** 需遵守 **Meta SAM License**，GPU 可微光栅化渲染库 **`nvdiffrast`** 遵循 **NVIDIA Source Code License（非商用）**。

## 致谢

Metric6D 起步于对 **3PT: 3D-Object Perception Transformer (CVPR 2026)** 的独立复现，并在零样本前端、多视图几何、精修与打分网络训练、零训练 RGB-D 及单目视频追踪等方向进行了系统扩展。诚挚感谢 [3PT](https://www.intrinsic.ai/publications/3pt-cvpr2026)、[DINOv3](https://ai.meta.com/dinov3/)、[SAM 3](https://ai.meta.com/sam3/)、[MegaPose](https://github.com/megapose6d/megapose6d)、[BOP Challenge](https://bop.felk.cvut.cz/) 与 [`nvdiffrast`](https://github.com/NVlabs/nvdiffrast) 等优秀工作。
