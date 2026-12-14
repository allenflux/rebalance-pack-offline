# Rebalance-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Float 10.00](#node-21) | `Float10` | 1 / 0 | `FLOAT` |
| [Float Exact](#node-22) | `FloatExact` | 1 / 0 | `FLOAT` |
| [Input](#node-23) | `Input` | 1 / 0 | `*` |
| [List String Index](#node-24) | `ListStringIndex` | 2 / 0 | `STRING` |
| [Load Image Full](#node-25) | `LoadImageFull` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Image Newest](#node-26) | `LoadImageNewest` | 2 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Images](#node-27) | `LoadImages` | 3 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Omni Node](#node-28) | `OmniNodeAPI` | 1 / 0 | `*` |
| [Omni Node Guide](#node-29) | `OmniNodeGuide` | 4 / 1 | 无输出端口 |
| [Omni Node Manual](#node-30) | `OmniNode` | 1 / 1 | `*` |

<a name="node-21"></a>

### Float 10.00

工作流标识 `Float10`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Float 10.00"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-22"></a>

### Float Exact

工作流标识 `FloatExact`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Float Exact"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-23"></a>

### Input

工作流标识 `Input`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Input"]
    A["string · STRING"] -->|必填| N
    N -->|输出| Z["OUT · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `OUT` | `*` | 通配类型 |

<a name="node-24"></a>

### List String Index

工作流标识 `ListStringIndex`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["List String Index"]
    A["list · *<br/>index · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `list` | `*` | 接线输入 |
| 必填 | `index` | `INT` | 0 ～ 9999 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-25"></a>

### Load Image Full

工作流标识 `LoadImageFull`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Load Image Full"]
    A["image · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>filename · STRING<br/>caption · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `filename` | `STRING` | 文本 |
| 输出 4 | `caption` | `STRING` | 文本 |
| 输出 5 | `metadata` | `STRING` | 文本 |

<a name="node-26"></a>

### Load Image Newest

工作流标识 `LoadImageNewest`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Load Image Newest"]
    A["directory_path · STRING<br/>cap · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>filename · STRING<br/>caption · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `cap` | `INT` | 1 ～ 1024 |
| 输出 1 | `image` | `IMAGE` | 列表 |
| 输出 2 | `mask` | `MASK` | 列表 |
| 输出 3 | `filename` | `STRING` | 列表 |
| 输出 4 | `caption` | `STRING` | 列表 |
| 输出 5 | `metadata` | `STRING` | 列表 |

<a name="node-27"></a>

### Load Images

工作流标识 `LoadImages`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Load Images"]
    A["directory_path · STRING<br/>start_index · INT<br/>cap · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>filename · STRING<br/>caption · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 整数 |
| 必填 | `cap` | `INT` | 1 ～ 1024 |
| 输出 1 | `image` | `IMAGE` | 列表 |
| 输出 2 | `mask` | `MASK` | 列表 |
| 输出 3 | `filename` | `STRING` | 列表 |
| 输出 4 | `caption` | `STRING` | 列表 |
| 输出 5 | `metadata` | `STRING` | 列表 |

<a name="node-28"></a>

### Omni Node

工作流标识 `OmniNodeAPI`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Omni Node"]
    A["prompt · STRING"] -->|必填| N
    N -->|输出| Z["output_1 · *<br/>output_2 · *<br/>output_3 · *<br/>output_4 · *<br/>另有 20 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 输出 1 | `output_1` | `*` | 通配类型 |
| 输出 2 | `output_2` | `*` | 通配类型 |
| 输出 3 | `output_3` | `*` | 通配类型 |
| 输出 4 | `output_4` | `*` | 通配类型 |
| 输出 5 | `output_5` | `*` | 通配类型 |
| 输出 6 | `output_6` | `*` | 通配类型 |
| 输出 7 | `output_7` | `*` | 通配类型 |
| 输出 8 | `output_8` | `*` | 通配类型 |
| 输出 9 | `output_9` | `*` | 通配类型 |
| 输出 10 | `output_10` | `*` | 通配类型 |
| 输出 11 | `output_11` | `*` | 通配类型 |
| 输出 12 | `output_12` | `*` | 通配类型 |
| 输出 13 | `output_13` | `*` | 通配类型 |
| 输出 14 | `output_14` | `*` | 通配类型 |
| 输出 15 | `output_15` | `*` | 通配类型 |
| 输出 16 | `output_16` | `*` | 通配类型 |
| 输出 17 | `output_17` | `*` | 通配类型 |
| 输出 18 | `output_18` | `*` | 通配类型 |
| 输出 19 | `output_19` | `*` | 通配类型 |
| 输出 20 | `output_20` | `*` | 通配类型 |
| 输出 21 | `output_21` | `*` | 通配类型 |
| 输出 22 | `output_22` | `*` | 通配类型 |
| 输出 23 | `output_23` | `*` | 通配类型 |
| 输出 24 | `output_24` | `*` | 通配类型 |

<a name="node-29"></a>

### Omni Node Guide

工作流标识 `OmniNodeGuide`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Omni Node Guide"]
    A["api_key · STRING<br/>model · STRING<br/>reasoning_effort · COMBO<br/>service_tier · COMBO"] -->|必填| N
    B["system_prompt · STRING"] -->|可选| N
    N --> Z["无数据输出端口"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `STRING` | 文本 |
| 必填 | `reasoning_effort` | `COMBO` | 下拉选项 |
| 必填 | `service_tier` | `COMBO` | 下拉选项 |
| 可选 | `system_prompt` | `STRING` | 接线输入 |

<a name="node-30"></a>

### Omni Node Manual

工作流标识 `OmniNode`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Omni Node Manual"]
    A["code · STRING"] -->|必填| N
    B["omni_spec · STRING"] -->|可选| N
    N -->|输出| Z["output_1 · *<br/>output_2 · *<br/>output_3 · *<br/>output_4 · *<br/>另有 20 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `code` | `STRING` | 文本 |
| 可选 | `omni_spec` | `STRING` | 文本 |
| 输出 1 | `output_1` | `*` | 通配类型 |
| 输出 2 | `output_2` | `*` | 通配类型 |
| 输出 3 | `output_3` | `*` | 通配类型 |
| 输出 4 | `output_4` | `*` | 通配类型 |
| 输出 5 | `output_5` | `*` | 通配类型 |
| 输出 6 | `output_6` | `*` | 通配类型 |
| 输出 7 | `output_7` | `*` | 通配类型 |
| 输出 8 | `output_8` | `*` | 通配类型 |
| 输出 9 | `output_9` | `*` | 通配类型 |
| 输出 10 | `output_10` | `*` | 通配类型 |
| 输出 11 | `output_11` | `*` | 通配类型 |
| 输出 12 | `output_12` | `*` | 通配类型 |
| 输出 13 | `output_13` | `*` | 通配类型 |
| 输出 14 | `output_14` | `*` | 通配类型 |
| 输出 15 | `output_15` | `*` | 通配类型 |
| 输出 16 | `output_16` | `*` | 通配类型 |
| 输出 17 | `output_17` | `*` | 通配类型 |
| 输出 18 | `output_18` | `*` | 通配类型 |
| 输出 19 | `output_19` | `*` | 通配类型 |
| 输出 20 | `output_20` | `*` | 通配类型 |
| 输出 21 | `output_21` | `*` | 通配类型 |
| 输出 22 | `output_22` | `*` | 通配类型 |
| 输出 23 | `output_23` | `*` | 通配类型 |
| 输出 24 | `output_24` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
