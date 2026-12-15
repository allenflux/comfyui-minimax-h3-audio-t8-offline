# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-28.md) · [Next](ports-30.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3AVLatentSeparateT8` · Menu `T8/MiniMax H3/Source AV/Experimental`

![MiniMax H3 AV Latent Separate / 联合潜空间拆分 (EXP/T8) · wiring diagram](../docs-cn/art/node-281.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Output 1 | `video_latent` | `LATENT` | Latent samples |
| Output 2 | `audio_latent` | `LATENT` | Latent samples |
| Output 3 | `report` | `STRING` | Text |

<a name="node-282"></a>

### MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8)

Workflow ID `MiniMaxH3SourceAVPrepareT8` · Menu `T8/MiniMax H3/Source AV/Experimental`

![MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8) · wiring diagram](../docs-cn/art/node-282.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_fit_policy` | `COMBO` | Dropdown |
| Required | `audio_latent` | `LATENT` | Latent samples |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `dtype_device_policy` | `COMBO` | Dropdown |
| Required | `video_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `video_latent` | `LATENT` | Latent samples |
| Required | `video_mode` | `COMBO` | Dropdown |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `video_latent` | `LATENT` | Latent samples |
| Output 3 | `audio_latent` | `LATENT` | Latent samples |
| Output 4 | `report` | `STRING` | Text |

<a name="node-283"></a>

### MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8)

Workflow ID `MiniMaxH3SourceMediaWindowT8` · Menu `T8/MiniMax H3/Source AV/Experimental`

![MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8) · wiring diagram](../docs-cn/art/node-283.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `height` | `INT` | 32 to 1088 |
| Required | `length` | `INT` | Integer |
| Required | `short_audio_policy` | `COMBO` | Dropdown |
| Required | `short_video_policy` | `COMBO` | Dropdown |
| Required | `source_fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Required | `width` | `INT` | 32 to 1920 |
| Optional | `source_audio` | `AUDIO` | Audio |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `frame_count` | `INT` | Integer |
| Output 4 | `duration_seconds` | `FLOAT` | Float |
| Output 5 | `report` | `STRING` | Text |

<a name="node-284"></a>

### MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8)

Workflow ID `MiniMaxH3DialogueBoundaryAnalyzerT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8) · wiring diagram](../docs-cn/art/node-284.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `asr_model_directory` | `STRING` | Text |
| Required | `audio` | `AUDIO` | Audio |
| Required | `beam_size` | `INT` | 1 to 20 |
| Required | `cpu_threads` | `INT` | 1 to 64 |
| Required | `expected_text` | `STRING` | Connected input |
| Required | `language` | `COMBO` | Dropdown |
| Required | `tail_activity_threshold_dbfs` | `FLOAT` | -120.0 to 0.0 |
| Required | `unload_after_analyze` | `BOOLEAN` | Boolean |
| Output 1 | `transcript` | `STRING` | Text |
| Output 2 | `unique_target_found` | `BOOLEAN` | Boolean |
| Output 3 | `clean_exact` | `BOOLEAN` | Boolean |
| Output 4 | `speech_start_seconds` | `FLOAT` | Float |
| Output 5 | `speech_end_seconds` | `FLOAT` | Float |
| Output 6 | `extra_before_units` | `INT` | Integer |
| Output 7 | `extra_after_units` | `INT` | Integer |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-285"></a>

### MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8)

Workflow ID `MiniMaxH3DialogueSafeMasterT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8) · wiring diagram](../docs-cn/art/node-285.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ambience_fit_policy` | `COMBO` | Dropdown |
| Required | `ambience_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Required | `duck_background` | `FLOAT` | 0.0 to 1.0 |
| Required | `loop_crossfade_seconds` | `FLOAT` | 0.0 to 5.0 |
| Required | `music_fit_policy` | `COMBO` | Dropdown |
| Required | `music_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Required | `output_sample_rate` | `COMBO` | Dropdown |
| Required | `peak_limit_dbfs` | `FLOAT` | -24.0 to 0.0 |
| Required | `sfx_fit_policy` | `COMBO` | Dropdown |
| Required | `sfx_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Required | `speech_accepted` | `BOOLEAN` | Connected input |
| Required | `speech_audio` | `AUDIO` | Audio |
| Required | `speech_gain_db` | `FLOAT` | -60.0 to 24.0 |
| Required | `speech_start_seconds` | `FLOAT` | 0.0 to 36000.0 |
| Required | `target_duration_seconds` | `FLOAT` | Float |
| Optional | `ambience_audio` | `AUDIO` | Audio |
| Optional | `music_audio` | `AUDIO` | Audio |
| Optional | `sfx_audio` | `AUDIO` | Audio |
| Output 1 | `master_audio` | `AUDIO` | Audio |
| Output 2 | `speech_stem` | `AUDIO` | Audio |
| Output 3 | `background_stem` | `AUDIO` | Audio |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-286"></a>

### MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8)

Workflow ID `MiniMaxH3DialogueScriptT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8) · wiring diagram](../docs-cn/art/node-286.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `default_language` | `COMBO` | Dropdown |
| Required | `default_space` | `COMBO` | Dropdown |
| Required | `script` | `STRING` | Text |
| Required | `script_format` | `COMBO` | Dropdown |
| Required | `voice_profiles` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 2 | `plan_json` | `STRING` | Text |

<a name="node-287"></a>

### MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8)

Workflow ID `MiniMaxH3DialogueTurnSelectT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8) · wiring diagram](../docs-cn/art/node-287.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `turn_index` | `INT` | 0 to 9999 |
| Output 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 2 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 3 | `spoken_text` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-288"></a>

### MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8)

Workflow ID `MiniMaxH3JointDialogueConditioningT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8) · wiring diagram](../docs-cn/art/node-288.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `dialogue_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `render_seconds` | `FLOAT` | Float |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `start_turn` | `INT` | 0 to 9999 |
| Required | `turn_count` | `INT` | 2 to 3 |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-289"></a>

### MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8)

Workflow ID `MiniMaxH3SpeechGuardT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8) · wiring diagram](../docs-cn/art/node-289.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `error_release_policy` | `COMBO` | Dropdown |
| Output 1 | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-290"></a>

### MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8)

Workflow ID `MiniMaxH3SpeechADRFitT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8) · wiring diagram](../docs-cn/art/node-290.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `fit_mode` | `COMBO` | Dropdown |
| Required | `maximum_rate` | `FLOAT` | 0.1 to 4.0 |
| Required | `minimum_rate` | `FLOAT` | 0.1 to 4.0 |
| Required | `pitch_semitones` | `FLOAT` | -12.0 to 12.0 |
| Required | `target_duration_seconds` | `FLOAT` | Float |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-28.md) · [Next](ports-30.md)
