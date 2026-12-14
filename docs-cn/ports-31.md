# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-30.md)　·　[下一页](ports-32.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Speech Studio / 一站式语音 (EXP/T8)](#node-301) | `MiniMaxH3SpeechStudioT8` | 27 / 1 | `AUDIO` · `STRING` · `LATENT` … |
| [MiniMax H3 Speech Verify &amp; Align / ASR校验裁切 (EXP/T8)](#node-302) | `MiniMaxH3SpeechVerifyT8` | 17 / 1 | `AUDIO` · `STRING` · `FLOAT` … |
| [MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8)](#node-303) | `MiniMaxH3SpeechVRAMPreflightT8` | 3 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8)](#node-304) | `MiniMaxH3TimedAudioBedLockT8` | 8 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8)](#node-305) | `MiniMaxH3VoiceLibraryDeleteT8` | 2 / 0 | `STRING` |
| [MiniMax H3 Voice Library Load / 加载音色 (EXP/T8)](#node-306) | `MiniMaxH3VoiceLibraryLoadT8` | 1 / 0 | `H3_T8_VOICE_PROFILE` · `STRING` |
| [MiniMax H3 Voice Library Save / 保存音色 (EXP/T8)](#node-307) | `MiniMaxH3VoiceLibrarySaveT8` | 3 / 0 | `H3_T8_VOICE_PROFILE` · `STRING` |
| [MiniMax H3 Voice Profile / 音色资料 (EXP/T8)](#node-308) | `MiniMaxH3VoiceProfileT8` | 9 / 1 | `H3_T8_VOICE_PROFILE` · `AUDIO` · `STRING` |
| [MiniMax H3 Five-View Character Sheet (EXP/T8)](#node-309) | `MiniMaxH3FiveViewConditioningEXPT8` | 5 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Five-View Decode (EXP/T8)](#node-310) | `MiniMaxH3FiveViewDecodeEXPT8` | 2 / 0 | `IMAGE` · `STRING` |

<a name="node-301"></a>

### MiniMax H3 Speech Studio / 一站式语音 (EXP/T8)

工作流标识 `MiniMaxH3SpeechStudioT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Studio / 一站式语音 (EXP/T8)"]
    A["asr_language · COMBO<br/>asr_model_directory · STRING<br/>audio_vae · VAE<br/>clip · CLIP<br/>另有 23 项"] -->|必填| N
    B["speech_guard · H3_T8_SPEECH_GUARD"] -->|可选| N
    N -->|输出| Z["audio · AUDIO<br/>conditioned_prompt · STRING<br/>report_json · STRING<br/>generated_av_latent · LATENT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `asr_language` | `COMBO` | 下拉选项 |
| 必填 | `asr_model_directory` | `STRING` | 文本 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `min_similarity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_speaker_similarity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -24.0 ～ 0.0 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `render_seconds` | `FLOAT` | 浮点数 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `segment_index` | `INT` | 0 ～ 9999 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `speaker_check_mode` | `COMBO` | 下拉选项 |
| 必填 | `speaker_model_directory` | `STRING` | 文本 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `trim_mode` | `COMBO` | 下拉选项 |
| 必填 | `unload_asr_after_verify` | `BOOLEAN` | 布尔值 |
| 必填 | `unload_speaker_after_verify` | `BOOLEAN` | 布尔值 |
| 必填 | `verify_mode` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 可选 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `generated_av_latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `transcript` | `STRING` | 文本 |
| 输出 6 | `text_similarity` | `FLOAT` | 浮点数 |
| 输出 7 | `speaker_similarity` | `FLOAT` | 浮点数 |
| 输出 8 | `accepted` | `BOOLEAN` | 布尔值 |

<a name="node-302"></a>

### MiniMax H3 Speech Verify &amp; Align / ASR校验裁切 (EXP/T8)

工作流标识 `MiniMaxH3SpeechVerifyT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Verify   Align / ASR校验裁切 (EXP/T8)"]
    A["asr_model_directory · STRING<br/>audio · AUDIO<br/>beam_size · INT<br/>cpu_threads · INT<br/>另有 13 项"] -->|必填| N
    B["voice_profile · H3_T8_VOICE_PROFILE"] -->|可选| N
    N -->|输出| Z["audio · AUDIO<br/>transcript · STRING<br/>text_similarity · FLOAT<br/>speaker_similarity · FLOAT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `asr_model_directory` | `STRING` | 文本 |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `beam_size` | `INT` | 1 ～ 20 |
| 必填 | `cpu_threads` | `INT` | 1 ～ 64 |
| 必填 | `expected_text` | `STRING` | 接线输入 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `min_similarity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_speaker_similarity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -24.0 ～ 0.0 |
| 必填 | `post_padding_seconds` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `pre_padding_seconds` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `speaker_check_mode` | `COMBO` | 下拉选项 |
| 必填 | `speaker_model_directory` | `STRING` | 文本 |
| 必填 | `strict` | `BOOLEAN` | 布尔值 |
| 必填 | `unload_after_verify` | `BOOLEAN` | 布尔值 |
| 必填 | `unload_speaker_after_verify` | `BOOLEAN` | 布尔值 |
| 必填 | `verify_mode` | `COMBO` | 下拉选项 |
| 可选 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `transcript` | `STRING` | 文本 |
| 输出 3 | `text_similarity` | `FLOAT` | 浮点数 |
| 输出 4 | `speaker_similarity` | `FLOAT` | 浮点数 |
| 输出 5 | `accepted` | `BOOLEAN` | 布尔值 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-303"></a>

### MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8)

工作流标识 `MiniMaxH3SpeechVRAMPreflightT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8)"]
    A["block_when_currently_below_gate · BOOLEAN<br/>minimum_headroom_mib · FLOAT<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>current_gate_pass · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `block_when_currently_below_gate` | `BOOLEAN` | 布尔值 |
| 必填 | `minimum_headroom_mib` | `FLOAT` | 0.0 ～ 16384.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `current_gate_pass` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-304"></a>

### MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8)

工作流标识 `MiniMaxH3TimedAudioBedLockT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8)"]
    A["audio_latent_fit_policy · COMBO<br/>audio_vae · VAE<br/>av_latent · LATENT<br/>background_audio · AUDIO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>audio_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_latent_fit_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `background_audio` | `AUDIO` | 音频 |
| 必填 | `head_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tail_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tail_lock_start_seconds` | `FLOAT` | 接线输入 |
| 必填 | `transition_seconds` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `audio_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-305"></a>

### MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8)

工作流标识 `MiniMaxH3VoiceLibraryDeleteT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8)"]
    A["confirm_delete · BOOLEAN<br/>library_name · STRING"] -->|必填| N
    N -->|输出| Z["report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `confirm_delete` | `BOOLEAN` | 布尔值 |
| 必填 | `library_name` | `STRING` | 文本 |
| 输出 1 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-306"></a>

### MiniMax H3 Voice Library Load / 加载音色 (EXP/T8)

工作流标识 `MiniMaxH3VoiceLibraryLoadT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Voice Library Load / 加载音色 (EXP/T8)"]
    A["library_name · STRING"] -->|必填| N
    N -->|输出| Z["voice_profile · H3_T8_VOICE_PROFILE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `library_name` | `STRING` | 文本 |
| 输出 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-307"></a>

### MiniMax H3 Voice Library Save / 保存音色 (EXP/T8)

工作流标识 `MiniMaxH3VoiceLibrarySaveT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Voice Library Save / 保存音色 (EXP/T8)"]
    A["library_name · STRING<br/>replace_existing · BOOLEAN<br/>voice_profile · H3_T8_VOICE_PROFILE"] -->|必填| N
    N -->|输出| Z["voice_profile · H3_T8_VOICE_PROFILE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `library_name` | `STRING` | 文本 |
| 必填 | `replace_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-308"></a>

### MiniMax H3 Voice Profile / 音色资料 (EXP/T8)

工作流标识 `MiniMaxH3VoiceProfileT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Voice Profile / 音色资料 (EXP/T8)"]
    A["highpass_60hz · BOOLEAN<br/>language · COMBO<br/>peak_limit_minus_3_dbfs · BOOLEAN<br/>reference_duration_seconds · FLOAT<br/>另有 5 项"] -->|必填| N
    B["reference_audio · AUDIO"] -->|可选| N
    N -->|输出| Z["voice_profile · H3_T8_VOICE_PROFILE<br/>prepared_reference_audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `highpass_60hz` | `BOOLEAN` | 布尔值 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `peak_limit_minus_3_dbfs` | `BOOLEAN` | 布尔值 |
| 必填 | `reference_duration_seconds` | `FLOAT` | 0.0 ～ 15.0 |
| 必填 | `reference_start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 必填 | `rights_confirmed` | `BOOLEAN` | 布尔值 |
| 必填 | `speaker_id` | `STRING` | 文本 |
| 必填 | `voice_description` | `STRING` | 文本 |
| 必填 | `voice_mode` | `COMBO` | 下拉选项 |
| 可选 | `reference_audio` | `AUDIO` | 音频 |
| 输出 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 2 | `prepared_reference_audio` | `AUDIO` | 音频 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-309"></a>

### MiniMax H3 Five-View Character Sheet (EXP/T8)

工作流标识 `MiniMaxH3FiveViewConditioningEXPT8`　·　菜单 `T8/MiniMax H3/Still/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Five-View Character Sheet (EXP/T8)"]
    A["clip · CLIP<br/>prompt · STRING<br/>ref_image · IMAGE<br/>size · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>five_view_latent · LATENT<br/>conditioned_prompt · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `ref_image` | `IMAGE` | 图像批次 |
| 必填 | `size` | `INT` | 512 ～ 2048 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `five_view_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-310"></a>

### MiniMax H3 Five-View Decode (EXP/T8)

工作流标识 `MiniMaxH3FiveViewDecodeEXPT8`　·　菜单 `T8/MiniMax H3/Still/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Five-View Decode (EXP/T8)"]
    A["five_view_latent · LATENT<br/>video_vae · VAE"] -->|必填| N
    N -->|输出| Z["views_batch · IMAGE<br/>horizontal_sheet · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `five_view_latent` | `LATENT` | 潜空间样本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `views_batch` | `IMAGE` | 图像批次 |
| 输出 2 | `horizontal_sheet` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-30.md)　·　[下一页](ports-32.md)
