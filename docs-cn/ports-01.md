# Rebalance Pack · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Conditioning Freeze](#node-1) | `ConditioningFreeze` | 2 / 0 | 执行终点 |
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

工作流标识 `ConditioningFreeze`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Freeze · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `filename` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-2"></a>

### Conditioning Ideogram4 Rebalance

工作流标识 `ConditioningIdeogram4Rebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Ideogram4 Rebalance · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `multiplier` | `FLOAT` | 浮点数 |
| 必填 | `per_layer_weights` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-3"></a>

### Conditioning Krea2 Rebalance

工作流标识 `ConditioningKrea2Rebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Krea2 Rebalance · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `multiplier` | `FLOAT` | 浮点数 |
| 必填 | `per_layer_weights` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-4"></a>

### Conditioning Merge

工作流标识 `ConditioningMerge`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Merge · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `match_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `metric` | `COMBO` | 下拉选项 |
| 必填 | `target_tokens` | `INT` | 0 ～ 4096 |
| 必填 | `distribute` | `BOOLEAN` | 布尔值 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-5"></a>

### Conditioning Merge (List)

工作流标识 `ConditioningMergeList`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Merge (List) · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `match_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `metric` | `COMBO` | 下拉选项 |
| 必填 | `target_tokens` | `INT` | 0 ～ 4096 |
| 必填 | `distribute` | `BOOLEAN` | 布尔值 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-6"></a>

### Conditioning Merge (Multi)

工作流标识 `ConditioningMergeMulti`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Merge (Multi) · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `match_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `metric` | `COMBO` | 下拉选项 |
| 必填 | `target_tokens` | `INT` | 0 ～ 4096 |
| 必填 | `distribute` | `BOOLEAN` | 布尔值 |
| 可选 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_4` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_5` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### Conditioning Unfreeze

工作流标识 `ConditioningUnfreeze`　·　菜单 `Rebalance-Pack/conditioning`

![Conditioning Unfreeze · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `filename` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-8"></a>

### Ideogram 4 Encode Rebalance

工作流标识 `Ideogram4EncodeRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Ideogram 4 Encode Rebalance · 接线图](art/node-008.svg)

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
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-9"></a>

### Ideogram 4 Image Edit Rebalance

工作流标识 `Ideogram4EditRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Ideogram 4 Image Edit Rebalance · 接线图](art/node-009.svg)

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

<a name="node-10"></a>

### Krea 2 Encode Rebalance

工作流标识 `Krea2EncodeRebalance`　·　菜单 `Rebalance-Pack/conditioning`

![Krea 2 Encode Rebalance · 接线图](art/node-010.svg)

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
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
