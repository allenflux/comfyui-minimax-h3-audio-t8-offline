# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3AVDecodeSafetyT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)"]
    A["audio_vae · VAE<br/>av_latent · LATENT<br/>enforcement · COMBO<br/>maximum_estimated_output_mib · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>generated_audio · AUDIO<br/>video_latent · LATENT<br/>audio_latent · LATENT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `maximum_estimated_output_mib` | `FLOAT` | 1.0 ～ 131072.0 |
| 必填 | `minimum_current_headroom_mib` | `FLOAT` | 0.0 ～ 65536.0 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `video_tile_overlap` | `INT` | 0 ～ 128 |
| 必填 | `video_tile_size` | `INT` | 2 ～ 256 |
| 必填 | `video_tile_temporal` | `INT` | 2 ～ 4096 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `generated_audio` | `AUDIO` | 音频 |
| 输出 3 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `audio_latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-42"></a>

### MiniMax H3 Multi-Rate Sampler (EXP/T8)

工作流标识 `MiniMaxH3MultiRateSamplerEXPT8`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Multi-Rate Sampler (EXP/T8)"]
    A["audio_steps · INT<br/>av_latent · LATENT<br/>model · MODEL<br/>shift_audio · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_steps` | `INT` | 1 ～ 1000 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `video_steps` | `INT` | 1 ～ 1000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-43"></a>

### MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced)

工作流标识 `MiniMaxH3ScheduledDriveAudioInjectionT8Advanced`　·　菜单 `T8/MiniMax H3/Audio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced)"]
    A["allow_unverified_patch_stack · BOOLEAN<br/>audio_vae · VAE<br/>av_latent · LATENT<br/>drive_audio · AUDIO<br/>另有 11 项"] -->|必填| N
    B["final_audio · AUDIO<br/>scheduler · COMBO"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>av_latent · LATENT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_unverified_patch_stack` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `drive_audio` | `AUDIO` | 音频 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `envelope` | `COMBO` | 下拉选项 |
| 必填 | `injection_seed` | `INT` | 整数 |
| 必填 | `lock_final_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `mux_audio` | `AUDIO` | 音频 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-44"></a>

### MiniMax H3 Attention Hooks (T8 Advanced)

工作流标识 `MiniMaxH3AttentionHooksT8Advanced`　·　菜单 `T8/MiniMax H3/Compatibility/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Attention Hooks (T8 Advanced)"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-45"></a>

### MiniMax H3 Timed Image Reference (Advanced/T8)

工作流标识 `MiniMaxH3TimedImageReferenceT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Timed Image Reference (Advanced/T8)"]
    A["clip · CLIP<br/>image · IMAGE<br/>image_size · COMBO<br/>prompt_tag · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["clip · CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `prompt_tag` | `STRING` | 文本 |
| 必填 | `time_seconds` | `FLOAT` | 0.0 ～ 9999.0 |
| 输出 1 | `clip` | `CLIP` | 文本编码器 |

<a name="node-46"></a>

### MiniMax H3 Timed Video Reference (Advanced EXP/T8)

工作流标识 `MiniMaxH3TimedVideoReferenceT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Timed Video Reference (Advanced EXP/T8)"]
    A["analysis_fps · FLOAT<br/>clip · CLIP<br/>prompt_tag · STRING<br/>source_fps · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["clip · CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_fps` | `FLOAT` | 0.5 ～ 240.0 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `prompt_tag` | `STRING` | 文本 |
| 必填 | `source_fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `target_start_seconds` | `FLOAT` | 0.0 ～ 9999.0 |
| 必填 | `video_frames` | `IMAGE` | 图像批次 |
| 必填 | `video_size` | `COMBO` | 下拉选项 |
| 输出 1 | `clip` | `CLIP` | 文本编码器 |

<a name="node-47"></a>

### MiniMax H3 CADS Visual Reference Annealing (Advanced EXP)

工作流标识 `MiniMaxH3CADSVisualReferenceT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 CADS Visual Reference Annealing (Advanced EXP)"]
    A["model · MODEL<br/>noise_mode · COMBO<br/>noise_scale · FLOAT<br/>rescale_mix · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise_mode` | `COMBO` | 下拉选项 |
| 必填 | `noise_scale` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `rescale_mix` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `tau1` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tau2` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-48"></a>

### MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced)

工作流标识 `MiniMaxH3KeyframePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced)"]
    A["enabled · BOOLEAN<br/>image · IMAGE<br/>position · FLOAT<br/>position_mode · COMBO<br/>另有 2 项"] -->|必填| N
    B["previous_plan · H3_T8_KEYFRAME_PLAN"] -->|可选| N
    N -->|输出| Z["keyframe_plan · H3_T8_KEYFRAME_PLAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `position` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `position_mode` | `COMBO` | 下拉选项 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 必填 | `visual_noise_aug` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `previous_plan` | `H3_T8_KEYFRAME_PLAN` | — |
| 输出 1 | `keyframe_plan` | `H3_T8_KEYFRAME_PLAN` | — |

<a name="node-49"></a>

### MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP)

工作流标识 `MiniMaxH3PromptRelayWindowTextEXPT8`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP)"]
    A["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>text_policy · COMBO"] -->|必填| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `text_policy` | `COMBO` | 下拉选项 |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-50"></a>

### MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced)

工作流标识 `MiniMaxH3MultiKeyframeConditioningT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_vae · VAE<br/>另有 15 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>keyframe_plan · H3_T8_KEYFRAME_PLAN<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>av_latent · LATENT<br/>mux_audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `first_frame_noise_aug` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `last_frame_noise_aug` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `reference_visual_noise_aug` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `keyframe_plan` | `H3_T8_KEYFRAME_PLAN` | — |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `mux_audio` | `AUDIO` | 音频 |
| 输出 5 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 6 | `media_map_json` | `STRING` | 文本 |
| 输出 7 | `keyframe_map_json` | `STRING` | 文本 |
| 输出 8 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
