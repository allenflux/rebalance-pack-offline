# Rebalance Pack · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Conditioning Freeze](#node-1) | `ConditioningFreeze` | 2 / 0 | Output node |
| [Conditioning Ideogram4 Rebalance](#node-2) | `ConditioningIdeogram4Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Krea2 Rebalance](#node-3) | `ConditioningKrea2Rebalance` | 3 / 0 | `CONDITIONING` |
| [Conditioning Merge](#node-4) | `ConditioningMerge` | 8 / 0 | `CONDITIONING` |
| [Conditioning Merge (List)](#node-5) | `ConditioningMergeList` | 7 / 0 | `CONDITIONING` |
| [Conditioning Merge (Multi)](#node-6) | `ConditioningMergeMulti` | 7 / 4 | `CONDITIONING` |
| [Conditioning Unfreeze](#node-7) | `ConditioningUnfreeze` | 1 / 0 | `CONDITIONING` |
| [Ideogram 4 Encode Rebalance](#node-8) | `Ideogram4EncodeRebalance` | 2 / 8 | `CONDITIONING` |
| [Ideogram 4 Image Edit Rebalance](#node-9) | `Ideogram4EditRebalance` | 5 / 8 | `CONDITIONING` |
| [Krea 2 Encode Rebalance](#node-10) | `Krea2EncodeRebalance` | 2 / 8 | `CONDITIONING` |

<a name="node-1"></a>

### Conditioning Freeze

Workflow ID `ConditioningFreeze` · Menu `Rebalance-Pack/conditioning`

![Conditioning Freeze · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `filename` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-2"></a>

### Conditioning Ideogram4 Rebalance

Workflow ID `ConditioningIdeogram4Rebalance` · Menu `Rebalance-Pack/conditioning`

![Conditioning Ideogram4 Rebalance · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `multiplier` | `FLOAT` | Float |
| Required | `per_layer_weights` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-3"></a>

### Conditioning Krea2 Rebalance

Workflow ID `ConditioningKrea2Rebalance` · Menu `Rebalance-Pack/conditioning`

![Conditioning Krea2 Rebalance · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `multiplier` | `FLOAT` | Float |
| Required | `per_layer_weights` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-4"></a>

### Conditioning Merge

Workflow ID `ConditioningMerge` · Menu `Rebalance-Pack/conditioning`

![Conditioning Merge · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `match_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `metric` | `COMBO` | Dropdown |
| Required | `target_tokens` | `INT` | 0 to 4096 |
| Required | `distribute` | `BOOLEAN` | Boolean |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-5"></a>

### Conditioning Merge (List)

Workflow ID `ConditioningMergeList` · Menu `Rebalance-Pack/conditioning`

![Conditioning Merge (List) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `match_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `metric` | `COMBO` | Dropdown |
| Required | `target_tokens` | `INT` | 0 to 4096 |
| Required | `distribute` | `BOOLEAN` | Boolean |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-6"></a>

### Conditioning Merge (Multi)

Workflow ID `ConditioningMergeMulti` · Menu `Rebalance-Pack/conditioning`

![Conditioning Merge (Multi) · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `match_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `metric` | `COMBO` | Dropdown |
| Required | `target_tokens` | `INT` | 0 to 4096 |
| Required | `distribute` | `BOOLEAN` | Boolean |
| Optional | `conditioning_2` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_3` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_4` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_5` | `CONDITIONING` | Conditioning |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-7"></a>

### Conditioning Unfreeze

Workflow ID `ConditioningUnfreeze` · Menu `Rebalance-Pack/conditioning`

![Conditioning Unfreeze · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `filename` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-8"></a>

### Ideogram 4 Encode Rebalance

Workflow ID `Ideogram4EncodeRebalance` · Menu `Rebalance-Pack/conditioning`

![Ideogram 4 Encode Rebalance · wiring diagram](../docs-cn/art/node-008.svg)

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
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-9"></a>

### Ideogram 4 Image Edit Rebalance

Workflow ID `Ideogram4EditRebalance` · Menu `Rebalance-Pack/conditioning`

![Ideogram 4 Image Edit Rebalance · wiring diagram](../docs-cn/art/node-009.svg)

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

<a name="node-10"></a>

### Krea 2 Encode Rebalance

Workflow ID `Krea2EncodeRebalance` · Menu `Rebalance-Pack/conditioning`

![Krea 2 Encode Rebalance · wiring diagram](../docs-cn/art/node-010.svg)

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
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Next](ports-02.md)
