# Rebalance Pack · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SaveImages` · Menu `Rebalance-Pack/foundational`

![Save Images · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `format` | `COMBO` | `png` / `jpg` / `jpeg` / `bmp` |
| Required | `padding` | `INT` | 0 to 10 |
| Required | `metadata` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-32"></a>

### String (Inline 5)

Workflow ID `StringInline5` · Menu `Rebalance-Pack/foundational`

![String (Inline 5) · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `text_a` | `STRING` | Connected input |
| Optional | `text_b` | `STRING` | Connected input |
| Optional | `text_c` | `STRING` | Connected input |
| Optional | `text_d` | `STRING` | Connected input |
| Optional | `text_e` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-33"></a>

### String (Inline)

Workflow ID `StringInline` · Menu `Rebalance-Pack/foundational`

![String (Inline) · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `text_a` | `STRING` | Connected input |
| Optional | `text_b` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-34"></a>

### String to List

Workflow ID `StringToList` · Menu `Rebalance-Pack/foundational`

![String to List · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Required | `delimiter` | `STRING` | Text |
| Required | `strip_items` | `BOOLEAN` | Boolean |
| Required | `skip_empty` | `BOOLEAN` | Boolean |
| Output 1 | `list` | `STRING` | List |

<a name="node-35"></a>

### Switch

Workflow ID `Switch` · Menu `Rebalance-Pack/foundational`

![Switch · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch` | `BOOLEAN` | Boolean |
| Optional | `on_true` | `*` | Wildcard |
| Optional | `on_false` | `*` | Wildcard |
| Output 1 | `OUT` | `*` | Wildcard |

<a name="node-36"></a>

### Border Mask &amp; Crop Detector

Workflow ID `BorderMaskDetector` · Menu `Rebalance-Pack/image`

![Border Mask & Crop Detector · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `detect_top` | `BOOLEAN` | Boolean |
| Required | `detect_bottom` | `BOOLEAN` | Boolean |
| Required | `detect_left` | `BOOLEAN` | Boolean |
| Required | `detect_right` | `BOOLEAN` | Boolean |
| Required | `threshold` | `FLOAT` | 0.01 to 1.0 |
| Required | `color_tolerance` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_scan_depth` | `FLOAT` | 0.01 to 0.5 |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `cropped_image` | `IMAGE` | Image batch |

<a name="node-37"></a>

### Image Aspect Ratio Crop

Workflow ID `ImageAspectRatioCrop` · Menu `Rebalance-Pack/image`

![Image Aspect Ratio Crop · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `aspect_ratios` | `STRING` | Text |
| Required | `crop_position` | `COMBO` | Dropdown |
| Required | `resize_to_target` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `chosen_resolution` | `STRING` | Text |

<a name="node-38"></a>

### Image Resolution Cap

Workflow ID `ImageResolutionCap` · Menu `Rebalance-Pack/image`

![Image Resolution Cap · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `resolution_cap` | `INT` | 16 to 16384 |
| Required | `downscale_method` | `COMBO` | Dropdown |
| Required | `cap_longest_side` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-39"></a>

### Uncrop Image

Workflow ID `UncropImage` · Menu `Rebalance-Pack/image`

![Uncrop Image · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_image` | `IMAGE` | Image batch |
| Required | `original_mask` | `MASK` | Mask |
| Required | `cropped_image` | `IMAGE` | Image batch |
| Output 1 | `uncropped_image` | `IMAGE` | Image batch |

<a name="node-40"></a>

### Mask Aspect Ratio BBox

Workflow ID `MaskAspectRatioBBox` · Menu `Rebalance-Pack/mask`

![Mask Aspect Ratio BBox · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `aspect_ratios` | `STRING` | Text |
| Required | `crop_position` | `COMBO` | Dropdown |
| Required | `enforce_min_pixels` | `BOOLEAN` | Boolean |
| Output 1 | `MASK` | `MASK` | Mask |
| Output 2 | `chosen_resolution` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
