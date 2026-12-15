# Rebalance Pack

简体中文 · [English](README.en.md)

## 简介

合并、冻结或重新平衡多组生成条件，便于独立调整不同提示词的影响。

**主要功能**

- 可同时处理最多五组生成条件
- 分别控制匹配比例和混合强度
- 可冻结或恢复条件调整

<details>
<summary>常用参数的可选值</summary>

- [Conditioning Merge (Multi)](docs-cn/ports-01.md#node-6) · `mode`  
  `top_match` · `average` · `norm_average` · `weighted` · `norm_weighted` · `add` · `subtract` · `max_magnitude` · `min_magnitude` · `concat` · `difference` · `orthogonal`

</details>

<a name="catalog"></a>

[查看全部 45 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>调整主体和背景的提示词权重</summary>

把主体与背景描述分别编码，合并条件后调整它们对构图的影响。固定随机种子，逐次改变权重，观察主体大小与背景细节如何变化。

相关节点　[Conditioning Merge (Multi)](docs-cn/ports-01.md#node-6)

![调整主体和背景的提示词权重](docs-cn/art/workflow.svg)

![Conditioning Merge (Multi) 接线图](docs-cn/art/node-006.svg)

</details>

<details>
<summary>用色值创建底图</summary>

用十六进制色值 `#7251d0` 填充整张画布。

示例节点　[Color Image](docs-cn/ports-02.md#node-18)

![用色值创建底图](docs-cn/art/node-018.svg)

</details>

## ComfyUI 工作流

[用色值创建底图 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/124-solid-color.json)

预览图尺寸应为 `96 × 64` 像素。

[用完整上下文合成多张参考图 · JSON](workflows/Krea%202%20Edit%20%28Full%20Context%29.json) · [用三张参考图编辑同一场景 · JSON](workflows/krea2_image_edit_workflow%20%283%29.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install rebalance-pack-offline@2.3.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Conditioning Merge (Multi)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# rebalance-pack-offline

Offline-ready, memory-guarded repackaging of [Rebalance-Pack](https://github.com/nova452/Rebalance-Pack.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`11` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
