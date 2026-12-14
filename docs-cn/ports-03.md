# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Preflight (T8)](#node-21) | `MiniMaxH3PreflightT8` | 4 / 7 | `BOOLEAN` · `INT` · `STRING` |
| [MiniMax H3 Prompt Tags (T8)](#node-22) | `MiniMaxH3PromptTagsT8` | 7 / 0 | `STRING` |
| [T8 开头音频静音＋淡入（AUDIO）](#node-23) | `MiniMaxH3AudioOpeningMuteFadeT8` | 5 / 0 | `AUDIO` · `STRING` |
| [T8 末端音频静音＋淡入（VIDEO EXP）](#node-24) | `MiniMaxH3VideoOpeningMuteFadeT8` | 4 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8)](#node-25) | `MiniMaxH3AudioIntegrityAuditT8Advanced` | 10 / 0 | `AUDIO` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8)](#node-26) | `MiniMaxH3AudioPerceptualDriftAuditT8Advanced` | 9 / 0 | `AUDIO` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8)](#node-27) | `MiniMaxH3SpeakerRoutingAuditT8Advanced` | 3 / 0 | `H3_T8_SPEECH_PLAN` · `BOOLEAN` · `STRING` |
| [H16-3 分块 PASS2 · 音频精修（可选）](#node-28) | `DeciiaChunkedPass2Sampler` | 10 / 0 | `LATENT` |
| [H3 Avatar 录音驱动渐进采样（EXP/T8）](#node-29) | `MiniMaxH3AvatarProgressiveEXPT8` | 14 / 8 | `LATENT` · `STRING` |
| [MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP)](#node-30) | `MiniMaxH3AudioRefineCompatibilityRouteT8Advanced` | 5 / 0 | `MODEL` · `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` · `STRING` |

<a name="node-21"></a>

### MiniMax H3 Preflight (T8)

工作流标识 `MiniMaxH3PreflightT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Preflight (T8) · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 2 | `warning_count` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-22"></a>

### MiniMax H3 Prompt Tags (T8)

工作流标识 `MiniMaxH3PromptTagsT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Prompt Tags (T8) · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_count` | `INT` | 0 ～ 9 |
| 必填 | `picture_count` | `INT` | 0 ～ 11 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `source_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `strict` | `BOOLEAN` | 布尔值 |
| 必填 | `video_count` | `INT` | 0 ～ 3 |
| 输出 1 | `prompt` | `STRING` | 文本 |
| 输出 2 | `report` | `STRING` | 文本 |

<a name="node-23"></a>

### T8 开头音频静音＋淡入（AUDIO）

工作流标识 `MiniMaxH3AudioOpeningMuteFadeT8`　·　菜单 `T8/MiniMax H3/Audio`

![T8 开头音频静音＋淡入（AUDIO） · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `fade_in_ms` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `fps` | `STRING` | 文本 |
| 必填 | `mute_first_frames` | `INT` | 整数 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-24"></a>

### T8 末端音频静音＋淡入（VIDEO EXP）

工作流标识 `MiniMaxH3VideoOpeningMuteFadeT8`　·　菜单 `T8/MiniMax H3/Audio`

![T8 末端音频静音＋淡入（VIDEO EXP） · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `fade_in_ms` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `mute_first_frames` | `INT` | 整数 |
| 必填 | `video` | `VIDEO` | 视频 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-25"></a>

### MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8)

工作流标识 `MiniMaxH3AudioIntegrityAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8) · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `clipping_ratio_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `comparison_window_ms` | `FLOAT` | 25.0 ～ 5000.0 |
| 必填 | `dc_jump_threshold` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `fps` | `FLOAT` | 0.001 ～ 1000.0 |
| 必填 | `max_av_delta_ms` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `opening_window_ms` | `FLOAT` | 1.0 ～ 1000.0 |
| 必填 | `pop_jump_threshold` | `FLOAT` | 0.001 ～ 2.0 |
| 必填 | `video_frame_count` | `INT` | 整数 |
| 必填 | `wrap_correlation_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `pass_audit` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `exact_samples` | `INT` | 整数 |
| 输出 5 | `duration_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `av_delta_ms` | `FLOAT` | 浮点数 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-26"></a>

### MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8)

工作流标识 `MiniMaxH3AudioPerceptualDriftAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8) · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `active_rms_floor_dbfs` | `FLOAT` | -100.0 ～ 0.0 |
| 必填 | `analysis_window_ms` | `FLOAT` | 100.0 ～ 2000.0 |
| 必填 | `candidate_audio` | `AUDIO` | 音频 |
| 必填 | `hop_ms` | `FLOAT` | 20.0 ～ 1000.0 |
| 必填 | `level_delta_threshold_db` | `FLOAT` | 0.1 ～ 40.0 |
| 必填 | `max_duration_delta_ms` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `persistent_window_count` | `INT` | 1 ～ 100 |
| 必填 | `reference_audio` | `AUDIO` | 音频 |
| 必填 | `spectral_drift_threshold` | `FLOAT` | 0.01 ～ 4.0 |
| 输出 1 | `candidate_audio` | `AUDIO` | 音频 |
| 输出 2 | `pass_audit` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `maximum_spectral_drift` | `FLOAT` | 浮点数 |
| 输出 5 | `maximum_level_delta_db` | `FLOAT` | 浮点数 |
| 输出 6 | `suspected_start_seconds` | `FLOAT` | 浮点数 |
| 输出 7 | `suspected_end_seconds` | `FLOAT` | 浮点数 |
| 输出 8 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-27"></a>

### MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8)

工作流标识 `MiniMaxH3SpeakerRoutingAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8) · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `descriptor_similarity_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `require_reference_voice` | `BOOLEAN` | 布尔值 |
| 输出 1 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 2 | `pass_audit` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `binding_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-28"></a>

### H16-3 分块 PASS2 · 音频精修（可选）

工作流标识 `DeciiaChunkedPass2Sampler`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![H16-3 分块 PASS2 · 音频精修（可选） · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_output` | `COMBO` | 下拉选项 |
| 必填 | `guider` | `GUIDER` | — |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise` | `NOISE` | — |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `temporal_chunk_frames` | `INT` | 17 ～ 3600 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 1700 |
| 必填 | `temporal_strategy` | `COMBO` | 下拉选项 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_output` | `LATENT` | 潜空间样本 |

<a name="node-29"></a>

### H3 Avatar 录音驱动渐进采样（EXP/T8）

工作流标识 `MiniMaxH3AvatarProgressiveEXPT8`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![H3 Avatar 录音驱动渐进采样（EXP/T8） · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `low_evaluations` | `INT` | 1 ～ 999 |
| 必填 | `low_scale` | `FLOAT` | 0.25 ～ 0.99 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `reserve_vram_mib` | `INT` | 512 ～ 32768 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `task` | `COMBO` | 下拉选项 |
| 必填 | `upscaler_model` | `COMBO` | 下拉选项 |
| 可选 | `eav_end_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `eav_g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 可选 | `eav_max_workspace_mib` | `INT` | 4 ～ 512 |
| 可选 | `eav_mode` | `COMBO` | 下拉选项 |
| 可选 | `eav_start_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `eav_tau` | `FLOAT` | -32.0 ～ 32.0 |
| 可选 | `guide_resize` | `COMBO` | 下拉选项 |
| 可选 | `model_hires` | `MODEL` | 扩散模型 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-30"></a>

### MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP)

工作流标识 `MiniMaxH3AudioRefineCompatibilityRouteT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP) · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| 必填 | `declared_first_pass_nfe` | `INT` | 4 ～ 8 |
| 必填 | `generation_profile` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refine_model` | `MODEL` | 扩散模型 |
| 输出 1 | `refine_model` | `MODEL` | 扩散模型 |
| 输出 2 | `route` | `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` | — |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
