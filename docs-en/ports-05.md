# Rebalance Pack · Node reference

[Node index](nodes.md) · [Previous](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Opacity](#node-41) | `MaskOpacity` | 2 / 0 | `MASK` |
| [Uncrop Mask](#node-42) | `UncropMask` | 2 / 0 | `MASK` |
| [List Display](#node-43) | `ListDisplay` | 3 / 0 | `STRING` |
| [Load Images (Blaze)](#node-44) | `LoadImagesBlaze` | 5 / 2 | `IMAGE` · `MASK` · `INT` |
| [Load LoRA (Block)](#node-45) | `LoraLoaderBlock` | 5 / 0 | `MODEL` |

<a name="node-41"></a>

### Mask Opacity

Workflow ID `MaskOpacity` · Menu `Rebalance-Pack/mask`

![Mask Opacity · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `opacity` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-42"></a>

### Uncrop Mask

Workflow ID `UncropMask` · Menu `Rebalance-Pack/mask`

![Uncrop Mask · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_mask` | `MASK` | Mask |
| Required | `cropped_mask` | `MASK` | Mask |
| Output 1 | `uncropped_mask` | `MASK` | Mask |

<a name="node-43"></a>

### List Display

Workflow ID `ListDisplay` · Menu `Rebalance-Pack/utilities`

![List Display · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `ext` | `STRING` | Text |
| Required | `filename` | `COMBO` | Dropdown |
| Output 1 | `SELECT` | `STRING` | Text |

<a name="node-44"></a>

### Load Images (Blaze)

Workflow ID `LoadImagesBlaze` · Menu `Rebalance-Pack/utilities`

![Load Images (Blaze) · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `subfolder_depth` | `INT` | Integer |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Required | `method` | `COMBO` | `crop` / `pad` / `stretch` |
| Optional | `cap` | `INT` | Integer |
| Optional | `start_index` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `count` | `INT` | Integer |

<a name="node-45"></a>

### Load LoRA (Block)

Workflow ID `LoraLoaderBlock` · Menu `loaders`

![Load LoRA (Block) · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_type` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `block_vector` | `STRING` | Text |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-04.md)
