# Rebalance-Pack · 接线图册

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

```mermaid
flowchart LR
    N["Mask Opacity"]
    A["mask · MASK<br/>opacity · FLOAT"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-42"></a>

### Uncrop Mask

工作流标识 `UncropMask`　·　菜单 `Rebalance-Pack/mask`

```mermaid
flowchart LR
    N["Uncrop Mask"]
    A["original_mask · MASK<br/>cropped_mask · MASK"] -->|必填| N
    N -->|输出| Z["uncropped_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_mask` | `MASK` | 遮罩 |
| 必填 | `cropped_mask` | `MASK` | 遮罩 |
| 输出 1 | `uncropped_mask` | `MASK` | 遮罩 |

<a name="node-43"></a>

### List Display

工作流标识 `ListDisplay`　·　菜单 `Rebalance-Pack/utilities`

```mermaid
flowchart LR
    N["List Display"]
    A["directory_path · STRING<br/>ext · STRING<br/>filename · COMBO"] -->|必填| N
    N -->|输出| Z["SELECT · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `ext` | `STRING` | 文本 |
| 必填 | `filename` | `COMBO` | 下拉选项 |
| 输出 1 | `SELECT` | `STRING` | 文本 |

<a name="node-44"></a>

### Load Images (Blaze)

工作流标识 `LoadImagesBlaze`　·　菜单 `Rebalance-Pack/utilities`

```mermaid
flowchart LR
    N["Load Images (Blaze)"]
    A["directory_path · STRING<br/>subfolder_depth · INT<br/>width · INT<br/>height · INT<br/>另有 1 项"] -->|必填| N
    B["cap · INT<br/>start_index · INT"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Load LoRA (Block)"]
    A["model · MODEL<br/>model_type · COMBO<br/>lora_name · COMBO<br/>strength · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `block_vector` | `STRING` | 文本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)
