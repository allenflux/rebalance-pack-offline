# Rebalance Pack · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [Rebalance-Pack/conditioning](#group-1) (16)
- [Rebalance-Pack/foundational](#group-2) (19)
- [Rebalance-Pack/image](#group-3) (4)
- [Rebalance-Pack/mask](#group-4) (3)
- [Rebalance-Pack/utilities](#group-5) (2)
- [loaders](#group-6) (1)

</details>

<a name="group-1"></a>

### Rebalance-Pack/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Conditioning Freeze](ports-01.md#node-1) | `ConditioningFreeze` | 2 / 0 | Output node |
| [Conditioning Ideogram4 Rebalance](ports-01.md#node-2) | `ConditioningIdeogram4Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Krea2 Rebalance](ports-01.md#node-3) | `ConditioningKrea2Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Merge](ports-01.md#node-4) | `ConditioningMerge` | 8 / 0 | `CONDITIONING` |
| [Conditioning Merge (List)](ports-01.md#node-5) | `ConditioningMergeList` | 7 / 0 | `CONDITIONING` |
| [Conditioning Merge (Multi)](ports-01.md#node-6) | `ConditioningMergeMulti` | 7 / 4 | `CONDITIONING` |
| [Conditioning Unfreeze](ports-01.md#node-7) | `ConditioningUnfreeze` | 1 / 0 | `CONDITIONING` |
| [Ideogram 4 Encode Rebalance](ports-01.md#node-8) | `Ideogram4EncodeRebalance` | 2 / 8 | `CONDITIONING` |
| [Ideogram 4 Image Edit Rebalance](ports-01.md#node-9) | `Ideogram4EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Encode Rebalance](ports-01.md#node-10) | `Krea2EncodeRebalance` | 2 / 8 | `CONDITIONING` |
| [Krea 2 Image Edit Rebalance](ports-02.md#node-11) | `Krea2EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Image Edit Rebalance Steering](ports-02.md#node-12) | `Krea2EditRebalanceSteering` | 4 / 8 | `CONDITIONING` |
| [Qwen VL List Encode Rebalance](ports-02.md#node-13) | `QwenVLListEncodeRebalance` | 2 / 12 | `CONDITIONING` |
| [Rebalance CFG Custom](ports-02.md#node-14) | `RebalanceCFG` | 6 / 0 | `CONDITIONING` |
| [Rebalance Guider](ports-02.md#node-15) | `RebalanceGuider` | 3 / 0 | `CONDITIONING` |
| [Step Rebalance](ports-02.md#node-16) | `StepRebalance` | 4 / 0 | `CONDITIONING` |

<a name="group-2"></a>

### Rebalance-Pack/foundational

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Any](ports-02.md#node-17) | `Any` | 1 / 0 | `*` |
| [Color Image](ports-02.md#node-18) | `SolidColorImage` | 3 / 0 | `IMAGE` |
| [Concatenate](ports-02.md#node-19) | `Concatenate` | 10 / 0 | `STRING` |
| [Float 1.00](ports-02.md#node-20) | `FloatNormalized` | 1 / 0 | `FLOAT` |
| [Float 10.00](ports-03.md#node-21) | `Float10` | 1 / 0 | `FLOAT` |
| [Float Exact](ports-03.md#node-22) | `FloatExact` | 1 / 0 | `FLOAT` |
| [Input](ports-03.md#node-23) | `Input` | 1 / 0 | `*` |
| [List String Index](ports-03.md#node-24) | `ListStringIndex` | 2 / 0 | `STRING` |
| [Load Image Full](ports-03.md#node-25) | `LoadImageFull` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Image Newest](ports-03.md#node-26) | `LoadImageNewest` | 2 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Images](ports-03.md#node-27) | `LoadImages` | 3 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Omni Node](ports-03.md#node-28) | `OmniNodeAPI` | 1 / 0 | `*` |
| [Omni Node Guide](ports-03.md#node-29) | `OmniNodeGuide` | 4 / 1 | No outputs |
| [Omni Node Manual](ports-03.md#node-30) | `OmniNode` | 1 / 1 | `*` |
| [Save Images](ports-04.md#node-31) | `SaveImages` | 5 / 0 | `IMAGE` |
| [String (Inline 5)](ports-04.md#node-32) | `StringInline5` | 1 / 5 | `STRING` |
| [String (Inline)](ports-04.md#node-33) | `StringInline` | 1 / 2 | `STRING` |
| [String to List](ports-04.md#node-34) | `StringToList` | 4 / 0 | `STRING` |
| [Switch](ports-04.md#node-35) | `Switch` | 1 / 2 | `*` |

<a name="group-3"></a>

### Rebalance-Pack/image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Border Mask &amp; Crop Detector](ports-04.md#node-36) | `BorderMaskDetector` | 8 / 0 | `MASK` · `IMAGE` |
| [Image Aspect Ratio Crop](ports-04.md#node-37) | `ImageAspectRatioCrop` | 4 / 0 | `IMAGE` · `STRING` |
| [Image Resolution Cap](ports-04.md#node-38) | `ImageResolutionCap` | 4 / 0 | `IMAGE` |
| [Uncrop Image](ports-04.md#node-39) | `UncropImage` | 3 / 0 | `IMAGE` |

<a name="group-4"></a>

### Rebalance-Pack/mask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Aspect Ratio BBox](ports-04.md#node-40) | `MaskAspectRatioBBox` | 4 / 0 | `MASK` · `STRING` |
| [Mask Opacity](ports-05.md#node-41) | `MaskOpacity` | 2 / 0 | `MASK` |
| [Uncrop Mask](ports-05.md#node-42) | `UncropMask` | 2 / 0 | `MASK` |

<a name="group-5"></a>

### Rebalance-Pack/utilities

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [List Display](ports-05.md#node-43) | `ListDisplay` | 3 / 0 | `STRING` |
| [Load Images (Blaze)](ports-05.md#node-44) | `LoadImagesBlaze` | 5 / 2 | `IMAGE` · `MASK` · `INT` |

<a name="group-6"></a>

### loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Load LoRA (Block)](ports-05.md#node-45) | `LoraLoaderBlock` | 5 / 0 | `MODEL` |
