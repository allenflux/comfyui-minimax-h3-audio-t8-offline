# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-28.md)　·　[下一页](ports-30.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 AV Latent Separate / 联合潜空间拆分 (EXP/T8)](#node-281) | `MiniMaxH3AVLatentSeparateT8` | 1 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8)](#node-282) | `MiniMaxH3SourceAVPrepareT8` | 8 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8)](#node-283) | `MiniMaxH3SourceMediaWindowT8` | 8 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8)](#node-284) | `MiniMaxH3DialogueBoundaryAnalyzerT8` | 8 / 0 | `STRING` · `BOOLEAN` · `FLOAT` … |
| [MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8)](#node-285) | `MiniMaxH3DialogueSafeMasterT8` | 15 / 3 | `AUDIO` · `STRING` |
| [MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8)](#node-286) | `MiniMaxH3DialogueScriptT8` | 5 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8)](#node-287) | `MiniMaxH3DialogueTurnSelectT8` | 2 / 0 | `H3_T8_VOICE_PROFILE` · `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8)](#node-288) | `MiniMaxH3JointDialogueConditioningT8` | 8 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8)](#node-289) | `MiniMaxH3SpeechGuardT8` | 1 / 0 | `H3_T8_SPEECH_GUARD` · `STRING` |
| [MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8)](#node-290) | `MiniMaxH3SpeechADRFitT8` | 6 / 0 | `AUDIO` · `STRING` |

<a name="node-281"></a>

### MiniMax H3 AV Latent Separate / 联合潜空间拆分 (EXP/T8)

工作流标识 `MiniMaxH3AVLatentSeparateT8`　·　菜单 `T8/MiniMax H3/Source AV/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 AV Latent Separate / 联合潜空间拆分 (EXP/T8)"]
    A["av_latent · LATENT"] -->|必填| N
    N -->|输出| Z["video_latent · LATENT<br/>audio_latent · LATENT<br/>report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `audio_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report` | `STRING` | 文本 |

<a name="node-282"></a>

### MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8)

工作流标识 `MiniMaxH3SourceAVPrepareT8`　·　菜单 `T8/MiniMax H3/Source AV/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8)"]
    A["audio_denoise_strength · FLOAT<br/>audio_fit_policy · COMBO<br/>audio_latent · LATENT<br/>audio_mode · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>video_latent · LATENT<br/>audio_latent · LATENT<br/>report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_fit_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_latent` | `LATENT` | 潜空间样本 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `dtype_device_policy` | `COMBO` | 下拉选项 |
| 必填 | `video_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `video_latent` | `LATENT` | 潜空间样本 |
| 必填 | `video_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `audio_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `report` | `STRING` | 文本 |

<a name="node-283"></a>

### MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8)

工作流标识 `MiniMaxH3SourceMediaWindowT8`　·　菜单 `T8/MiniMax H3/Source AV/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8)"]
    A["frames · IMAGE<br/>height · INT<br/>length · INT<br/>short_audio_policy · COMBO<br/>另有 4 项"] -->|必填| N
    B["source_audio · AUDIO"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>frame_count · INT<br/>duration_seconds · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `height` | `INT` | 32 ～ 1088 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `short_audio_policy` | `COMBO` | 下拉选项 |
| 必填 | `short_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `source_fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 必填 | `width` | `INT` | 32 ～ 1920 |
| 可选 | `source_audio` | `AUDIO` | 音频 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `frame_count` | `INT` | 整数 |
| 输出 4 | `duration_seconds` | `FLOAT` | 浮点数 |
| 输出 5 | `report` | `STRING` | 文本 |

<a name="node-284"></a>

### MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8)

工作流标识 `MiniMaxH3DialogueBoundaryAnalyzerT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8)"]
    A["asr_model_directory · STRING<br/>audio · AUDIO<br/>beam_size · INT<br/>cpu_threads · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["transcript · STRING<br/>unique_target_found · BOOLEAN<br/>clean_exact · BOOLEAN<br/>speech_start_seconds · FLOAT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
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
| 必填 | `tail_activity_threshold_dbfs` | `FLOAT` | -120.0 ～ 0.0 |
| 必填 | `unload_after_analyze` | `BOOLEAN` | 布尔值 |
| 输出 1 | `transcript` | `STRING` | 文本 |
| 输出 2 | `unique_target_found` | `BOOLEAN` | 布尔值 |
| 输出 3 | `clean_exact` | `BOOLEAN` | 布尔值 |
| 输出 4 | `speech_start_seconds` | `FLOAT` | 浮点数 |
| 输出 5 | `speech_end_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `extra_before_units` | `INT` | 整数 |
| 输出 7 | `extra_after_units` | `INT` | 整数 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-285"></a>

### MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8)

工作流标识 `MiniMaxH3DialogueSafeMasterT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8)"]
    A["ambience_fit_policy · COMBO<br/>ambience_gain_db · FLOAT<br/>duck_background · FLOAT<br/>loop_crossfade_seconds · FLOAT<br/>另有 11 项"] -->|必填| N
    B["ambience_audio · AUDIO<br/>music_audio · AUDIO<br/>sfx_audio · AUDIO"] -->|可选| N
    N -->|输出| Z["master_audio · AUDIO<br/>speech_stem · AUDIO<br/>background_stem · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ambience_fit_policy` | `COMBO` | 下拉选项 |
| 必填 | `ambience_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 必填 | `duck_background` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `loop_crossfade_seconds` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `music_fit_policy` | `COMBO` | 下拉选项 |
| 必填 | `music_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 必填 | `output_sample_rate` | `COMBO` | 下拉选项 |
| 必填 | `peak_limit_dbfs` | `FLOAT` | -24.0 ～ 0.0 |
| 必填 | `sfx_fit_policy` | `COMBO` | 下拉选项 |
| 必填 | `sfx_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 必填 | `speech_accepted` | `BOOLEAN` | 接线输入 |
| 必填 | `speech_audio` | `AUDIO` | 音频 |
| 必填 | `speech_gain_db` | `FLOAT` | -60.0 ～ 24.0 |
| 必填 | `speech_start_seconds` | `FLOAT` | 0.0 ～ 36000.0 |
| 必填 | `target_duration_seconds` | `FLOAT` | 浮点数 |
| 可选 | `ambience_audio` | `AUDIO` | 音频 |
| 可选 | `music_audio` | `AUDIO` | 音频 |
| 可选 | `sfx_audio` | `AUDIO` | 音频 |
| 输出 1 | `master_audio` | `AUDIO` | 音频 |
| 输出 2 | `speech_stem` | `AUDIO` | 音频 |
| 输出 3 | `background_stem` | `AUDIO` | 音频 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-286"></a>

### MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8)

工作流标识 `MiniMaxH3DialogueScriptT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8)"]
    A["default_language · COMBO<br/>default_space · COMBO<br/>script · STRING<br/>script_format · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["dialogue_plan · H3_T8_SPEECH_PLAN<br/>plan_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `default_language` | `COMBO` | 下拉选项 |
| 必填 | `default_space` | `COMBO` | 下拉选项 |
| 必填 | `script` | `STRING` | 文本 |
| 必填 | `script_format` | `COMBO` | 下拉选项 |
| 必填 | `voice_profiles` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 2 | `plan_json` | `STRING` | 文本 |

<a name="node-287"></a>

### MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8)

工作流标识 `MiniMaxH3DialogueTurnSelectT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8)"]
    A["dialogue_plan · H3_T8_SPEECH_PLAN<br/>turn_index · INT"] -->|必填| N
    N -->|输出| Z["voice_profile · H3_T8_VOICE_PROFILE<br/>speech_plan · H3_T8_SPEECH_PLAN<br/>spoken_text · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `turn_index` | `INT` | 0 ～ 9999 |
| 输出 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| 输出 2 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| 输出 3 | `spoken_text` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-288"></a>

### MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8)

工作流标识 `MiniMaxH3JointDialogueConditioningT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8)"]
    A["audio_vae · VAE<br/>clip · CLIP<br/>dialogue_plan · H3_T8_SPEECH_PLAN<br/>render_seconds · FLOAT<br/>另有 4 项"] -->|必填| N
    B["speech_guard · H3_T8_SPEECH_GUARD"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>av_latent · LATENT<br/>conditioned_prompt · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| 必填 | `render_seconds` | `FLOAT` | 浮点数 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `start_turn` | `INT` | 0 ～ 9999 |
| 必填 | `turn_count` | `INT` | 2 ～ 3 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-289"></a>

### MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8)

工作流标识 `MiniMaxH3SpeechGuardT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8)"]
    A["error_release_policy · COMBO"] -->|必填| N
    N -->|输出| Z["speech_guard · H3_T8_SPEECH_GUARD<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `error_release_policy` | `COMBO` | 下拉选项 |
| 输出 1 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-290"></a>

### MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8)

工作流标识 `MiniMaxH3SpeechADRFitT8`　·　菜单 `T8/MiniMax H3/Speech/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8)"]
    A["audio · AUDIO<br/>fit_mode · COMBO<br/>maximum_rate · FLOAT<br/>minimum_rate · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `fit_mode` | `COMBO` | 下拉选项 |
| 必填 | `maximum_rate` | `FLOAT` | 0.1 ～ 4.0 |
| 必填 | `minimum_rate` | `FLOAT` | 0.1 ～ 4.0 |
| 必填 | `pitch_semitones` | `FLOAT` | -12.0 ～ 12.0 |
| 必填 | `target_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-28.md)　·　[下一页](ports-30.md)
