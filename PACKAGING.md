# rebalance-pack-offline 2.3.5

基于 2.3.4 版本的离线包，源包 SHA-256 为 `8d62868de63503bc33aa8fee7eca0973fd6a19c67890937e39e028ddc74cfdcb`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

## Dev Registry 2.3.4
保留原节点 ID、参数与输出。Omni 不再直接运行粘贴或生成的 Python。管理员审核后单独安装节点，将 code 或 omni_code 原始 UTF-8 文本的 SHA-256 映射至该节点的 class_type，例如 COMFYUI_REBALANCE_OMNI_MAP='{"<64位摘要>":"ReviewedNode"}'。未配置时拒绝执行，参数与函数从已安装的节点读取。OmniNodeGuide 默认断网，只有管理员设置 COMFYUI_REBALANCE_ALLOW_OPENROUTER=1 时才可手动调用。api_key 可以留空并由管理员配置 OPENROUTER_API_KEY。避免将密钥保存在工作流里。
媒体文件默认限于 input、output，管理员可用 COMFYUI_REBALANCE_MEDIA_ROOTS 配置其他只读素材目录。conditioning.pt 存放在 input/conditioning，仅支持张量与基础类型。采用安全读取和原子写入。
在 ComfyUI 0.46.0、Linux amd64、2.5 GiB、断网 CPU 中核对清单和本地限制。GPU 推理、真实服务和多包联调待测。

# Packaging & Hardening Summary — `rebalance-pack-offline`

| Field | Value |
| --- | --- |
| Package Name | `rebalance-pack-offline` |
| Version | `2.3.1` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/nova452/Rebalance-Pack.git` (`unknown`) |
| Python Files Modified | `3` / `10` |
| OOM Preflight Call Sites Guarded | `11` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `0` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `0` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |


## Registry 候选版 2.3.2

采集版 2.3.1 的 SHA-256 为 `566a92bb4a07ed20ed73c2ee70067802f9adbf5ae2e90b1e83eebf81b0b82f99`。用对应的断网 ComfyUI 0.46.0 运行结果生成 `comfy-nodes.json`。保留现有节点标识与源码，候选版只更新清单、版本和本条记录。候选包完整的工作流、内存和 Registry 发布验收尚待核对。


## Dev Registry 候选版 2.3.3

发布者调整为 `allenflux`。运行时代码、资源、包内节点清单和许可证与上一候选版相同。本候选版继续等待代表性工作流验收和签名发布。

## Security Hardening (2.3.6, 2026-12-26)

- Disabled `POST /rebalance_pack/omni_build` in `omni_nodes.py` (returns HTTP 403) to eliminate outbound code-generation requests alongside the existing `COMFYUI_REBALANCE_OMNI_MAP` exec lock.
