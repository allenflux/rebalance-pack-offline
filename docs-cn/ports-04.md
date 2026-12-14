# Rebalance-Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Save Images](#node-31) | `SaveImages` | 5 / 0 | `IMAGE` |
| [String (Inline 5)](#node-32) | `StringInline5` | 1 / 5 | `STRING` |
| [String (Inline)](#node-33) | `StringInline` | 1 / 2 | `STRING` |
| [String to List](#node-34) | `StringToList` | 4 / 0 | `STRING` |
| [Switch](#node-35) | `Switch` | 1 / 2 | `*` |
| [Border Mask &amp; Crop Detector](#node-36) | `BorderMaskDetector` | 8 / 0 | `MASK` · `IMAGE` |
| [Image Aspect Ratio Crop](#node-37) | `ImageAspectRatioCrop` | 4 / 0 | `IMAGE` · `STRING` |
| [Image Resolution Cap](#node-38) | `ImageResolutionCap` | 4 / 0 | `IMAGE` |
| [Uncrop Image](#node-39) | `UncropImage` | 3 / 0 | `IMAGE` |
| [Mask Aspect Ratio BBox](#node-40) | `MaskAspectRatioBBox` | 4 / 0 | `MASK` · `STRING` |

<a name="node-31"></a>

### Save Images

工作流标识 `SaveImages`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Save Images"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>format · COMBO<br/>padding · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `format` | `COMBO` | `png` / `jpg` / `jpeg` / `bmp` |
| 必填 | `padding` | `INT` | 0 ～ 10 |
| 必填 | `metadata` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### String (Inline 5)

工作流标识 `StringInline5`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["String (Inline 5)"]
    A["text · STRING"] -->|必填| N
    B["text_a · STRING<br/>text_b · STRING<br/>text_c · STRING<br/>text_d · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `text_a` | `STRING` | 接线输入 |
| 可选 | `text_b` | `STRING` | 接线输入 |
| 可选 | `text_c` | `STRING` | 接线输入 |
| 可选 | `text_d` | `STRING` | 接线输入 |
| 可选 | `text_e` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-33"></a>

### String (Inline)

工作流标识 `StringInline`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["String (Inline)"]
    A["text · STRING"] -->|必填| N
    B["text_a · STRING<br/>text_b · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `text_a` | `STRING` | 接线输入 |
| 可选 | `text_b` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-34"></a>

### String to List

工作流标识 `StringToList`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["String to List"]
    A["string · STRING<br/>delimiter · STRING<br/>strip_items · BOOLEAN<br/>skip_empty · BOOLEAN"] -->|必填| N
    N -->|输出| Z["list · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `strip_items` | `BOOLEAN` | 布尔值 |
| 必填 | `skip_empty` | `BOOLEAN` | 布尔值 |
| 输出 1 | `list` | `STRING` | 列表 |

<a name="node-35"></a>

### Switch

工作流标识 `Switch`　·　菜单 `Rebalance-Pack/foundational`

```mermaid
flowchart LR
    N["Switch"]
    A["switch · BOOLEAN"] -->|必填| N
    B["on_true · *<br/>on_false · *"] -->|可选| N
    N -->|输出| Z["OUT · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 可选 | `on_true` | `*` | 通配类型 |
| 可选 | `on_false` | `*` | 通配类型 |
| 输出 1 | `OUT` | `*` | 通配类型 |

<a name="node-36"></a>

### Border Mask &amp; Crop Detector

工作流标识 `BorderMaskDetector`　·　菜单 `Rebalance-Pack/image`

```mermaid
flowchart LR
    N["Border Mask   Crop Detector"]
    A["image · IMAGE<br/>detect_top · BOOLEAN<br/>detect_bottom · BOOLEAN<br/>detect_left · BOOLEAN<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>cropped_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `detect_top` | `BOOLEAN` | 布尔值 |
| 必填 | `detect_bottom` | `BOOLEAN` | 布尔值 |
| 必填 | `detect_left` | `BOOLEAN` | 布尔值 |
| 必填 | `detect_right` | `BOOLEAN` | 布尔值 |
| 必填 | `threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `color_tolerance` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_scan_depth` | `FLOAT` | 0.01 ～ 0.5 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `cropped_image` | `IMAGE` | 图像批次 |

<a name="node-37"></a>

### Image Aspect Ratio Crop

工作流标识 `ImageAspectRatioCrop`　·　菜单 `Rebalance-Pack/image`

```mermaid
flowchart LR
    N["Image Aspect Ratio Crop"]
    A["image · IMAGE<br/>aspect_ratios · STRING<br/>crop_position · COMBO<br/>resize_to_target · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>chosen_resolution · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `aspect_ratios` | `STRING` | 文本 |
| 必填 | `crop_position` | `COMBO` | 下拉选项 |
| 必填 | `resize_to_target` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `chosen_resolution` | `STRING` | 文本 |

<a name="node-38"></a>

### Image Resolution Cap

工作流标识 `ImageResolutionCap`　·　菜单 `Rebalance-Pack/image`

```mermaid
flowchart LR
    N["Image Resolution Cap"]
    A["image · IMAGE<br/>resolution_cap · INT<br/>downscale_method · COMBO<br/>cap_longest_side · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `resolution_cap` | `INT` | 16 ～ 16384 |
| 必填 | `downscale_method` | `COMBO` | 下拉选项 |
| 必填 | `cap_longest_side` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-39"></a>

### Uncrop Image

工作流标识 `UncropImage`　·　菜单 `Rebalance-Pack/image`

```mermaid
flowchart LR
    N["Uncrop Image"]
    A["original_image · IMAGE<br/>original_mask · MASK<br/>cropped_image · IMAGE"] -->|必填| N
    N -->|输出| Z["uncropped_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_image` | `IMAGE` | 图像批次 |
| 必填 | `original_mask` | `MASK` | 遮罩 |
| 必填 | `cropped_image` | `IMAGE` | 图像批次 |
| 输出 1 | `uncropped_image` | `IMAGE` | 图像批次 |

<a name="node-40"></a>

### Mask Aspect Ratio BBox

工作流标识 `MaskAspectRatioBBox`　·　菜单 `Rebalance-Pack/mask`

```mermaid
flowchart LR
    N["Mask Aspect Ratio BBox"]
    A["mask · MASK<br/>aspect_ratios · STRING<br/>crop_position · COMBO<br/>enforce_min_pixels · BOOLEAN"] -->|必填| N
    N -->|输出| Z["MASK<br/>chosen_resolution · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `aspect_ratios` | `STRING` | 文本 |
| 必填 | `crop_position` | `COMBO` | 下拉选项 |
| 必填 | `enforce_min_pixels` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |
| 输出 2 | `chosen_resolution` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
