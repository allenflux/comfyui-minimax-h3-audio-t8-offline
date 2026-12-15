# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 TRT VAE 编码＋解码 (T8 EXP)](#node-11) | `MiniMaxH3TRTVAEFullEXPT8` | 6 / 0 | `VAE` · `STRING` |
| [MiniMax H3 TRT VAE 解码加速 (T8 EXP)](#node-12) | `MiniMaxH3TRTVAEDecoderEXPT8` | 4 / 0 | `VAE` · `STRING` |
| [MiniMax H3 Audio Conditioning (T8)](#node-13) | `MiniMaxH3AudioConditioningT8` | 15 / 10 | `CONDITIONING` · `LATENT` · `AUDIO` … |
| [MiniMax H3 Audio Latent Control (T8)](#node-14) | `MiniMaxH3AudioLatentControlT8` | 5 / 0 | `LATENT` · `AUDIO` |
| [MiniMax H3 Audio Mix (T8)](#node-15) | `MiniMaxH3AudioMixT8` | 7 / 0 | `AUDIO` |
| [MiniMax H3 Audio Window (T8)](#node-16) | `MiniMaxH3AudioWindowT8` | 6 / 0 | `AUDIO` · `INT` · `FLOAT` … |
| [MiniMax H3 AV Decode (T8)](#node-17) | `MiniMaxH3AVDecodeT8` | 3 / 0 | `IMAGE` · `AUDIO` · `LATENT` |
| [MiniMax H3 Dual-Clock Sampler (T8)](#node-18) | `MiniMaxH3DualClockSamplerT8` | 5 / 2 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Duration Planner (T8)](#node-19) | `MiniMaxH3DurationPlannerT8` | 6 / 0 | `INT` · `FLOAT` · `STRING` |
| [MiniMax H3 Output Trim (T8)](#node-20) | `MiniMaxH3OutputTrimT8` | 4 / 1 | `IMAGE` · `AUDIO` · `STRING` |

<a name="node-11"></a>

### MiniMax H3 TRT VAE 编码＋解码 (T8 EXP)

Workflow ID `MiniMaxH3TRTVAEFullEXPT8` · Menu `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 编码＋解码 (T8 EXP) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cpu_output_budget_mib` | `INT` | 64 to 8192 |
| Required | `decoder_engine` | `COMBO` | Dropdown |
| Required | `image_encoder_engine` | `COMBO` | Dropdown |
| Required | `native_video_vae` | `COMBO` | Dropdown |
| Required | `runtime_directory` | `STRING` | Text |
| Required | `video_encoder_engine` | `COMBO` | Dropdown |
| Output 1 | `video_vae` | `VAE` | VAE |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-12"></a>

### MiniMax H3 TRT VAE 解码加速 (T8 EXP)

Workflow ID `MiniMaxH3TRTVAEDecoderEXPT8` · Menu `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 解码加速 (T8 EXP) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cpu_output_budget_mib` | `INT` | 64 to 8192 |
| Required | `decoder_engine` | `COMBO` | Dropdown |
| Required | `native_video_vae` | `COMBO` | Dropdown |
| Required | `runtime_directory` | `STRING` | Text |
| Output 1 | `video_vae` | `VAE` | VAE |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-13"></a>

### MiniMax H3 Audio Conditioning (T8)

Workflow ID `MiniMaxH3AudioConditioningT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Conditioning (T8) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Integer |
| Required | `prompt` | `STRING` | Text |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `allow_above_reference_area` | `BOOLEAN` | Boolean |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `mux_audio` | `AUDIO` | Audio |
| Output 4 | `conditioned_prompt` | `STRING` | Text |
| Output 5 | `media_map_json` | `STRING` | Text |
| Output 6 | `report` | `STRING` | Text |

<a name="node-14"></a>

### MiniMax H3 Audio Latent Control (T8)

Workflow ID `MiniMaxH3AudioLatentControlT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Latent Control (T8) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `source_audio` | `AUDIO` | Audio |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `source_audio` | `AUDIO` | Audio |

<a name="node-15"></a>

### MiniMax H3 Audio Mix (T8)

Workflow ID `MiniMaxH3AudioMixT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Mix (T8) · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `duck_generated` | `FLOAT` | 0.0 to 1.0 |
| Required | `generated_audio` | `AUDIO` | Audio |
| Required | `generated_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Required | `output_sample_rate` | `COMBO` | Dropdown |
| Required | `peak_limit_dbfs` | `FLOAT` | -12.0 to 0.0 |
| Required | `source_audio` | `AUDIO` | Audio |
| Required | `source_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Output 1 | `mixed_audio` | `AUDIO` | Audio |

<a name="node-16"></a>

### MiniMax H3 Audio Window (T8)

Workflow ID `MiniMaxH3AudioWindowT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Window (T8) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `cooldown_seconds` | `FLOAT` | 0.0 to 60.0 |
| Required | `ensure_minimum_context` | `BOOLEAN` | Boolean |
| Required | `scene_duration_seconds` | `FLOAT` | Float |
| Required | `scene_start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Required | `warmup_seconds` | `FLOAT` | 0.0 to 60.0 |
| Output 1 | `context_audio` | `AUDIO` | Audio |
| Output 2 | `length` | `INT` | Integer |
| Output 3 | `final_trim_start_seconds` | `FLOAT` | Float |
| Output 4 | `final_duration_seconds` | `FLOAT` | Float |
| Output 5 | `prompt_timing_note` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-17"></a>

### MiniMax H3 AV Decode (T8)

Workflow ID `MiniMaxH3AVDecodeT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 AV Decode (T8) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `generated_audio` | `AUDIO` | Audio |
| Output 3 | `video_latent` | `LATENT` | Latent samples |
| Output 4 | `audio_latent` | `LATENT` | Latent samples |

<a name="node-18"></a>

### MiniMax H3 Dual-Clock Sampler (T8)

Workflow ID `MiniMaxH3DualClockSamplerT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Dual-Clock Sampler (T8) · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Optional | `sampler_name` | `COMBO` | Dropdown |
| Optional | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-19"></a>

### MiniMax H3 Duration Planner (T8)

Workflow ID `MiniMaxH3DurationPlannerT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Duration Planner (T8) · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cooldown_seconds` | `FLOAT` | 0.0 to 60.0 |
| Required | `ensure_minimum_context` | `BOOLEAN` | Boolean |
| Required | `scene_duration_seconds` | `FLOAT` | Float |
| Required | `scene_start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Required | `source_duration_seconds` | `FLOAT` | Float |
| Required | `warmup_seconds` | `FLOAT` | 0.0 to 60.0 |
| Output 1 | `length` | `INT` | Integer |
| Output 2 | `render_duration_seconds` | `FLOAT` | Float |
| Output 3 | `source_slice_start_seconds` | `FLOAT` | Float |
| Output 4 | `source_slice_duration_seconds` | `FLOAT` | Float |
| Output 5 | `final_trim_start_seconds` | `FLOAT` | Float |
| Output 6 | `final_duration_seconds` | `FLOAT` | Float |
| Output 7 | `prompt_timing_note` | `STRING` | Text |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-20"></a>

### MiniMax H3 Output Trim (T8)

Workflow ID `MiniMaxH3OutputTrimT8` · Menu `T8/MiniMax H3/Audio`

![MiniMax H3 Output Trim (T8) · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `duration_seconds` | `FLOAT` | Float |
| Required | `fps` | `FLOAT` | 1.0 to 240.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `start_seconds` | `FLOAT` | 0.0 to 900.0 |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
