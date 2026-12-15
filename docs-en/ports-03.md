# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3PreflightT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Preflight (T8) · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Integer |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `audio_vae` | `VAE` | VAE |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `video_vae` | `VAE` | VAE |
| Output 1 | `ready` | `BOOLEAN` | Boolean |
| Output 2 | `warning_count` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-22"></a>

### MiniMax H3 Prompt Tags (T8)

Workflow ID `MiniMaxH3PromptTagsT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Prompt Tags (T8) · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_count` | `INT` | 0 to 9 |
| Required | `picture_count` | `INT` | 0 to 11 |
| Required | `prompt` | `STRING` | Text |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `source_audio_ordinal` | `INT` | 0 to 9 |
| Required | `strict` | `BOOLEAN` | Boolean |
| Required | `video_count` | `INT` | 0 to 3 |
| Output 1 | `prompt` | `STRING` | Text |
| Output 2 | `report` | `STRING` | Text |

<a name="node-23"></a>

### T8 开头音频静音＋淡入（AUDIO）

Workflow ID `MiniMaxH3AudioOpeningMuteFadeT8` · Menu `T8/MiniMax H3/Audio`

![T8 开头音频静音＋淡入（AUDIO） · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `fade_in_ms` | `FLOAT` | 0.0 to 10000.0 |
| Required | `fps` | `STRING` | Text |
| Required | `mute_first_frames` | `INT` | Integer |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-24"></a>

### T8 末端音频静音＋淡入（VIDEO EXP）

Workflow ID `MiniMaxH3VideoOpeningMuteFadeT8` · Menu `T8/MiniMax H3/Audio`

![T8 末端音频静音＋淡入（VIDEO EXP） · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `fade_in_ms` | `FLOAT` | 0.0 to 10000.0 |
| Required | `mute_first_frames` | `INT` | Integer |
| Required | `video` | `VIDEO` | Video |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-25"></a>

### MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8)

Workflow ID `MiniMaxH3AudioIntegrityAuditT8Advanced` · Menu `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8) · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `clipping_ratio_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `comparison_window_ms` | `FLOAT` | 25.0 to 5000.0 |
| Required | `dc_jump_threshold` | `FLOAT` | 0.0001 to 1.0 |
| Required | `fps` | `FLOAT` | 0.001 to 1000.0 |
| Required | `max_av_delta_ms` | `FLOAT` | 0.0 to 10000.0 |
| Required | `opening_window_ms` | `FLOAT` | 1.0 to 1000.0 |
| Required | `pop_jump_threshold` | `FLOAT` | 0.001 to 2.0 |
| Required | `video_frame_count` | `INT` | Integer |
| Required | `wrap_correlation_threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `pass_audit` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `exact_samples` | `INT` | Integer |
| Output 5 | `duration_seconds` | `FLOAT` | Float |
| Output 6 | `av_delta_ms` | `FLOAT` | Float |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-26"></a>

### MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8)

Workflow ID `MiniMaxH3AudioPerceptualDriftAuditT8Advanced` · Menu `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8) · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `active_rms_floor_dbfs` | `FLOAT` | -100.0 to 0.0 |
| Required | `analysis_window_ms` | `FLOAT` | 100.0 to 2000.0 |
| Required | `candidate_audio` | `AUDIO` | Audio |
| Required | `hop_ms` | `FLOAT` | 20.0 to 1000.0 |
| Required | `level_delta_threshold_db` | `FLOAT` | 0.1 to 40.0 |
| Required | `max_duration_delta_ms` | `FLOAT` | 0.0 to 10000.0 |
| Required | `persistent_window_count` | `INT` | 1 to 100 |
| Required | `reference_audio` | `AUDIO` | Audio |
| Required | `spectral_drift_threshold` | `FLOAT` | 0.01 to 4.0 |
| Output 1 | `candidate_audio` | `AUDIO` | Audio |
| Output 2 | `pass_audit` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `maximum_spectral_drift` | `FLOAT` | Float |
| Output 5 | `maximum_level_delta_db` | `FLOAT` | Float |
| Output 6 | `suspected_start_seconds` | `FLOAT` | Float |
| Output 7 | `suspected_end_seconds` | `FLOAT` | Float |
| Output 8 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-27"></a>

### MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8)

Workflow ID `MiniMaxH3SpeakerRoutingAuditT8Advanced` · Menu `T8/MiniMax H3/Audio/Advanced`

![MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8) · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `descriptor_similarity_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `require_reference_voice` | `BOOLEAN` | Boolean |
| Output 1 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 2 | `pass_audit` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `binding_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-28"></a>

### H16-3 分块 PASS2 · 音频精修（可选）

Workflow ID `DeciiaChunkedPass2Sampler` · Menu `T8/MiniMax H3/Audio/Experimental`

![H16-3 分块 PASS2 · 音频精修（可选） · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_output` | `COMBO` | Dropdown |
| Required | `guider` | `GUIDER` | — |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise` | `NOISE` | — |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `temporal_chunk_frames` | `INT` | 17 to 3600 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 1700 |
| Required | `temporal_strategy` | `COMBO` | Dropdown |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised_output` | `LATENT` | Latent samples |

<a name="node-29"></a>

### H3 Avatar 录音驱动渐进采样（EXP/T8）

Workflow ID `MiniMaxH3AvatarProgressiveEXPT8` · Menu `T8/MiniMax H3/Audio/Experimental`

![H3 Avatar 录音驱动渐进采样（EXP/T8） · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `low_evaluations` | `INT` | 1 to 999 |
| Required | `low_scale` | `FLOAT` | 0.25 to 0.99 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `reserve_vram_mib` | `INT` | 512 to 32768 |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `seed` | `INT` | Integer |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `task` | `COMBO` | Dropdown |
| Required | `upscaler_model` | `COMBO` | Dropdown |
| Optional | `eav_end_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Optional | `eav_g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Optional | `eav_max_workspace_mib` | `INT` | 4 to 512 |
| Optional | `eav_mode` | `COMBO` | Dropdown |
| Optional | `eav_start_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Optional | `eav_tau` | `FLOAT` | -32.0 to 32.0 |
| Optional | `guide_resize` | `COMBO` | Dropdown |
| Optional | `model_hires` | `MODEL` | Diffusion model |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-30"></a>

### MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP)

Workflow ID `MiniMaxH3AudioRefineCompatibilityRouteT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audit` | `H3_T8_AUDIO_REFINE_AUDIT` | — |
| Required | `declared_first_pass_nfe` | `INT` | 4 to 8 |
| Required | `generation_profile` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `refine_model` | `MODEL` | Diffusion model |
| Output 1 | `refine_model` | `MODEL` | Diffusion model |
| Output 2 | `route` | `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` | — |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
