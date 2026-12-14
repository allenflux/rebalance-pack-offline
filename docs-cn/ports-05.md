# Rebalance Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Mask Opacity](#node-41) | `MaskOpacity` | 2 / 0 | `MASK` |
| [Uncrop Mask](#node-42) | `UncropMask` | 2 / 0 | `MASK` |
| [List Display](#node-43) | `ListDisplay` | 3 / 0 | `STRING` |
| [Load Images (Blaze)](#node-44) | `LoadImagesBlaze` | 5 / 2 | `IMAGE` · `MASK` · `INT` |
| [Load LoRA (Block)](#node-45) | `LoraLoaderBlock` | 5 / 0 | `MODEL` |

<a name="node-41"></a>

### Mask Opacity

工作流标识 `MaskOpacity`　·　菜单 `Rebalance-Pack/mask`

![Mask Opacity · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-42"></a>

### Uncrop Mask

工作流标识 `UncropMask`　·　菜单 `Rebalance-Pack/mask`

![Uncrop Mask · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_mask` | `MASK` | 遮罩 |
| 必填 | `cropped_mask` | `MASK` | 遮罩 |
| 输出 1 | `uncropped_mask` | `MASK` | 遮罩 |

<a name="node-43"></a>

### List Display

工作流标识 `ListDisplay`　·　菜单 `Rebalance-Pack/utilities`

![List Display · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `ext` | `STRING` | 文本 |
| 必填 | `filename` | `COMBO` | 下拉选项 |
| 输出 1 | `SELECT` | `STRING` | 文本 |

<a name="node-44"></a>

### Load Images (Blaze)

工作流标识 `LoadImagesBlaze`　·　菜单 `Rebalance-Pack/utilities`

![Load Images (Blaze) · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `subfolder_depth` | `INT` | 整数 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `method` | `COMBO` | `crop` / `pad` / `stretch` |
| 可选 | `cap` | `INT` | 整数 |
| 可选 | `start_index` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `count` | `INT` | 整数 |

<a name="node-45"></a>

### Load LoRA (Block)

工作流标识 `LoraLoaderBlock`　·　菜单 `loaders`

![Load LoRA (Block) · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `block_vector` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)
