# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FastH3 V2 · 8-Step Recipe (T8 EXP)](#node-1) | `MiniMaxH3FastH3V2SetupEXPT8` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [FastH3 V2 · Actual Dispatch Audit (T8 EXP)](#node-2) | `MiniMaxH3FastH3V2RuntimeAuditEXPT8` | 2 / 0 | `LATENT` · `STRING` |
| [H3 Super: Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8)](#node-3) | `MiniMaxH3SolEngineDraftToLTXT8Advanced` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` … |
| [H3 Super: LTX-2.5 3-Step Refiner Setup (Advanced/T8)](#node-4) | `MiniMaxH3SolEngineLTXRefinerSetupT8Advanced` | 6 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [H3 Super: LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8)](#node-5) | `MiniMaxH3SolEngineLTXIdentityRefinerSetupT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [H3 Super: TAEHV Decode / TAEHV解码 (Advanced/T8)](#node-6) | `MiniMaxH3SolEngineTAEHVDecodeT8Advanced` | 4 / 0 | `IMAGE` · `STRING` |
| [H3 Super: TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8)](#node-7) | `MiniMaxH3SolEngineTAEHVLoaderT8Advanced` | 1 / 0 | `T8_SOL_ENGINE_TAEHV` |
| [TAEHV Encode (Legacy/Diagnostic) / TAEHV编码（旧兼容/诊断）](#node-8) | `MiniMaxH3SolEngineTAEHVEncodeT8Advanced` | 4 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 TRT VAE 安装检查 (T8 EXP)](#node-9) | `MiniMaxH3TRTVAECheckEXPT8` | 1 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 TRT VAE 本机编译 (T8 EXP)](#node-10) | `MiniMaxH3TRTVAECompileEXPT8` | 3 / 0 | `STRING` |

<a name="node-1"></a>

### FastH3 V2 · 8-Step Recipe (T8 EXP)

工作流标识 `MiniMaxH3FastH3V2SetupEXPT8`　·　菜单 `MiniMax H3 T8/Speed/Experimental`

```mermaid
flowchart LR
    N["FastH3 V2 · 8-Step Recipe (T8 EXP)"]
    A["av_latent · LATENT<br/>min_tokens · INT<br/>model · MODEL<br/>profile · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `min_tokens` | `INT` | 0 ～ 1048576 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-2"></a>

### FastH3 V2 · Actual Dispatch Audit (T8 EXP)

工作流标识 `MiniMaxH3FastH3V2RuntimeAuditEXPT8`　·　菜单 `MiniMax H3 T8/Speed/Experimental`

```mermaid
flowchart LR
    N["FastH3 V2 · Actual Dispatch Audit (T8 EXP)"]
    A["model · MODEL<br/>sampled_av_latent · LATENT"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampled_av_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-3"></a>

### H3 Super: Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8)

工作流标识 `MiniMaxH3SolEngineDraftToLTXT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["H3 Super  Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8)"]
    A["fps · FLOAT<br/>frame_policy · COMBO<br/>frames · IMAGE<br/>target_height · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["ltx_encoder_frames · IMAGE<br/>encoder_width · INT<br/>encoder_height · INT<br/>kept_frames · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fps` | `FLOAT` | 1.0 ～ 240.0 |
| 必填 | `frame_policy` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `target_height` | `INT` | 32 ～ 16384 |
| 必填 | `target_width` | `INT` | 32 ～ 16384 |
| 输出 1 | `ltx_encoder_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `encoder_width` | `INT` | 整数 |
| 输出 3 | `encoder_height` | `INT` | 整数 |
| 输出 4 | `kept_frames` | `INT` | 整数 |
| 输出 5 | `dropped_tail_frames` | `INT` | 整数 |
| 输出 6 | `output_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-4"></a>

### H3 Super: LTX-2.5 3-Step Refiner Setup (Advanced/T8)

工作流标识 `MiniMaxH3SolEngineLTXRefinerSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["H3 Super  LTX-2.5 3-Step Refiner Setup (Advanced/T8)"]
    A["attention_backend · COMBO<br/>enabled · BOOLEAN<br/>kernel_precision · COMBO<br/>min_tokens · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>refiner_lora_strength · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `attention_backend` | `COMBO` | 下拉选项 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `kernel_precision` | `COMBO` | 下拉选项 |
| 必填 | `min_tokens` | `INT` | 0 ～ 1048576 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `refiner_lora_strength` | `FLOAT` | 浮点数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-5"></a>

### H3 Super: LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8)

工作流标识 `MiniMaxH3SolEngineLTXIdentityRefinerSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["H3 Super  LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8)"]
    A["attention_backend · COMBO<br/>enabled · BOOLEAN<br/>kernel_precision · COMBO<br/>manual_sigmas · STRING<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>refiner_lora_strength · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `attention_backend` | `COMBO` | 下拉选项 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `kernel_precision` | `COMBO` | 下拉选项 |
| 必填 | `manual_sigmas` | `STRING` | 文本 |
| 必填 | `min_tokens` | `INT` | 0 ～ 1048576 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `schedule_mode` | `COMBO` | 下拉选项 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `refiner_lora_strength` | `FLOAT` | 浮点数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-6"></a>

### H3 Super: TAEHV Decode / TAEHV解码 (Advanced/T8)

工作流标识 `MiniMaxH3SolEngineTAEHVDecodeT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["H3 Super  TAEHV Decode / TAEHV解码 (Advanced/T8)"]
    A["execution_mode · COMBO<br/>latent · LATENT<br/>precision · COMBO<br/>taehv · T8_SOL_ENGINE_TAEHV"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-7"></a>

### H3 Super: TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8)

工作流标识 `MiniMaxH3SolEngineTAEHVLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["H3 Super  TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8)"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["taehv · T8_SOL_ENGINE_TAEHV"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |

<a name="node-8"></a>

### TAEHV Encode (Legacy/Diagnostic) / TAEHV编码（旧兼容/诊断）

工作流标识 `MiniMaxH3SolEngineTAEHVEncodeT8Advanced`　·　菜单 `T8/MiniMax H3/Acceleration/Experimental`

```mermaid
flowchart LR
    N["TAEHV Encode (Legacy/Diagnostic) / TAEHV编码 旧兼容/诊断"]
    A["execution_mode · COMBO<br/>frames · IMAGE<br/>precision · COMBO<br/>taehv · T8_SOL_ENGINE_TAEHV"] -->|必填| N
    N -->|输出| Z["latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-9"></a>

### MiniMax H3 TRT VAE 安装检查 (T8 EXP)

工作流标识 `MiniMaxH3TRTVAECheckEXPT8`　·　菜单 `T8/MiniMax H3/Acceleration/TRT VAE`

```mermaid
flowchart LR
    N["MiniMax H3 TRT VAE 安装检查 (T8 EXP)"]
    A["runtime_directory · STRING"] -->|必填| N
    N -->|输出| Z["files_present · BOOLEAN<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `runtime_directory` | `STRING` | 文本 |
| 输出 1 | `files_present` | `BOOLEAN` | 布尔值 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-10"></a>

### MiniMax H3 TRT VAE 本机编译 (T8 EXP)

工作流标识 `MiniMaxH3TRTVAECompileEXPT8`　·　菜单 `T8/MiniMax H3/Acceleration/TRT VAE`

```mermaid
flowchart LR
    N["MiniMax H3 TRT VAE 本机编译 (T8 EXP)"]
    A["kind · COMBO<br/>runtime_directory · STRING<br/>timeout_seconds · INT"] -->|必填| N
    N -->|输出| Z["engine_directory · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `kind` | `COMBO` | 下拉选项 |
| 必填 | `runtime_directory` | `STRING` | 文本 |
| 必填 | `timeout_seconds` | `INT` | 1 ～ 3600 |
| 输出 1 | `engine_directory` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
