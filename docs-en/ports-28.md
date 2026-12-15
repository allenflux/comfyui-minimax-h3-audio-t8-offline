# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-27.md) · [Next](ports-29.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 SPEED Plan / 渐进分辨率计划 (Advanced)](#node-271) | `MiniMaxH3SPEEDPlanT8Advanced` | 11 / 1 | `H3_T8_SPEED_PLAN` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced)](#node-272) | `MiniMaxH3SPEEDSpectrumDatasetAccumulateT8Advanced` | 6 / 3 | `H3_T8_SPEED_SPECTRUM_DATASET` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced)](#node-273) | `MiniMaxH3SPEEDSpectrumDatasetFileT8Advanced` | 4 / 1 | `H3_T8_SPEED_SPECTRUM_DATASET` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced)](#node-274) | `MiniMaxH3SPEEDSpectrumDatasetFinalizeT8Advanced` | 4 / 0 | `H3_T8_SPEED_PROFILE` · `STRING` |
| [MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced)](#node-275) | `MiniMaxH3SPEEDSpectrumHarvesterT8Advanced` | 8 / 0 | `H3_T8_SPEED_PROFILE` · `STRING` |
| [MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced)](#node-276) | `MiniMaxH3SPEEDSourceT8Advanced` | 15 / 8 | `H3_T8_SPEED_SOURCE` · `STRING` |
| [MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced)](#node-277) | `MiniMaxH3SPEEDSamplerT8Advanced` | 7 / 0 | `LATENT` · `AUDIO` · `STRING` |
| [MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP)](#node-278) | `MiniMaxH3DualClockAYSScheduleT8Advanced` | 9 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [H3 Semantic Bridge / 应用条件 (T8 EXP)](#node-279) | `MiniMaxH3SemanticBridgeApplyT8` | 2 / 0 | `CONDITIONING` · `STRING` |
| [H3 Semantic Bridge / 模型与设置 (T8 EXP)](#node-280) | `MiniMaxH3SemanticBridgeConfigT8` | 7 / 0 | `T8_SEMANTIC_BRIDGE` · `STRING` |

<a name="node-271"></a>

### MiniMax H3 SPEED Plan / 渐进分辨率计划 (Advanced)

Workflow ID `MiniMaxH3SPEEDPlanT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Plan / 渐进分辨率计划 (Advanced) · wiring diagram](../docs-cn/art/node-271.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `delta` | `FLOAT` | 0.0001 to 0.5 |
| Required | `fallback_policy` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `manual_transition_sigmas` | `STRING` | Text |
| Required | `profile_policy` | `COMBO` | Dropdown |
| Required | `scales` | `STRING` | Text |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 2 to 1000 |
| Required | `transform` | `COMBO` | Dropdown |
| Required | `transition_mode` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| Output 1 | `speed_plan` | `H3_T8_SPEED_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-272"></a>

### MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced)

Workflow ID `MiniMaxH3SPEEDSpectrumDatasetAccumulateT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced) · wiring diagram](../docs-cn/art/node-272.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_id` | `STRING` | Text |
| Required | `checkpoint_fingerprint` | `STRING` | Text |
| Required | `max_temporal_samples` | `INT` | 1 to 512 |
| Required | `task_family` | `COMBO` | Dropdown |
| Required | `vae_fingerprint` | `STRING` | Text |
| Required | `video_latent` | `LATENT` | Latent samples |
| Optional | `dataset_provenance_json` | `STRING` | Text |
| Optional | `previous_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| Optional | `source_entry_json` | `STRING` | Text |
| Output 1 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-273"></a>

### MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced)

Workflow ID `MiniMaxH3SPEEDSpectrumDatasetFileT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced) · wiring diagram](../docs-cn/art/node-273.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `confirm_write` | `BOOLEAN` | Boolean |
| Required | `dataset_name` | `STRING` | Text |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Optional | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| Output 1 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| Output 2 | `file_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-274"></a>

### MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced)

Workflow ID `MiniMaxH3SPEEDSpectrumDatasetFinalizeT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced) · wiring diagram](../docs-cn/art/node-274.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `minimum_independent_clips` | `INT` | 100 to 1000000 |
| Required | `minimum_r_squared` | `FLOAT` | 0.0 to 1.0 |
| Required | `profile_name` | `STRING` | Text |
| Required | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| Output 1 | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-275"></a>

### MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced)

Workflow ID `MiniMaxH3SPEEDSpectrumHarvesterT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced) · wiring diagram](../docs-cn/art/node-275.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_fingerprint` | `STRING` | Text |
| Required | `independent_clip_count` | `INT` | 1 to 1000000 |
| Required | `max_temporal_samples` | `INT` | 1 to 512 |
| Required | `minimum_r_squared` | `FLOAT` | 0.0 to 1.0 |
| Required | `profile_name` | `STRING` | Text |
| Required | `task_family` | `COMBO` | Dropdown |
| Required | `vae_fingerprint` | `STRING` | Text |
| Required | `video_latent` | `LATENT` | Latent samples |
| Output 1 | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-276"></a>

### MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced)

Workflow ID `MiniMaxH3SPEEDSourceT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced) · wiring diagram](../docs-cn/art/node-276.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `checkpoint_fingerprint` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `length` | `INT` | Integer |
| Required | `prompt` | `STRING` | Text |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `vae_fingerprint` | `STRING` | Text |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `speed_source` | `H3_T8_SPEED_SOURCE` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-277"></a>

### MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced)

Workflow ID `MiniMaxH3SPEEDSamplerT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced) · wiring diagram](../docs-cn/art/node-277.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dct_chunk_size` | `INT` | 1 to 1024 |
| Required | `execution_scope` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seed` | `INT` | Integer |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `speed_plan` | `H3_T8_SPEED_PLAN` | — |
| Required | `speed_source` | `H3_T8_SPEED_SOURCE` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `mux_audio` | `AUDIO` | Audio |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `media_map_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-278"></a>

### MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP)

Workflow ID `MiniMaxH3DualClockAYSScheduleT8Advanced` · Menu `T8/MiniMax H3/Sampling/Experimental`

![MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP) · wiring diagram](../docs-cn/art/node-278.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `manual_base_sigmas` | `STRING` | Text |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `schedule_label` | `STRING` | Text |
| Required | `schedule_profile` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-279"></a>

### H3 Semantic Bridge / 应用条件 (T8 EXP)

Workflow ID `MiniMaxH3SemanticBridgeApplyT8` · Menu `T8/MiniMax H3/Semantic Bridge`

![H3 Semantic Bridge / 应用条件 (T8 EXP) · wiring diagram](../docs-cn/art/node-279.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-280"></a>

### H3 Semantic Bridge / 模型与设置 (T8 EXP)

Workflow ID `MiniMaxH3SemanticBridgeConfigT8` · Menu `T8/MiniMax H3/Semantic Bridge`

![H3 Semantic Bridge / 模型与设置 (T8 EXP) · wiring diagram](../docs-cn/art/node-280.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_tokens` | `INT` | 1 to 65536 |
| Required | `device` | `COMBO` | Dropdown |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `magnitude_match` | `COMBO` | Dropdown |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `token_scope` | `COMBO` | Dropdown |
| Output 1 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 2 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-27.md) · [Next](ports-29.md)
