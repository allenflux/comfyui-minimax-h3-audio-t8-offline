# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-30.md) · [Next](ports-32.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3SpeechStudioT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Studio / 一站式语音 (EXP/T8) · wiring diagram](../docs-cn/art/node-301.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `asr_language` | `COMBO` | Dropdown |
| Required | `asr_model_directory` | `STRING` | Text |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `min_similarity` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_speaker_similarity` | `FLOAT` | 0.0 to 1.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `peak_limit_dbfs` | `FLOAT` | -24.0 to 0.0 |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `render_seconds` | `FLOAT` | Float |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `segment_index` | `INT` | 0 to 9999 |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `speaker_check_mode` | `COMBO` | Dropdown |
| Required | `speaker_model_directory` | `STRING` | Text |
| Required | `speech_plan` | `H3_T8_SPEECH_PLAN` | — |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `trim_mode` | `COMBO` | Dropdown |
| Required | `unload_asr_after_verify` | `BOOLEAN` | Boolean |
| Required | `unload_speaker_after_verify` | `BOOLEAN` | Boolean |
| Required | `verify_mode` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Optional | `speech_guard` | `H3_T8_SPEECH_GUARD` | — |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `conditioned_prompt` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `generated_av_latent` | `LATENT` | Latent samples |
| Output 5 | `transcript` | `STRING` | Text |
| Output 6 | `text_similarity` | `FLOAT` | Float |
| Output 7 | `speaker_similarity` | `FLOAT` | Float |
| Output 8 | `accepted` | `BOOLEAN` | Boolean |

<a name="node-302"></a>

### MiniMax H3 Speech Verify &amp; Align / ASR校验裁切 (EXP/T8)

Workflow ID `MiniMaxH3SpeechVerifyT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech Verify & Align / ASR校验裁切 (EXP/T8) · wiring diagram](../docs-cn/art/node-302.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `asr_model_directory` | `STRING` | Text |
| Required | `audio` | `AUDIO` | Audio |
| Required | `beam_size` | `INT` | 1 to 20 |
| Required | `cpu_threads` | `INT` | 1 to 64 |
| Required | `expected_text` | `STRING` | Connected input |
| Required | `language` | `COMBO` | Dropdown |
| Required | `min_similarity` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_speaker_similarity` | `FLOAT` | 0.0 to 1.0 |
| Required | `peak_limit_dbfs` | `FLOAT` | -24.0 to 0.0 |
| Required | `post_padding_seconds` | `FLOAT` | 0.0 to 2.0 |
| Required | `pre_padding_seconds` | `FLOAT` | 0.0 to 2.0 |
| Required | `speaker_check_mode` | `COMBO` | Dropdown |
| Required | `speaker_model_directory` | `STRING` | Text |
| Required | `strict` | `BOOLEAN` | Boolean |
| Required | `unload_after_verify` | `BOOLEAN` | Boolean |
| Required | `unload_speaker_after_verify` | `BOOLEAN` | Boolean |
| Required | `verify_mode` | `COMBO` | Dropdown |
| Optional | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `transcript` | `STRING` | Text |
| Output 3 | `text_similarity` | `FLOAT` | Float |
| Output 4 | `speaker_similarity` | `FLOAT` | Float |
| Output 5 | `accepted` | `BOOLEAN` | Boolean |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-303"></a>

### MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8)

Workflow ID `MiniMaxH3SpeechVRAMPreflightT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8) · wiring diagram](../docs-cn/art/node-303.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `block_when_currently_below_gate` | `BOOLEAN` | Boolean |
| Required | `minimum_headroom_mib` | `FLOAT` | 0.0 to 16384.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `current_gate_pass` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-304"></a>

### MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8)

Workflow ID `MiniMaxH3TimedAudioBedLockT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8) · wiring diagram](../docs-cn/art/node-304.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_latent_fit_policy` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `background_audio` | `AUDIO` | Audio |
| Required | `head_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `tail_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `tail_lock_start_seconds` | `FLOAT` | Connected input |
| Required | `transition_seconds` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `audio_latent` | `LATENT` | Latent samples |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-305"></a>

### MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8)

Workflow ID `MiniMaxH3VoiceLibraryDeleteT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8) · wiring diagram](../docs-cn/art/node-305.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `confirm_delete` | `BOOLEAN` | Boolean |
| Required | `library_name` | `STRING` | Text |
| Output 1 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-306"></a>

### MiniMax H3 Voice Library Load / 加载音色 (EXP/T8)

Workflow ID `MiniMaxH3VoiceLibraryLoadT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Voice Library Load / 加载音色 (EXP/T8) · wiring diagram](../docs-cn/art/node-306.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `library_name` | `STRING` | Text |
| Output 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-307"></a>

### MiniMax H3 Voice Library Save / 保存音色 (EXP/T8)

Workflow ID `MiniMaxH3VoiceLibrarySaveT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Voice Library Save / 保存音色 (EXP/T8) · wiring diagram](../docs-cn/art/node-307.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `library_name` | `STRING` | Text |
| Required | `replace_existing` | `BOOLEAN` | Boolean |
| Required | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-308"></a>

### MiniMax H3 Voice Profile / 音色资料 (EXP/T8)

Workflow ID `MiniMaxH3VoiceProfileT8` · Menu `T8/MiniMax H3/Speech/Experimental`

![MiniMax H3 Voice Profile / 音色资料 (EXP/T8) · wiring diagram](../docs-cn/art/node-308.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `highpass_60hz` | `BOOLEAN` | Boolean |
| Required | `language` | `COMBO` | Dropdown |
| Required | `peak_limit_minus_3_dbfs` | `BOOLEAN` | Boolean |
| Required | `reference_duration_seconds` | `FLOAT` | 0.0 to 15.0 |
| Required | `reference_start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Required | `rights_confirmed` | `BOOLEAN` | Boolean |
| Required | `speaker_id` | `STRING` | Text |
| Required | `voice_description` | `STRING` | Text |
| Required | `voice_mode` | `COMBO` | Dropdown |
| Optional | `reference_audio` | `AUDIO` | Audio |
| Output 1 | `voice_profile` | `H3_T8_VOICE_PROFILE` | — |
| Output 2 | `prepared_reference_audio` | `AUDIO` | Audio |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-309"></a>

### MiniMax H3 Five-View Character Sheet (EXP/T8)

Workflow ID `MiniMaxH3FiveViewConditioningEXPT8` · Menu `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Five-View Character Sheet (EXP/T8) · wiring diagram](../docs-cn/art/node-309.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `prompt` | `STRING` | Text |
| Required | `ref_image` | `IMAGE` | Image batch |
| Required | `size` | `INT` | 512 to 2048 |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `five_view_latent` | `LATENT` | Latent samples |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-310"></a>

### MiniMax H3 Five-View Decode (EXP/T8)

Workflow ID `MiniMaxH3FiveViewDecodeEXPT8` · Menu `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Five-View Decode (EXP/T8) · wiring diagram](../docs-cn/art/node-310.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `five_view_latent` | `LATENT` | Latent samples |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `views_batch` | `IMAGE` | Image batch |
| Output 2 | `horizontal_sheet` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-30.md) · [Next](ports-32.md)
