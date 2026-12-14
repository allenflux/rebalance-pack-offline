# Rebalance Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Krea 2 Image Edit Rebalance](#node-11) | `Krea2EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Image Edit Rebalance Steering](#node-12) | `Krea2EditRebalanceSteering` | 4 / 8 | `CONDITIONING` |
| [Qwen VL List Encode Rebalance](#node-13) | `QwenVLListEncodeRebalance` | 2 / 12 | `CONDITIONING` |
| [Rebalance CFG Custom](#node-14) | `RebalanceCFG` | 6 / 0 | `CONDITIONING` |
| [Rebalance Guider](#node-15) | `RebalanceGuider` | 3 / 0 | `CONDITIONING` |
| [Step Rebalance](#node-16) | `StepRebalance` | 4 / 0 | `CONDITIONING` |
| [Any](#node-17) | `Any` | 1 / 0 | `*` |
| [Color Image](#node-18) | `SolidColorImage` | 3 / 0 | `IMAGE` |
| [Concatenate](#node-19) | `Concatenate` | 10 / 0 | `STRING` |
| [Float 1.00](#node-20) | `FloatNormalized` | 1 / 0 | `FLOAT` |

<a name="node-11"></a>

### Krea 2 Image Edit Rebalance

工作流标识 `Krea2EditRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Krea 2 Image Edit Rebalance · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `steering` | `FLOAT` | -2.0 ～ 2.0 |
| 必填 | `layer_multiplier` | `FLOAT` | 浮点数 |
| 必填 | `enable_step` | `BOOLEAN` | 布尔值 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image1_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image2_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image3_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 可选 | `image4_tokens` | `COMBO` | 下拉选项 |
| 输出 1 | `conditioning` | `CONDITIONING` | 列表 |

<a name="node-12"></a>

### Krea 2 Image Edit Rebalance Steering

工作流标识 `Krea2EditRebalanceSteering`　·　菜单 `Rebalance-Pack/conditioning`

![Krea 2 Image Edit Rebalance Steering · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `steering` | `FLOAT` | -2.0 ～ 2.0 |
| 必填 | `layer_multiplier` | `FLOAT` | 浮点数 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image1_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image2_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image3_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 可选 | `image4_tokens` | `COMBO` | 下拉选项 |
| 输出 1 | `base` | `CONDITIONING` | 条件数据 |
| 输出 2 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-13"></a>

### Qwen VL List Encode Rebalance

工作流标识 `QwenVLListEncodeRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Qwen VL List Encode Rebalance · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image1_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image2_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image3_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 可选 | `image4_tokens` | `COMBO` | 下拉选项 |
| 可选 | `image1_pos` | `STRING` | 文本 |
| 可选 | `image2_pos` | `STRING` | 文本 |
| 可选 | `image3_pos` | `STRING` | 文本 |
| 可选 | `image4_pos` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 列表 |

<a name="node-14"></a>

### Rebalance CFG Custom

工作流标识 `RebalanceCFG`　·　菜单 `Rebalance-Pack/conditioning`

![Rebalance CFG Custom · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 必填 | `schedule_1` | `STRING` | 文本 |
| 必填 | `schedule_2` | `STRING` | 文本 |
| 必填 | `interpolation` | `COMBO` | `constant` / `gradual` |
| 必填 | `sub_steps` | `INT` | 1 ～ 64 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-15"></a>

### Rebalance Guider

工作流标识 `RebalanceGuider`　·　菜单 `Rebalance-Pack/conditioning`

![Rebalance Guider · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `guidance_strength` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-16"></a>

### Step Rebalance

工作流标识 `StepRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Step Rebalance · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 必填 | `step` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bound` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-17"></a>

### Any

工作流标识 `Any`　·　菜单 `Rebalance-Pack/foundational`

![Any · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any` | `*` | 通配类型 |
| 输出 1 | `any` | `*` | 通配类型 |

<a name="node-18"></a>

### Color Image

工作流标识 `SolidColorImage`　·　菜单 `Rebalance-Pack/foundational`

![Color Image · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### Concatenate

工作流标识 `Concatenate`　·　菜单 `Rebalance-Pack/foundational`

![Concatenate · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string_1` | `STRING` | 文本 |
| 必填 | `string_2` | `STRING` | 文本 |
| 必填 | `string_3` | `STRING` | 文本 |
| 必填 | `string_4` | `STRING` | 文本 |
| 必填 | `string_5` | `STRING` | 文本 |
| 必填 | `string_6` | `STRING` | 文本 |
| 必填 | `string_7` | `STRING` | 文本 |
| 必填 | `string_8` | `STRING` | 文本 |
| 必填 | `string_9` | `STRING` | 文本 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-20"></a>

### Float 1.00

工作流标识 `FloatNormalized`　·　菜单 `Rebalance-Pack/foundational`

![Float 1.00 · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
