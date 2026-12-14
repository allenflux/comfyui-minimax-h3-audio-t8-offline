# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Audio Refine Audit / 音频精修前置审计 (T8 Advanced EXP)](#node-31) | `MiniMaxH3AudioRefineAuditT8Advanced` | 9 / 1 | `H3_T8_AUDIO_REFINE_AUDIT` · `STRING` |
| [MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP)](#node-32) | `MiniMaxH3AudioRefineCompatibilityPlanT8Advanced` | 4 / 0 | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP)](#node-33) | `MiniMaxH3AudioRefineCompatibilitySetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP)](#node-34) | `MiniMaxH3AudioRefineDualClockSetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP)](#node-35) | `MiniMaxH3AudioRefineDualModelSetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP)](#node-36) | `MiniMaxH3AudioRefineLongVideoDeliveryT8Advanced` | 4 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP)](#node-37) | `MiniMaxH3AudioRefineModelRouteT8Advanced` | 5 / 0 | `MODEL` · `H3_T8_AUDIO_REFINE_MODEL_ROUTE` · `STRING` |
| [MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP)](#node-38) | `MiniMaxH3AudioRefinePhase2PlanT8Advanced` | 4 / 0 | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP)](#node-39) | `MiniMaxH3AudioRefinePlanT8Advanced` | 5 / 0 | `H3_T8_AUDIO_REFINE_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP)](#node-40) | `MiniMaxH3AudioRefineQualityGateT8Advanced` | 11 / 0 | `LATENT` · `AUDIO` · `BOOLEAN` … |

<a name="node-31"></a>

### MiniMax H3 Audio Refine Audit / 音频精修前置审计 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Audit / 音频精修前置审计 (T8 Advanced EXP) · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `conditioned_prompt` | `STRING` | 文本 |
| 必填 | `conditioning_report` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `media_map_json` | `STRING` | 文本 |
| 必填 | `minimum_commit_headroom_gib` | `FLOAT` | 16.0 ～ 512.0 |
| 必填 | `minimum_free_vram_mib` | `INT` | 512 ～ 65536 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `protected_audio` | `AUDIO` | 音频 |
| 输出 1 | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| 输出 2 | `decision` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-32"></a>

### MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineCompatibilityPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP) · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_denoise` | `FLOAT` | 0.35 ～ 0.5 |
| 必填 | `refine_seed` | `INT` | 整数 |
| 必填 | `refine_steps` | `INT` | 4 ～ 4 |
| 必填 | `route` | `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` | — |
| 输出 1 | `plan` | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` | — |
| 输出 2 | `decision` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-33"></a>

### MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineCompatibilitySetupT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP) · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `plan` | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` | — |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refine_model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `noise` | `NOISE` | — |
| 输出 3 | `guider` | `GUIDER` | — |
| 输出 4 | `sampler` | `SAMPLER` | 采样器 |
| 输出 5 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 6 | `latent` | `LATENT` | 潜空间样本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-34"></a>

### MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineDualClockSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP) · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `plan` | `H3_T8_AUDIO_REFINE_PLAN` | — |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `noise` | `NOISE` | — |
| 输出 3 | `guider` | `GUIDER` | — |
| 输出 4 | `sampler` | `SAMPLER` | 采样器 |
| 输出 5 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 6 | `latent` | `LATENT` | 潜空间样本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-35"></a>

### MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineDualModelSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP) · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `plan` | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` | — |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refine_model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `noise` | `NOISE` | — |
| 输出 3 | `guider` | `GUIDER` | — |
| 输出 4 | `sampler` | `SAMPLER` | 采样器 |
| 输出 5 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 6 | `latent` | `LATENT` | 潜空间样本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-36"></a>

### MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineLongVideoDeliveryT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP) · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_selected` | `BOOLEAN` | 布尔值 |
| 必填 | `original_continuation_av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `reviewed_delivery_av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `segment_index` | `INT` | 0 ～ 1000000 |
| 输出 1 | `continuation_av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `delivery_av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-37"></a>

### MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineModelRouteT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP) · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| 必填 | `declared_first_pass_nfe` | `INT` | 4 ～ 4 |
| 必填 | `first_pass_model` | `MODEL` | 扩散模型 |
| 必填 | `refine_model` | `MODEL` | 扩散模型 |
| 必填 | `route_strategy` | `COMBO` | 下拉选项 |
| 输出 1 | `refine_model` | `MODEL` | 扩散模型 |
| 输出 2 | `route` | `H3_T8_AUDIO_REFINE_MODEL_ROUTE` | — |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-38"></a>

### MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefinePhase2PlanT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP) · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_denoise` | `FLOAT` | 0.35 ～ 0.5 |
| 必填 | `refine_seed` | `INT` | 整数 |
| 必填 | `refine_steps` | `INT` | 4 ～ 4 |
| 必填 | `route` | `H3_T8_AUDIO_REFINE_MODEL_ROUTE` | — |
| 输出 1 | `plan` | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` | — |
| 输出 2 | `decision` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-39"></a>

### MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefinePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP) · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_denoise` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| 必填 | `model_strategy` | `COMBO` | 下拉选项 |
| 必填 | `refine_seed` | `INT` | 整数 |
| 必填 | `refine_steps` | `INT` | 1 ～ 8 |
| 输出 1 | `plan` | `H3_T8_AUDIO_REFINE_PLAN` | — |
| 输出 2 | `decision` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-40"></a>

### MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineQualityGateT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP) · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_audio` | `AUDIO` | 音频 |
| 必填 | `candidate_av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `fps` | `FLOAT` | 0.001 ～ 1000.0 |
| 必填 | `level_delta_threshold_db` | `FLOAT` | 0.1 ～ 40.0 |
| 必填 | `maximum_duration_delta_ms` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `original_audio` | `AUDIO` | 音频 |
| 必填 | `original_av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `persistent_window_count` | `INT` | 1 ～ 100 |
| 必填 | `spectral_drift_threshold` | `FLOAT` | 0.01 ～ 4.0 |
| 必填 | `video_frame_count` | `INT` | 整数 |
| 输出 1 | `selected_av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `selected_audio` | `AUDIO` | 音频 |
| 输出 3 | `candidate_selected` | `BOOLEAN` | 布尔值 |
| 输出 4 | `decision` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
