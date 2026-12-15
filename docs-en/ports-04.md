# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3AudioRefineAuditT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Audit / 音频精修前置审计 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `conditioned_prompt` | `STRING` | Text |
| Required | `conditioning_report` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `media_map_json` | `STRING` | Text |
| Required | `minimum_commit_headroom_gib` | `FLOAT` | 16.0 to 512.0 |
| Required | `minimum_free_vram_mib` | `INT` | 512 to 65536 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Optional | `protected_audio` | `AUDIO` | Audio |
| Output 1 | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| Output 2 | `decision` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-32"></a>

### MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineCompatibilityPlanT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_denoise` | `FLOAT` | 0.35 to 0.5 |
| Required | `refine_seed` | `INT` | Integer |
| Required | `refine_steps` | `INT` | 4 to 4 |
| Required | `route` | `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` | — |
| Output 1 | `plan` | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` | — |
| Output 2 | `decision` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-33"></a>

### MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineCompatibilitySetupT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `plan` | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` | — |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `refine_model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `noise` | `NOISE` | — |
| Output 3 | `guider` | `GUIDER` | — |
| Output 4 | `sampler` | `SAMPLER` | Sampler |
| Output 5 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 6 | `latent` | `LATENT` | Latent samples |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-34"></a>

### MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineDualClockSetupT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `plan` | `H3_T8_AUDIO_REFINE_PLAN` | — |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `noise` | `NOISE` | — |
| Output 3 | `guider` | `GUIDER` | — |
| Output 4 | `sampler` | `SAMPLER` | Sampler |
| Output 5 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 6 | `latent` | `LATENT` | Latent samples |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-35"></a>

### MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineDualModelSetupT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `plan` | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` | — |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `refine_model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `noise` | `NOISE` | — |
| Output 3 | `guider` | `GUIDER` | — |
| Output 4 | `sampler` | `SAMPLER` | Sampler |
| Output 5 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 6 | `latent` | `LATENT` | Latent samples |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-36"></a>

### MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineLongVideoDeliveryT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_selected` | `BOOLEAN` | Boolean |
| Required | `original_continuation_av_latent` | `LATENT` | Latent samples |
| Required | `reviewed_delivery_av_latent` | `LATENT` | Latent samples |
| Required | `segment_index` | `INT` | 0 to 1000000 |
| Output 1 | `continuation_av_latent` | `LATENT` | Latent samples |
| Output 2 | `delivery_av_latent` | `LATENT` | Latent samples |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-37"></a>

### MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineModelRouteT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| Required | `declared_first_pass_nfe` | `INT` | 4 to 4 |
| Required | `first_pass_model` | `MODEL` | Diffusion model |
| Required | `refine_model` | `MODEL` | Diffusion model |
| Required | `route_strategy` | `COMBO` | Dropdown |
| Output 1 | `refine_model` | `MODEL` | Diffusion model |
| Output 2 | `route` | `H3_T8_AUDIO_REFINE_MODEL_ROUTE` | — |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-38"></a>

### MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefinePhase2PlanT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_denoise` | `FLOAT` | 0.35 to 0.5 |
| Required | `refine_seed` | `INT` | Integer |
| Required | `refine_steps` | `INT` | 4 to 4 |
| Required | `route` | `H3_T8_AUDIO_REFINE_MODEL_ROUTE` | — |
| Output 1 | `plan` | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` | — |
| Output 2 | `decision` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-39"></a>

### MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefinePlanT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_denoise` | `FLOAT` | 0.01 to 1.0 |
| Required | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| Required | `model_strategy` | `COMBO` | Dropdown |
| Required | `refine_seed` | `INT` | Integer |
| Required | `refine_steps` | `INT` | 1 to 8 |
| Output 1 | `plan` | `H3_T8_AUDIO_REFINE_PLAN` | — |
| Output 2 | `decision` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-40"></a>

### MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineQualityGateT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_audio` | `AUDIO` | Audio |
| Required | `candidate_av_latent` | `LATENT` | Latent samples |
| Required | `fps` | `FLOAT` | 0.001 to 1000.0 |
| Required | `level_delta_threshold_db` | `FLOAT` | 0.1 to 40.0 |
| Required | `maximum_duration_delta_ms` | `FLOAT` | 0.0 to 10000.0 |
| Required | `original_audio` | `AUDIO` | Audio |
| Required | `original_av_latent` | `LATENT` | Latent samples |
| Required | `persistent_window_count` | `INT` | 1 to 100 |
| Required | `spectral_drift_threshold` | `FLOAT` | 0.01 to 4.0 |
| Required | `video_frame_count` | `INT` | Integer |
| Output 1 | `selected_av_latent` | `LATENT` | Latent samples |
| Output 2 | `selected_audio` | `AUDIO` | Audio |
| Output 3 | `candidate_selected` | `BOOLEAN` | Boolean |
| Output 4 | `decision` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
