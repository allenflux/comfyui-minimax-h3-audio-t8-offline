# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3TRTVAEFullEXPT8`　·　菜单 `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 编码＋解码 (T8 EXP) · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cpu_output_budget_mib` | `INT` | 64 ～ 8192 |
| 必填 | `decoder_engine` | `COMBO` | 下拉选项 |
| 必填 | `image_encoder_engine` | `COMBO` | 下拉选项 |
| 必填 | `native_video_vae` | `COMBO` | 下拉选项 |
| 必填 | `runtime_directory` | `STRING` | 文本 |
| 必填 | `video_encoder_engine` | `COMBO` | 下拉选项 |
| 输出 1 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-12"></a>

### MiniMax H3 TRT VAE 解码加速 (T8 EXP)

工作流标识 `MiniMaxH3TRTVAEDecoderEXPT8`　·　菜单 `T8/MiniMax H3/Acceleration/TRT VAE`

![MiniMax H3 TRT VAE 解码加速 (T8 EXP) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cpu_output_budget_mib` | `INT` | 64 ～ 8192 |
| 必填 | `decoder_engine` | `COMBO` | 下拉选项 |
| 必填 | `native_video_vae` | `COMBO` | 下拉选项 |
| 必填 | `runtime_directory` | `STRING` | 文本 |
| 输出 1 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-13"></a>

### MiniMax H3 Audio Conditioning (T8)

工作流标识 `MiniMaxH3AudioConditioningT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Conditioning (T8) · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `allow_above_reference_area` | `BOOLEAN` | 布尔值 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `mux_audio` | `AUDIO` | 音频 |
| 输出 4 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 5 | `media_map_json` | `STRING` | 文本 |
| 输出 6 | `report` | `STRING` | 文本 |

<a name="node-14"></a>

### MiniMax H3 Audio Latent Control (T8)

工作流标识 `MiniMaxH3AudioLatentControlT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Latent Control (T8) · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `source_audio` | `AUDIO` | 音频 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `source_audio` | `AUDIO` | 音频 |

<a name="node-15"></a>

### MiniMax H3 Audio Mix (T8)

工作流标识 `MiniMaxH3AudioMixT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Mix (T8) · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `duck_generated` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `generated_audio` | `AUDIO` | 音频 |
| 必填 | `generated_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 必填 | `output_sample_rate` | `COMBO` | 下拉选项 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -12.0 ～ 0.0 |
| 必填 | `source_audio` | `AUDIO` | 音频 |
| 必填 | `source_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 输出 1 | `mixed_audio` | `AUDIO` | 音频 |

<a name="node-16"></a>

### MiniMax H3 Audio Window (T8)

工作流标识 `MiniMaxH3AudioWindowT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Audio Window (T8) · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `cooldown_seconds` | `FLOAT` | 0.0 ～ 60.0 |
| 必填 | `ensure_minimum_context` | `BOOLEAN` | 布尔值 |
| 必填 | `scene_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `scene_start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 必填 | `warmup_seconds` | `FLOAT` | 0.0 ～ 60.0 |
| 输出 1 | `context_audio` | `AUDIO` | 音频 |
| 输出 2 | `length` | `INT` | 整数 |
| 输出 3 | `final_trim_start_seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `final_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 5 | `prompt_timing_note` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-17"></a>

### MiniMax H3 AV Decode (T8)

工作流标识 `MiniMaxH3AVDecodeT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 AV Decode (T8) · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `generated_audio` | `AUDIO` | 音频 |
| 输出 3 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `audio_latent` | `LATENT` | 潜空间样本 |

<a name="node-18"></a>

### MiniMax H3 Dual-Clock Sampler (T8)

工作流标识 `MiniMaxH3DualClockSamplerT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Dual-Clock Sampler (T8) · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 可选 | `sampler_name` | `COMBO` | 下拉选项 |
| 可选 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-19"></a>

### MiniMax H3 Duration Planner (T8)

工作流标识 `MiniMaxH3DurationPlannerT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Duration Planner (T8) · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cooldown_seconds` | `FLOAT` | 0.0 ～ 60.0 |
| 必填 | `ensure_minimum_context` | `BOOLEAN` | 布尔值 |
| 必填 | `scene_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `scene_start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 必填 | `source_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `warmup_seconds` | `FLOAT` | 0.0 ～ 60.0 |
| 输出 1 | `length` | `INT` | 整数 |
| 输出 2 | `render_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 3 | `source_slice_start_seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `source_slice_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 5 | `final_trim_start_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `final_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 7 | `prompt_timing_note` | `STRING` | 文本 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-20"></a>

### MiniMax H3 Output Trim (T8)

工作流标识 `MiniMaxH3OutputTrimT8`　·　菜单 `T8/MiniMax H3/Audio`

![MiniMax H3 Output Trim (T8) · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 240.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `start_seconds` | `FLOAT` | 0.0 ～ 900.0 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
