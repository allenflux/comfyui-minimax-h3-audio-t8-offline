# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)](#node-41) | `MiniMaxH3AVDecodeSafetyT8Advanced` | 10 / 0 | `IMAGE` · `AUDIO` · `LATENT` … |
| [MiniMax H3 Multi-Rate Sampler (EXP/T8)](#node-42) | `MiniMaxH3MultiRateSamplerEXPT8` | 6 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced)](#node-43) | `MiniMaxH3ScheduledDriveAudioInjectionT8Advanced` | 15 / 2 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Attention Hooks (T8 Advanced)](#node-44) | `MiniMaxH3AttentionHooksT8Advanced` | 1 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Timed Image Reference (Advanced/T8)](#node-45) | `MiniMaxH3TimedImageReferenceT8Advanced` | 5 / 0 | `CLIP` |
| [MiniMax H3 Timed Video Reference (Advanced EXP/T8)](#node-46) | `MiniMaxH3TimedVideoReferenceT8Advanced` | 7 / 0 | `CLIP` |
| [MiniMax H3 CADS Visual Reference Annealing (Advanced EXP)](#node-47) | `MiniMaxH3CADSVisualReferenceT8Advanced` | 7 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced)](#node-48) | `MiniMaxH3KeyframePlanT8Advanced` | 6 / 1 | `H3_T8_KEYFRAME_PLAN` |
| [MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP)](#node-49) | `MiniMaxH3PromptRelayWindowTextEXPT8` | 2 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced)](#node-50) | `MiniMaxH3MultiKeyframeConditioningT8Advanced` | 19 / 9 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-41"></a>

### MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)

Workflow ID `MiniMaxH3AVDecodeSafetyT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced) · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `maximum_estimated_output_mib` | `FLOAT` | 1.0 to 131072.0 |
| Required | `minimum_current_headroom_mib` | `FLOAT` | 0.0 to 65536.0 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `video_tile_overlap` | `INT` | 0 to 128 |
| Required | `video_tile_size` | `INT` | 2 to 256 |
| Required | `video_tile_temporal` | `INT` | 2 to 4096 |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `generated_audio` | `AUDIO` | Audio |
| Output 3 | `video_latent` | `LATENT` | Latent samples |
| Output 4 | `audio_latent` | `LATENT` | Latent samples |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-42"></a>

### MiniMax H3 Multi-Rate Sampler (EXP/T8)

Workflow ID `MiniMaxH3MultiRateSamplerEXPT8` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Multi-Rate Sampler (EXP/T8) · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_steps` | `INT` | 1 to 1000 |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `video_steps` | `INT` | 1 to 1000 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-43"></a>

### MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced)

Workflow ID `MiniMaxH3ScheduledDriveAudioInjectionT8Advanced` · Menu `T8/MiniMax H3/Audio/Experimental`

![MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced) · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_unverified_patch_stack` | `BOOLEAN` | Boolean |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `drive_audio` | `AUDIO` | Audio |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `envelope` | `COMBO` | Dropdown |
| Required | `injection_seed` | `INT` | Integer |
| Required | `lock_final_audio` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `av_latent` | `LATENT` | Latent samples |
| Output 5 | `mux_audio` | `AUDIO` | Audio |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-44"></a>

### MiniMax H3 Attention Hooks (T8 Advanced)

Workflow ID `MiniMaxH3AttentionHooksT8Advanced` · Menu `T8/MiniMax H3/Compatibility/Advanced`

![MiniMax H3 Attention Hooks (T8 Advanced) · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-45"></a>

### MiniMax H3 Timed Image Reference (Advanced/T8)

Workflow ID `MiniMaxH3TimedImageReferenceT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Advanced`

![MiniMax H3 Timed Image Reference (Advanced/T8) · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `image` | `IMAGE` | Image batch |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `prompt_tag` | `STRING` | Text |
| Required | `time_seconds` | `FLOAT` | 0.0 to 9999.0 |
| Output 1 | `clip` | `CLIP` | Text encoder |

<a name="node-46"></a>

### MiniMax H3 Timed Video Reference (Advanced EXP/T8)

Workflow ID `MiniMaxH3TimedVideoReferenceT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Advanced`

![MiniMax H3 Timed Video Reference (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_fps` | `FLOAT` | 0.5 to 240.0 |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `prompt_tag` | `STRING` | Text |
| Required | `source_fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `target_start_seconds` | `FLOAT` | 0.0 to 9999.0 |
| Required | `video_frames` | `IMAGE` | Image batch |
| Required | `video_size` | `COMBO` | Dropdown |
| Output 1 | `clip` | `CLIP` | Text encoder |

<a name="node-47"></a>

### MiniMax H3 CADS Visual Reference Annealing (Advanced EXP)

Workflow ID `MiniMaxH3CADSVisualReferenceT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 CADS Visual Reference Annealing (Advanced EXP) · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise_mode` | `COMBO` | Dropdown |
| Required | `noise_scale` | `FLOAT` | 0.0 to 2.0 |
| Required | `rescale_mix` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed` | `INT` | Integer |
| Required | `tau1` | `FLOAT` | 0.0 to 1.0 |
| Required | `tau2` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-48"></a>

### MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced)

Workflow ID `MiniMaxH3KeyframePlanT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced) · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `image` | `IMAGE` | Image batch |
| Required | `position` | `FLOAT` | 0.0 to 3600.0 |
| Required | `position_mode` | `COMBO` | Dropdown |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Required | `visual_noise_aug` | `FLOAT` | 0.0 to 1.0 |
| Optional | `previous_plan` | `H3_T8_KEYFRAME_PLAN` | — |
| Output 1 | `keyframe_plan` | `H3_T8_KEYFRAME_PLAN` | — |

<a name="node-49"></a>

### MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP)

Workflow ID `MiniMaxH3PromptRelayWindowTextEXPT8` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP) · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `text_policy` | `COMBO` | Dropdown |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-50"></a>

### MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced)

Workflow ID `MiniMaxH3MultiKeyframeConditioningT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced) · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `first_frame_noise_aug` | `FLOAT` | 0.0 to 1.0 |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `last_frame_noise_aug` | `FLOAT` | 0.0 to 1.0 |
| Required | `length` | `INT` | Integer |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prompt` | `STRING` | Text |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `reference_visual_noise_aug` | `FLOAT` | 0.0 to 1.0 |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `keyframe_plan` | `H3_T8_KEYFRAME_PLAN` | — |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `av_latent` | `LATENT` | Latent samples |
| Output 4 | `mux_audio` | `AUDIO` | Audio |
| Output 5 | `conditioned_prompt` | `STRING` | Text |
| Output 6 | `media_map_json` | `STRING` | Text |
| Output 7 | `keyframe_map_json` | `STRING` | Text |
| Output 8 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
