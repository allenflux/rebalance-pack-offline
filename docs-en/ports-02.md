# Rebalance Pack · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Krea2EditRebalance` · Menu `Rebalance-Pack/conditioning`

![Krea 2 Image Edit Rebalance · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `steering` | `FLOAT` | -2.0 to 2.0 |
| Required | `layer_multiplier` | `FLOAT` | Float |
| Required | `enable_step` | `BOOLEAN` | Boolean |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image1_tokens` | `COMBO` | Dropdown |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image2_tokens` | `COMBO` | Dropdown |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image3_tokens` | `COMBO` | Dropdown |
| Optional | `image4` | `IMAGE` | Image batch |
| Optional | `image4_tokens` | `COMBO` | Dropdown |
| Output 1 | `conditioning` | `CONDITIONING` | List |

<a name="node-12"></a>

### Krea 2 Image Edit Rebalance Steering

Workflow ID `Krea2EditRebalanceSteering` · Menu `Rebalance-Pack/conditioning`

![Krea 2 Image Edit Rebalance Steering · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `steering` | `FLOAT` | -2.0 to 2.0 |
| Required | `layer_multiplier` | `FLOAT` | Float |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image1_tokens` | `COMBO` | Dropdown |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image2_tokens` | `COMBO` | Dropdown |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image3_tokens` | `COMBO` | Dropdown |
| Optional | `image4` | `IMAGE` | Image batch |
| Optional | `image4_tokens` | `COMBO` | Dropdown |
| Output 1 | `base` | `CONDITIONING` | Conditioning |
| Output 2 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-13"></a>

### Qwen VL List Encode Rebalance

Workflow ID `QwenVLListEncodeRebalance` · Menu `Rebalance-Pack/conditioning`

![Qwen VL List Encode Rebalance · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image1_tokens` | `COMBO` | Dropdown |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image2_tokens` | `COMBO` | Dropdown |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image3_tokens` | `COMBO` | Dropdown |
| Optional | `image4` | `IMAGE` | Image batch |
| Optional | `image4_tokens` | `COMBO` | Dropdown |
| Optional | `image1_pos` | `STRING` | Text |
| Optional | `image2_pos` | `STRING` | Text |
| Optional | `image3_pos` | `STRING` | Text |
| Optional | `image4_pos` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | List |

<a name="node-14"></a>

### Rebalance CFG Custom

Workflow ID `RebalanceCFG` · Menu `Rebalance-Pack/conditioning`

![Rebalance CFG Custom · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Required | `schedule_1` | `STRING` | Text |
| Required | `schedule_2` | `STRING` | Text |
| Required | `interpolation` | `COMBO` | `constant` / `gradual` |
| Required | `sub_steps` | `INT` | 1 to 64 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-15"></a>

### Rebalance Guider

Workflow ID `RebalanceGuider` · Menu `Rebalance-Pack/conditioning`

![Rebalance Guider · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `guidance_strength` | `FLOAT` | 0.0 to 2.0 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-16"></a>

### Step Rebalance

Workflow ID `StepRebalance` · Menu `Rebalance-Pack/conditioning`

![Step Rebalance · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Required | `step` | `FLOAT` | 0.0 to 1.0 |
| Required | `bound` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-17"></a>

### Any

Workflow ID `Any` · Menu `Rebalance-Pack/foundational`

![Any · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any` | `*` | Wildcard |
| Output 1 | `any` | `*` | Wildcard |

<a name="node-18"></a>

### Color Image

Workflow ID `SolidColorImage` · Menu `Rebalance-Pack/foundational`

![Color Image · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Required | `color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-19"></a>

### Concatenate

Workflow ID `Concatenate` · Menu `Rebalance-Pack/foundational`

![Concatenate · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string_1` | `STRING` | Text |
| Required | `string_2` | `STRING` | Text |
| Required | `string_3` | `STRING` | Text |
| Required | `string_4` | `STRING` | Text |
| Required | `string_5` | `STRING` | Text |
| Required | `string_6` | `STRING` | Text |
| Required | `string_7` | `STRING` | Text |
| Required | `string_8` | `STRING` | Text |
| Required | `string_9` | `STRING` | Text |
| Required | `delimiter` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-20"></a>

### Float 1.00

Workflow ID `FloatNormalized` · Menu `Rebalance-Pack/foundational`

![Float 1.00 · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `FLOAT` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
