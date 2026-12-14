# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-27.md)　·　[下一页](ports-29.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3SPEEDPlanT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Plan / 渐进分辨率计划 (Advanced) · 接线图](art/node-271.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `delta` | `FLOAT` | 0.0001 ～ 0.5 |
| 必填 | `fallback_policy` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `manual_transition_sigmas` | `STRING` | 文本 |
| 必填 | `profile_policy` | `COMBO` | 下拉选项 |
| 必填 | `scales` | `STRING` | 文本 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 2 ～ 1000 |
| 必填 | `transform` | `COMBO` | 下拉选项 |
| 必填 | `transition_mode` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| 输出 1 | `speed_plan` | `H3_T8_SPEED_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-272"></a>

### MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced)

工作流标识 `MiniMaxH3SPEEDSpectrumDatasetAccumulateT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced) · 接线图](art/node-272.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_id` | `STRING` | 文本 |
| 必填 | `checkpoint_fingerprint` | `STRING` | 文本 |
| 必填 | `max_temporal_samples` | `INT` | 1 ～ 512 |
| 必填 | `task_family` | `COMBO` | 下拉选项 |
| 必填 | `vae_fingerprint` | `STRING` | 文本 |
| 必填 | `video_latent` | `LATENT` | 潜空间样本 |
| 可选 | `dataset_provenance_json` | `STRING` | 文本 |
| 可选 | `previous_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| 可选 | `source_entry_json` | `STRING` | 文本 |
| 输出 1 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-273"></a>

### MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced)

工作流标识 `MiniMaxH3SPEEDSpectrumDatasetFileT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced) · 接线图](art/node-273.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `confirm_write` | `BOOLEAN` | 布尔值 |
| 必填 | `dataset_name` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 可选 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| 输出 1 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| 输出 2 | `file_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-274"></a>

### MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced)

工作流标识 `MiniMaxH3SPEEDSpectrumDatasetFinalizeT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced) · 接线图](art/node-274.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `minimum_independent_clips` | `INT` | 100 ～ 1000000 |
| 必填 | `minimum_r_squared` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `profile_name` | `STRING` | 文本 |
| 必填 | `spectrum_dataset` | `H3_T8_SPEED_SPECTRUM_DATASET` | — |
| 输出 1 | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-275"></a>

### MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced)

工作流标识 `MiniMaxH3SPEEDSpectrumHarvesterT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced) · 接线图](art/node-275.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_fingerprint` | `STRING` | 文本 |
| 必填 | `independent_clip_count` | `INT` | 1 ～ 1000000 |
| 必填 | `max_temporal_samples` | `INT` | 1 ～ 512 |
| 必填 | `minimum_r_squared` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `profile_name` | `STRING` | 文本 |
| 必填 | `task_family` | `COMBO` | 下拉选项 |
| 必填 | `vae_fingerprint` | `STRING` | 文本 |
| 必填 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `spectrum_profile` | `H3_T8_SPEED_PROFILE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-276"></a>

### MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced)

工作流标识 `MiniMaxH3SPEEDSourceT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced) · 接线图](art/node-276.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `checkpoint_fingerprint` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `vae_fingerprint` | `STRING` | 文本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `speed_source` | `H3_T8_SPEED_SOURCE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-277"></a>

### MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced)

工作流标识 `MiniMaxH3SPEEDSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced) · 接线图](art/node-277.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dct_chunk_size` | `INT` | 1 ～ 1024 |
| 必填 | `execution_scope` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `speed_plan` | `H3_T8_SPEED_PLAN` | — |
| 必填 | `speed_source` | `H3_T8_SPEED_SOURCE` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `mux_audio` | `AUDIO` | 音频 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `media_map_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-278"></a>

### MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP)

工作流标识 `MiniMaxH3DualClockAYSScheduleT8Advanced`　·　菜单 `T8/MiniMax H3/Sampling/Experimental`

![MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP) · 接线图](art/node-278.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `manual_base_sigmas` | `STRING` | 文本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `schedule_label` | `STRING` | 文本 |
| 必填 | `schedule_profile` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-279"></a>

### H3 Semantic Bridge / 应用条件 (T8 EXP)

工作流标识 `MiniMaxH3SemanticBridgeApplyT8`　·　菜单 `T8/MiniMax H3/Semantic Bridge`

![H3 Semantic Bridge / 应用条件 (T8 EXP) · 接线图](art/node-279.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-280"></a>

### H3 Semantic Bridge / 模型与设置 (T8 EXP)

工作流标识 `MiniMaxH3SemanticBridgeConfigT8`　·　菜单 `T8/MiniMax H3/Semantic Bridge`

![H3 Semantic Bridge / 模型与设置 (T8 EXP) · 接线图](art/node-280.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_tokens` | `INT` | 1 ～ 65536 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `magnitude_match` | `COMBO` | 下拉选项 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `token_scope` | `COMBO` | 下拉选项 |
| 输出 1 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-27.md)　·　[下一页](ports-29.md)
