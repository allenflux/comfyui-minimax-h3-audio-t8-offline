# comfyui-minimax-h3-audio-t8-offline 1.86.6

基于 1.86.5 版本的离线包，源包 SHA-256 为 `091e419e2f8bbdd2850fe0d8d8c0ca13aa3dee083ce86ca5bb128587c7cf0c0a`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

# Packaging & Hardening Summary — `comfyui-minimax-h3-audio-t8-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-minimax-h3-audio-t8-offline` |
| Version | `1.86.2` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/T8mars/comfyui-minimax-h3-audio-T8.git` (`unknown`) |
| Python Files Modified | `23` / `1518` |
| OOM Preflight Call Sites Guarded | `2` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `7` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `27` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `1.86.2`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。


## Dev Registry 候选版 1.86.3

由 `comfyui-minimax-h3-audio-t8-offline-1.86.2.zip`（SHA-256 `485cdaa406aa0bccdd4646e0afc070a59c119209a37abe74534fdb51ff65e478`）重打包。发布者为 `allenflux`，保留原始运行时代码、资产与许可声明。此版先暂存于 Registry，实际工作流与索引在统一复验后更新。

## Security Hardening (1.86.8, 2026-12-26)

- Blocked arbitrary environment-variable credential exfiltration in `MiniMaxH3ContextIRProviderT8Advanced` (`h3_t8/context_ir_advanced.py`) and `MiniMaxH3PromptProviderRouterT8Advanced` (`h3_t8/prompt_provider_advanced.py`): restricted `api_key_env` strictly to `{T8_CONTEXT_IR_API_KEY, T8_PROMPT_PROVIDER_API_KEY, OPENAI_API_KEY}`, enforced trusted endpoint allowlisting before forwarding env keys, and disabled HTTP redirects.
- Replaced unbounded SpyNet model download in `network_vrt_pair_qkv_video_fuse.py` with bounded streaming download (10s/30s/300s, 512 MiB cap).
- Added `https://p0-recall-relay.inaiai.com` to default trusted HTTPS allowlist in `_safe_net.py`.
