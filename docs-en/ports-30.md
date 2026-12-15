# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-29.md) · [Next](ports-31.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3SpeechAssembleT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Assemble / 语音时间线 (EXP/T8) · wiring diagram](../docs-cn/art/node-291.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_segments` | `COMFY_AUTOGROW_V3` | — |
| Required | `crossfade_seconds` | `FLOAT` | 0.0 to 0.5 |
| Required | `output_sample_rate` | `COMBO` | Dropdown |
| Required | `peak_limit_dbfs` | `FLOAT` | -12.0 to 0.0 |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `timeline_json` | `STRING` | Text |
| Output 3 | `srt` | `STRING` | Text |
| Output 4 | `vtt` | `STRING` | Text |

<a name="node-292"></a>

### MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8)

Workflow ID `MiniMaxH3SpeechConditioningT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8) · wiring diagram](../docs-cn/art/node-292.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `render_seconds` | `FLOAT` | Float |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `segment_index` | `INT` | 0 to 9999 |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `video_vae` | `VAE` | VAE |
| Required | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Optional | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `spoken_text` | `STRING` | Text |
| Output 5 | `plan_json` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-293"></a>

### MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8)

Workflow ID `MiniMaxH3SpeechDecodeT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8) · wiring diagram](../docs-cn/art/node-293.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `energy_threshold_dbfs` | `FLOAT` | -80.0 to -20.0 |
| Required | `trim_mode` | `COMBO` | Dropdown |
| Required | `trim_padding_seconds` | `FLOAT` | 0.0 to 2.0 |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-294"></a>

### MiniMax H3 Speech Finalize &amp; Release / 完成并释放 (EXP/T8)

Workflow ID `MiniMaxH3SpeechFinalizeT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Finalize & Release / 完成并释放 (EXP/T8) · wiring diagram](../docs-cn/art/node-294.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `release_policy` | `COMBO` | Dropdown |
| Optional | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| Optional | `upstream_report` | `STRING` | Connected input |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-295"></a>

### MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8)

Workflow ID `MiniMaxH3SpeechLongFormAcceptT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8) · wiring diagram](../docs-cn/art/node-295.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accepted` | `BOOLEAN` | Connected input |
| Required | `audio` | `AUDIO` | Audio |
| Required | `replace_existing` | `BOOLEAN` | Boolean |
| Required | `segment_index` | `INT` | 0 to 99999 |
| Required | `session` | `H3_T8_SPEECH_LONGFORM_SESSION` | — |
| Required | `speaker_similarity` | `FLOAT` | Connected input |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `text_similarity` | `FLOAT` | Connected input |
| Required | `transcript` | `STRING` | Connected input |
| Output 1 | `chunk_ready_audio` | `AUDIO` | Audio |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-296"></a>

### MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8)

Workflow ID `MiniMaxH3SpeechLongFormComposeT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8) · wiring diagram](../docs-cn/art/node-296.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `crossfade_seconds` | `FLOAT` | 0.0 to 0.5 |
| Required | `job_id` | `STRING` | Text |
| Required | `peak_limit_dbfs` | `FLOAT` | -12.0 to 0.0 |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `timeline_json` | `STRING` | Text |
| Output 3 | `srt` | `STRING` | Text |
| Output 4 | `vtt` | `STRING` | Text |

<a name="node-297"></a>

### MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8)

Workflow ID `MiniMaxH3SpeechLongFormControlT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8) · wiring diagram](../docs-cn/art/node-297.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action` | `COMBO` | Dropdown |
| Required | `confirm_reset` | `BOOLEAN` | Boolean |
| Required | `job_id` | `STRING` | Text |
| Output 1 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-298"></a>

### MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8)

Workflow ID `MiniMaxH3SpeechLongFormStartT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8) · wiring diagram](../docs-cn/art/node-298.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `job_id` | `STRING` | Text |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 1 | `session` | `H3_T8_SPEECH_LONGFORM_SESSION` | — |
| Output 2 | `next_voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 3 | `next_index` | `INT` | Integer |
| Output 4 | `next_text` | `STRING` | Text |
| Output 5 | `complete` | `BOOLEAN` | Boolean |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-299"></a>

### MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8)

Workflow ID `MiniMaxH3SpeechPerformanceT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8) · wiring diagram](../docs-cn/art/node-299.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `emotion` | `STRING` | Text |
| Required | `energy` | `COMBO` | Dropdown |
| Required | `nonverbal_direction` | `STRING` | Text |
| Required | `pace` | `COMBO` | Dropdown |
| Required | `pitch` | `COMBO` | Dropdown |
| Required | `prompt_intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `segment_index` | `INT` | -1 to 9999 |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 1 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-300"></a>

### MiniMax H3 Speech Plan / 语音规划 (EXP/T8)

Workflow ID `MiniMaxH3SpeechPlanT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Plan / 语音规划 (EXP/T8) · wiring diagram](../docs-cn/art/node-300.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `acting_direction` | `STRING` | Text |
| Required | `chunking` | `COMBO` | Dropdown |
| Required | `emotion` | `STRING` | Text |
| Required | `emotion_intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `language` | `COMBO` | Dropdown |
| Required | `max_units` | `INT` | 1 to 300 |
| Required | `space` | `COMBO` | Dropdown |
| Required | `target_units` | `INT` | 1 to 200 |
| Required | `text` | `STRING` | Text |
| Required | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 1 | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Output 2 | `plan_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-29.md) · [Next](ports-31.md)
