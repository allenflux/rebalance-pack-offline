# Rebalance Pack · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Float 10.00](#node-21) | `Float10` | 1 / 0 | `FLOAT` |
| [Float Exact](#node-22) | `FloatExact` | 1 / 0 | `FLOAT` |
| [Input](#node-23) | `Input` | 1 / 0 | `*` |
| [List String Index](#node-24) | `ListStringIndex` | 2 / 0 | `STRING` |
| [Load Image Full](#node-25) | `LoadImageFull` | 1 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Image Newest](#node-26) | `LoadImageNewest` | 2 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Load Images](#node-27) | `LoadImages` | 3 / 0 | `IMAGE` · `MASK` · `STRING` |
| [Omni Node](#node-28) | `OmniNodeAPI` | 1 / 0 | `*` |
| [Omni Node Guide](#node-29) | `OmniNodeGuide` | 4 / 1 | No outputs |
| [Omni Node Manual](#node-30) | `OmniNode` | 1 / 1 | `*` |

<a name="node-21"></a>

### Float 10.00

Workflow ID `Float10` · Menu `Rebalance-Pack/foundational`

![Float 10.00 · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-22"></a>

### Float Exact

Workflow ID `FloatExact` · Menu `Rebalance-Pack/foundational`

![Float Exact · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-23"></a>

### Input

Workflow ID `Input` · Menu `Rebalance-Pack/foundational`

![Input · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `OUT` | `*` | Wildcard |

<a name="node-24"></a>

### List String Index

Workflow ID `ListStringIndex` · Menu `Rebalance-Pack/foundational`

![List String Index · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `list` | `*` | Connected input |
| Required | `index` | `INT` | 0 to 9999 |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-25"></a>

### Load Image Full

Workflow ID `LoadImageFull` · Menu `Rebalance-Pack/foundational`

![Load Image Full · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `filename` | `STRING` | Text |
| Output 4 | `caption` | `STRING` | Text |
| Output 5 | `metadata` | `STRING` | Text |

<a name="node-26"></a>

### Load Image Newest

Workflow ID `LoadImageNewest` · Menu `Rebalance-Pack/foundational`

![Load Image Newest · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `cap` | `INT` | 1 to 1024 |
| Output 1 | `image` | `IMAGE` | List |
| Output 2 | `mask` | `MASK` | List |
| Output 3 | `filename` | `STRING` | List |
| Output 4 | `caption` | `STRING` | List |
| Output 5 | `metadata` | `STRING` | List |

<a name="node-27"></a>

### Load Images

Workflow ID `LoadImages` · Menu `Rebalance-Pack/foundational`

![Load Images · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `start_index` | `INT` | Integer |
| Required | `cap` | `INT` | 1 to 1024 |
| Output 1 | `image` | `IMAGE` | List |
| Output 2 | `mask` | `MASK` | List |
| Output 3 | `filename` | `STRING` | List |
| Output 4 | `caption` | `STRING` | List |
| Output 5 | `metadata` | `STRING` | List |

<a name="node-28"></a>

### Omni Node

Workflow ID `OmniNodeAPI` · Menu `Rebalance-Pack/foundational`

![Omni Node · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Output 1 | `output_1` | `*` | Wildcard |
| Output 2 | `output_2` | `*` | Wildcard |
| Output 3 | `output_3` | `*` | Wildcard |
| Output 4 | `output_4` | `*` | Wildcard |
| Output 5 | `output_5` | `*` | Wildcard |
| Output 6 | `output_6` | `*` | Wildcard |
| Output 7 | `output_7` | `*` | Wildcard |
| Output 8 | `output_8` | `*` | Wildcard |
| Output 9 | `output_9` | `*` | Wildcard |
| Output 10 | `output_10` | `*` | Wildcard |
| Output 11 | `output_11` | `*` | Wildcard |
| Output 12 | `output_12` | `*` | Wildcard |
| Output 13 | `output_13` | `*` | Wildcard |
| Output 14 | `output_14` | `*` | Wildcard |
| Output 15 | `output_15` | `*` | Wildcard |
| Output 16 | `output_16` | `*` | Wildcard |
| Output 17 | `output_17` | `*` | Wildcard |
| Output 18 | `output_18` | `*` | Wildcard |
| Output 19 | `output_19` | `*` | Wildcard |
| Output 20 | `output_20` | `*` | Wildcard |
| Output 21 | `output_21` | `*` | Wildcard |
| Output 22 | `output_22` | `*` | Wildcard |
| Output 23 | `output_23` | `*` | Wildcard |
| Output 24 | `output_24` | `*` | Wildcard |

<a name="node-29"></a>

### Omni Node Guide

Workflow ID `OmniNodeGuide` · Menu `Rebalance-Pack/foundational`

![Omni Node Guide · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `STRING` | Text |
| Required | `reasoning_effort` | `COMBO` | Dropdown |
| Required | `service_tier` | `COMBO` | Dropdown |
| Optional | `system_prompt` | `STRING` | Connected input |

<a name="node-30"></a>

### Omni Node Manual

Workflow ID `OmniNode` · Menu `Rebalance-Pack/foundational`

![Omni Node Manual · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `code` | `STRING` | Text |
| Optional | `omni_spec` | `STRING` | Text |
| Output 1 | `output_1` | `*` | Wildcard |
| Output 2 | `output_2` | `*` | Wildcard |
| Output 3 | `output_3` | `*` | Wildcard |
| Output 4 | `output_4` | `*` | Wildcard |
| Output 5 | `output_5` | `*` | Wildcard |
| Output 6 | `output_6` | `*` | Wildcard |
| Output 7 | `output_7` | `*` | Wildcard |
| Output 8 | `output_8` | `*` | Wildcard |
| Output 9 | `output_9` | `*` | Wildcard |
| Output 10 | `output_10` | `*` | Wildcard |
| Output 11 | `output_11` | `*` | Wildcard |
| Output 12 | `output_12` | `*` | Wildcard |
| Output 13 | `output_13` | `*` | Wildcard |
| Output 14 | `output_14` | `*` | Wildcard |
| Output 15 | `output_15` | `*` | Wildcard |
| Output 16 | `output_16` | `*` | Wildcard |
| Output 17 | `output_17` | `*` | Wildcard |
| Output 18 | `output_18` | `*` | Wildcard |
| Output 19 | `output_19` | `*` | Wildcard |
| Output 20 | `output_20` | `*` | Wildcard |
| Output 21 | `output_21` | `*` | Wildcard |
| Output 22 | `output_22` | `*` | Wildcard |
| Output 23 | `output_23` | `*` | Wildcard |
| Output 24 | `output_24` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
