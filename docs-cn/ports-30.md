# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-29.md)　·　[下一页](ports-31.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Speech Assemble / 语音时间线 (EXP/T8)](#node-291) | `MiniMaxH3SpeechAssembleT8` | 5 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8)](#node-292) | `MiniMaxH3SpeechConditioningT8` | 8 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8)](#node-293) | `MiniMaxH3SpeechDecodeT8` | 5 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Finalize &amp; Release / 完成并释放 (EXP/T8)](#node-294) | `MiniMaxH3SpeechFinalizeT8` | 2 / 2 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8)](#node-295) | `MiniMaxH3SpeechLongFormAcceptT8` | 9 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8)](#node-296) | `MiniMaxH3SpeechLongFormComposeT8` | 4 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8)](#node-297) | `MiniMaxH3SpeechLongFormControlT8` | 3 / 0 | `STRING` |
| [MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8)](#node-298) | `MiniMaxH3SpeechLongFormStartT8` | 2 / 0 | `H3_T8_SPEECH_LONGFORM_SESSION` · `H3_T8_VOICE_PROFILE` · `INT` … |
| [MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8)](#node-299) | `MiniMaxH3SpeechPerformanceT8` | 8 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Speech Plan / 语音规划 (EXP/T8)](#node-300) | `MiniMaxH3SpeechPlanT8` | 10 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |

<a name="node-291"></a>

### MiniMax H3 Speech Assemble / 语音时间线 (EXP/T8)

工作流标识 `MiniMaxH3SpeechAssembleT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Assemble / 语音时间线 (EXP/T8)"]
    A["audio_segments · COMFY_AUTOGROW_V3<br/>crossfade_seconds · FLOAT<br/>output_sample_rate · COMBO<br/>peak_limit_dbfs · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["audio · AUDIO<br/>timeline_json · STRING<br/>srt · STRING<br/>vtt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_segments` | `COMFY_AUTOGROW_V3` | — |
| 必填 | `crossfade_seconds` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `output_sample_rate` | `COMBO` | 下拉选项 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -12.0 ～ 0.0 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `timeline_json` | `STRING` | 文本 |
| 输出 3 | `srt` | `STRING` | 文本 |
| 输出 4 | `vtt` | `STRING` | 文本 |

<a name="node-292"></a>

### MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8)

工作流标识 `MiniMaxH3SpeechConditioningT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8)"]
    A["audio_vae · VAE<br/>clip · CLIP<br/>render_seconds · FLOAT<br/>resolution · COMBO<br/>另有 4 项"] -->|必填| N
    B["speech_guard · H3_T8_SPEECH_GUARD"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>av_latent · LATENT<br/>conditioned_prompt · STRING<br/>spoken_text · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `render_seconds` | `FLOAT` | 浮点数 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `segment_index` | `INT` | 0 ～ 9999 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 可选 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `spoken_text` | `STRING` | 文本 |
| 输出 5 | `plan_json` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-293"></a>

### MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8)

工作流标识 `MiniMaxH3SpeechDecodeT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8)"]
    A["audio_vae · VAE<br/>av_latent · LATENT<br/>energy_threshold_dbfs · FLOAT<br/>trim_mode · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `energy_threshold_dbfs` | `FLOAT` | -80.0 ～ -20.0 |
| 必填 | `trim_mode` | `COMBO` | 下拉选项 |
| 必填 | `trim_padding_seconds` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-294"></a>

### MiniMax H3 Speech Finalize &amp; Release / 完成并释放 (EXP/T8)

工作流标识 `MiniMaxH3SpeechFinalizeT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Finalize   Release / 完成并释放 (EXP/T8)"]
    A["audio · AUDIO<br/>release_policy · COMBO"] -->|必填| N
    B["speech_guard · H3_T8_SPEECH_GUARD<br/>upstream_report · STRING"] -->|可选| N
    N -->|输出| Z["audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 可选 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| 可选 | `upstream_report` | `STRING` | 接线输入 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-295"></a>

### MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8)

工作流标识 `MiniMaxH3SpeechLongFormAcceptT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8)"]
    A["accepted · BOOLEAN<br/>audio · AUDIO<br/>replace_existing · BOOLEAN<br/>segment_index · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["chunk_ready_audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accepted` | `BOOLEAN` | 接线输入 |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `replace_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `segment_index` | `INT` | 0 ～ 99999 |
| 必填 | `session` | `H3_T8_SPEECH_LONGFORM_SESSION` | — |
| 必填 | `speaker_similarity` | `FLOAT` | 接线输入 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `text_similarity` | `FLOAT` | 接线输入 |
| 必填 | `transcript` | `STRING` | 接线输入 |
| 输出 1 | `chunk_ready_audio` | `AUDIO` | 音频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-296"></a>

### MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8)

工作流标识 `MiniMaxH3SpeechLongFormComposeT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8)"]
    A["crossfade_seconds · FLOAT<br/>job_id · STRING<br/>peak_limit_dbfs · FLOAT<br/>speech_plan · H3_T8_SPEECH_PLAN"] -->|必填| N
    N -->|输出| Z["audio · AUDIO<br/>timeline_json · STRING<br/>srt · STRING<br/>vtt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crossfade_seconds` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -12.0 ～ 0.0 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `timeline_json` | `STRING` | 文本 |
| 输出 3 | `srt` | `STRING` | 文本 |
| 输出 4 | `vtt` | `STRING` | 文本 |

<a name="node-297"></a>

### MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8)

工作流标识 `MiniMaxH3SpeechLongFormControlT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8)"]
    A["action · COMBO<br/>confirm_reset · BOOLEAN<br/>job_id · STRING"] -->|必填| N
    N -->|输出| Z["report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `confirm_reset` | `BOOLEAN` | 布尔值 |
| 必填 | `job_id` | `STRING` | 文本 |
| 输出 1 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-298"></a>

### MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8)

工作流标识 `MiniMaxH3SpeechLongFormStartT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8)"]
    A["job_id · STRING<br/>speech_plan · H3_T8_SPEECH_PLAN"] -->|必填| N
    N -->|输出| Z["session · H3_T8_SPEECH_LONGFORM_SESSION<br/>next_voice_profile · H3_T8_VOICE_PROFILE<br/>next_index · INT<br/>next_text · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 1 | `session` | `H3_T8_SPEECH_LONGFORM_SESSION` | — |
| 输出 2 | `next_voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 3 | `next_index` | `INT` | 整数 |
| 输出 4 | `next_text` | `STRING` | 文本 |
| 输出 5 | `complete` | `BOOLEAN` | 布尔值 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-299"></a>

### MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8)

工作流标识 `MiniMaxH3SpeechPerformanceT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8)"]
    A["emotion · STRING<br/>energy · COMBO<br/>nonverbal_direction · STRING<br/>pace · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["speech_plan · H3_T8_SPEECH_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `emotion` | `STRING` | 文本 |
| 必填 | `energy` | `COMBO` | 下拉选项 |
| 必填 | `nonverbal_direction` | `STRING` | 文本 |
| 必填 | `pace` | `COMBO` | 下拉选项 |
| 必填 | `pitch` | `COMBO` | 下拉选项 |
| 必填 | `prompt_intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `segment_index` | `INT` | -1 ～ 9999 |
| 必填 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 1 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-300"></a>

### MiniMax H3 Speech Plan / 语音规划 (EXP/T8)

工作流标识 `MiniMaxH3SpeechPlanT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Plan / 语音规划 (EXP/T8)"]
    A["acting_direction · STRING<br/>chunking · COMBO<br/>emotion · STRING<br/>emotion_intensity · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["speech_plan · H3_T8_SPEECH_PLAN<br/>plan_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `acting_direction` | `STRING` | 文本 |
| 必填 | `chunking` | `COMBO` | 下拉选项 |
| 必填 | `emotion` | `STRING` | 文本 |
| 必填 | `emotion_intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `max_units` | `INT` | 1 ～ 300 |
| 必填 | `space` | `COMBO` | 下拉选项 |
| 必填 | `target_units` | `INT` | 1 ～ 200 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 1 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 2 | `plan_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-29.md)　·　[下一页](ports-31.md)
