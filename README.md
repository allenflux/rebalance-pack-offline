<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Rebalance Pack · 调整多组提示词对画面构图的影响"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/124-solid-color.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

合并、冻结或重新平衡多组生成条件，便于独立调整不同提示词的影响。提供 Ideogram 4 和 Krea 2 专用入口，可用于比较多条件组合下的构图变化。

## 使用示例

![分别编码多组提示词 → 合并生成条件 → 调整条件间的权重 → 固定种子对比构图](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **2.3.5**　·　**45** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install rebalance-pack-offline@2.3.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Conditioning Freeze**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Conditioning Freeze](docs-cn/ports-01.md#node-1) | `ConditioningFreeze` | 2 / 0 | 执行终点 |
| [Conditioning Ideogram4 Rebalance](docs-cn/ports-01.md#node-2) | `ConditioningIdeogram4Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Krea2 Rebalance](docs-cn/ports-01.md#node-3) | `ConditioningKrea2Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Merge](docs-cn/ports-01.md#node-4) | `ConditioningMerge` | 8 / 0 | `CONDITIONING` |
| [Conditioning Merge (List)](docs-cn/ports-01.md#node-5) | `ConditioningMergeList` | 7 / 0 | `CONDITIONING` |
| [Conditioning Merge (Multi)](docs-cn/ports-01.md#node-6) | `ConditioningMergeMulti` | 7 / 4 | `CONDITIONING` |
| [Conditioning Unfreeze](docs-cn/ports-01.md#node-7) | `ConditioningUnfreeze` | 1 / 0 | `CONDITIONING` |
| [Ideogram 4 Encode Rebalance](docs-cn/ports-01.md#node-8) | `Ideogram4EncodeRebalance` | 2 / 8 | `CONDITIONING` |
| [Ideogram 4 Image Edit Rebalance](docs-cn/ports-01.md#node-9) | `Ideogram4EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Encode Rebalance](docs-cn/ports-01.md#node-10) | `Krea2EncodeRebalance` | 2 / 8 | `CONDITIONING` |
| [Krea 2 Image Edit Rebalance](docs-cn/ports-02.md#node-11) | `Krea2EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Image Edit Rebalance Steering](docs-cn/ports-02.md#node-12) | `Krea2EditRebalanceSteering` | 4 / 8 | `CONDITIONING` |
| [Qwen VL List Encode Rebalance](docs-cn/ports-02.md#node-13) | `QwenVLListEncodeRebalance` | 2 / 12 | `CONDITIONING` |
| [Rebalance CFG Custom](docs-cn/ports-02.md#node-14) | `RebalanceCFG` | 6 / 0 | `CONDITIONING` |
| [Rebalance Guider](docs-cn/ports-02.md#node-15) | `RebalanceGuider` | 3 / 0 | `CONDITIONING` |
| [Step Rebalance](docs-cn/ports-02.md#node-16) | `StepRebalance` | 4 / 0 | `CONDITIONING` |
| [Any](docs-cn/ports-02.md#node-17) | `Any` | 1 / 0 | `*` |
| [Color Image](docs-cn/ports-02.md#node-18) | `SolidColorImage` | 3 / 0 | `IMAGE` |
| [Concatenate](docs-cn/ports-02.md#node-19) | `Concatenate` | 10 / 0 | `STRING` |
| [Float 1.00](docs-cn/ports-02.md#node-20) | `FloatNormalized` | 1 / 0 | `FLOAT` |
| [Float 10.00](docs-cn/ports-03.md#node-21) | `Float10` | 1 / 0 | `FLOAT` |
| [Float Exact](docs-cn/ports-03.md#node-22) | `FloatExact` | 1 / 0 | `FLOAT` |
| [Input](docs-cn/ports-03.md#node-23) | `Input` | 1 / 0 | `*` |
| [List String Index](docs-cn/ports-03.md#node-24) | `ListStringIndex` | 2 / 0 | `STRING` |
| [Load Image Full](docs-cn/ports-03.md#node-25) | `LoadImageFull` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Image Newest](docs-cn/ports-03.md#node-26) | `LoadImageNewest` | 2 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Images](docs-cn/ports-03.md#node-27) | `LoadImages` | 3 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Omni Node](docs-cn/ports-03.md#node-28) | `OmniNodeAPI` | 1 / 0 | `*` |
| [Omni Node Guide](docs-cn/ports-03.md#node-29) | `OmniNodeGuide` | 4 / 1 | 无输出端口 |
| [Omni Node Manual](docs-cn/ports-03.md#node-30) | `OmniNode` | 1 / 1 | `*` |
| [Save Images](docs-cn/ports-04.md#node-31) | `SaveImages` | 5 / 0 | `IMAGE` |
| [String (Inline 5)](docs-cn/ports-04.md#node-32) | `StringInline5` | 1 / 5 | `STRING` |
| [String (Inline)](docs-cn/ports-04.md#node-33) | `StringInline` | 1 / 2 | `STRING` |
| [String to List](docs-cn/ports-04.md#node-34) | `StringToList` | 4 / 0 | `STRING` |
| [Switch](docs-cn/ports-04.md#node-35) | `Switch` | 1 / 2 | `*` |
| [Border Mask &amp; Crop Detector](docs-cn/ports-04.md#node-36) | `BorderMaskDetector` | 8 / 0 | `MASK` · `IMAGE` |
| [Image Aspect Ratio Crop](docs-cn/ports-04.md#node-37) | `ImageAspectRatioCrop` | 4 / 0 | `IMAGE` · `STRING` |
| [Image Resolution Cap](docs-cn/ports-04.md#node-38) | `ImageResolutionCap` | 4 / 0 | `IMAGE` |
| [Uncrop Image](docs-cn/ports-04.md#node-39) | `UncropImage` | 3 / 0 | `IMAGE` |
| [Mask Aspect Ratio BBox](docs-cn/ports-04.md#node-40) | `MaskAspectRatioBBox` | 4 / 0 | `MASK` · `STRING` |
| [Mask Opacity](docs-cn/ports-05.md#node-41) | `MaskOpacity` | 2 / 0 | `MASK` |
| [Uncrop Mask](docs-cn/ports-05.md#node-42) | `UncropMask` | 2 / 0 | `MASK` |
| [List Display](docs-cn/ports-05.md#node-43) | `ListDisplay` | 3 / 0 | `STRING` |
| [Load Images (Blaze)](docs-cn/ports-05.md#node-44) | `LoadImagesBlaze` | 5 / 2 | `IMAGE` · `MASK` · `INT` |
| [Load LoRA (Block)](docs-cn/ports-05.md#node-45) | `LoraLoaderBlock` | 5 / 0 | `MODEL` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# rebalance-pack-offline

Offline-ready, memory-guarded repackaging of [Rebalance-Pack](https://github.com/nova452/Rebalance-Pack.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`11` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
