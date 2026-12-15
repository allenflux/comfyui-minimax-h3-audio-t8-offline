# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3FastH3V2SetupEXPT8` · Menu `MiniMax H3 T8/Speed/Experimental`

![FastH3 V2 · 8-Step Recipe (T8 EXP) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `min_tokens` | `INT` | 0 to 1048576 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `profile` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-2"></a>

### FastH3 V2 · Actual Dispatch Audit (T8 EXP)

Workflow ID `MiniMaxH3FastH3V2RuntimeAuditEXPT8` · Menu `MiniMax H3 T8/Speed/Experimental`

![FastH3 V2 · Actual Dispatch Audit (T8 EXP) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampled_av_latent` | `LATENT` | Latent samples |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-3"></a>

### H3 Super: Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8)

Workflow ID `MiniMaxH3SolEngineDraftToLTXT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![H3 Super: Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fps` | `FLOAT` | 1.0 to 240.0 |
| Required | `frame_policy` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `target_height` | `INT` | 32 to 16384 |
| Required | `target_width` | `INT` | 32 to 16384 |
| Output 1 | `ltx_encoder_frames` | `IMAGE` | Image batch |
| Output 2 | `encoder_width` | `INT` | Integer |
| Output 3 | `encoder_height` | `INT` | Integer |
| Output 4 | `kept_frames` | `INT` | Integer |
| Output 5 | `dropped_tail_frames` | `INT` | Integer |
| Output 6 | `output_duration_seconds` | `FLOAT` | Float |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-4"></a>

### H3 Super: LTX-2.5 3-Step Refiner Setup (Advanced/T8)

Workflow ID `MiniMaxH3SolEngineLTXRefinerSetupT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![H3 Super: LTX-2.5 3-Step Refiner Setup (Advanced/T8) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `attention_backend` | `COMBO` | Dropdown |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `kernel_precision` | `COMBO` | Dropdown |
| Required | `min_tokens` | `INT` | 0 to 1048576 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `refiner_lora_strength` | `FLOAT` | Float |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-5"></a>

### H3 Super: LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8)

Workflow ID `MiniMaxH3SolEngineLTXIdentityRefinerSetupT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![H3 Super: LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `attention_backend` | `COMBO` | Dropdown |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `kernel_precision` | `COMBO` | Dropdown |
| Required | `manual_sigmas` | `STRING` | Text |
| Required | `min_tokens` | `INT` | 0 to 1048576 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `schedule_mode` | `COMBO` | Dropdown |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `refiner_lora_strength` | `FLOAT` | Float |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-6"></a>

### H3 Super: TAEHV Decode / TAEHV解码 (Advanced/T8)

Workflow ID `MiniMaxH3SolEngineTAEHVDecodeT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![H3 Super: TAEHV Decode / TAEHV解码 (Advanced/T8) · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-7"></a>

### H3 Super: TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8)

Workflow ID `MiniMaxH3SolEngineTAEHVLoaderT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![H3 Super: TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8) · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |

<a name="node-8"></a>

### TAEHV Encode (Legacy/Diagnostic) / TAEHV编码（旧兼容/诊断）

Workflow ID `MiniMaxH3SolEngineTAEHVEncodeT8Advanced` · Menu `T8/MiniMax H3/Acceleration/Experimental`

![TAEHV Encode (Legacy/Diagnostic) / TAEHV编码（旧兼容/诊断） · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `taehv` | `T8_SOL_ENGINE_TAEHV` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-9"></a>

### MiniMax H3 TRT VAE 安装检查 (T8 EXP)

Workflow ID `MiniMaxH3TRTVAECheckEXPT8` · Menu `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 安装检查 (T8 EXP) · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `runtime_directory` | `STRING` | Text |
| Output 1 | `files_present` | `BOOLEAN` | Boolean |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-10"></a>

### MiniMax H3 TRT VAE 本机编译 (T8 EXP)

Workflow ID `MiniMaxH3TRTVAECompileEXPT8` · Menu `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 本机编译 (T8 EXP) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `kind` | `COMBO` | Dropdown |
| Required | `runtime_directory` | `STRING` | Text |
| Required | `timeout_seconds` | `INT` | 1 to 3600 |
| Output 1 | `engine_directory` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Next](ports-02.md)
