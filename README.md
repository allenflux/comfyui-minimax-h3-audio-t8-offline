# MiniMax H3 Audio T8

简体中文 · [English](README.en.md)

## 简介

为 MiniMax H3 组织音视频联合采样与解码。

**主要功能**

- 支持音视频潜变量的合并与拆分
- 解码前可设置预计输出上限与最低可用内存
- 分块解码可调空间尺寸、重叠范围和时间跨度

<a name="catalog"></a>

[查看全部 371 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>联合处理并解码音视频</summary>

将画面和声音的潜变量合并后联合采样，长片段可按时间分块做第二轮采样。解码前先估算输出占用，再分别取出视频帧和音轨。

相关节点　[MiniMax H3 AV Latent Builder (T8 Advanced)](docs-cn/ports-08.md#node-78) · [MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)](docs-cn/ports-05.md#node-41) · [MiniMax H3 AV Decode (T8)](docs-cn/ports-02.md#node-17)

![联合处理并解码音视频](docs-cn/art/workflow.svg)

![MiniMax H3 AV Latent Builder (T8 Advanced) 接线图](docs-cn/art/node-078.svg)

</details>

<details>
<summary>按秒截取片段开头</summary>

按 `24 fps` 计算，从五帧序列的起点截取 `0.125` 秒。

示例节点　[MiniMax H3 Output Trim (T8)](docs-cn/ports-02.md#node-20)

![按秒截取片段开头](docs-cn/art/node-020.svg)

</details>

## ComfyUI 工作流

[按秒截取片段开头 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/064-h3-trim.json)

预览图尺寸应为 `64 × 64` 像素。

[同步生成屋顶雨景与雨声 · JSON](examples/workflows/01-basic-generation/2026-08-06_H3_Turbo_Stable_4V4A.json) · [锁定原声生成演唱片段 · JSON](examples/workflows/02-audio-control/2026-08-06_H3_Audio_Lock_Source_Stable_4V4A.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-minimax-h3-audio-t8-offline@1.86.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `MiniMax H3 AV Decode (T8)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-minimax-h3-audio-t8-offline

Offline-ready, memory-guarded repackaging of [comfyui-minimax-h3-audio-T8](https://github.com/T8mars/comfyui-minimax-h3-audio-T8.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`2` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `7` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `27` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
