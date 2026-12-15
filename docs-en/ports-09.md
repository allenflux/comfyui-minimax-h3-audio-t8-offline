# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)](#node-81) | `MiniMaxH3TwoPassAudioAuditT8Advanced` | 5 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)](#node-82) | `MiniMaxH3TwoPassLatentReconcileT8Advanced` | 4 / 2 | `LATENT` · `CONDITIONING` · `STRING` |
| [MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)](#node-83) | `MiniMaxH3TwoPassSigmaPlanT8Advanced` | 4 / 0 | `SIGMAS` · `STRING` |
| [MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)](#node-84) | `MiniMaxH3LongVideoColorMatchT8Advanced` | 11 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)](#node-85) | `MiniMaxH3LongVideoSeamDriftT8Advanced` | 12 / 1 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)](#node-86) | `MiniMaxH3LongVideoSamplingPlanT8Advanced` | 4 / 0 | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` · `STRING` |
| [MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)](#node-87) | `MiniMaxH3LongVideoVoiceContextT8Advanced` | 9 / 0 | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)](#node-88) | `MiniMaxH3LongVideoVoiceReviewGateT8Advanced` | 2 / 0 | `STRING` · `BOOLEAN` |
| [FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)](#node-89) | `MiniMaxH3FastH3V2DualModelLongVideoEXPT8` | 48 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)](#node-90) | `MiniMaxH3LongVideoAcceptedContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` … |

<a name="node-81"></a>

### MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)

Workflow ID `MiniMaxH3TwoPassAudioAuditT8Advanced` · Menu `T8/MiniMax H3/Latent/Experimental`

![MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced) · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `expected_audio_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `fail_on_locked_mismatch` | `BOOLEAN` | Boolean |
| Required | `locked_atol` | `FLOAT` | 0.0 to 1.0 |
| Required | `second_pass_input` | `LATENT` | Latent samples |
| Required | `second_pass_output` | `LATENT` | Latent samples |
| Output 1 | `verified_av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-82"></a>

### MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)

Workflow ID `MiniMaxH3TwoPassLatentReconcileT8Advanced` · Menu `T8/MiniMax H3/Latent/Experimental`

![MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced) · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_policy` | `COMBO` | Dropdown |
| Required | `highres_template` | `LATENT` | Latent samples |
| Required | `learned_latent` | `LATENT` | Latent samples |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Optional | `second_pass_audio_source` | `COMBO` | Dropdown |
| Optional | `second_pass_audio_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-83"></a>

### MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)

Workflow ID `MiniMaxH3TwoPassSigmaPlanT8Advanced` · Menu `T8/MiniMax H3/Latent/Experimental`

![MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced) · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coarse_steps` | `INT` | 1 to 1000 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `refine_steps` | `INT` | 1 to 1000 |
| Required | `restart_base_noise` | `FLOAT` | 0.01 to 0.99 |
| Output 1 | `coarse_sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `refine_sigmas` | `SIGMAS` | Sigma schedule |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-84"></a>

### MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoColorMatchT8Advanced` · Menu `T8/MiniMax H3/Long Video/Advanced`

![MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Connected input |
| Required | `context` | `H3_T8_CONTEXT` | — |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `maximum_offset` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_jump` | `FLOAT` | 0.0 to 0.1 |
| Required | `reference_frames` | `INT` | 1 to 24 |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Required | `segment_index` | `INT` | Connected input |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `transition_frames` | `INT` | 1 to 240 |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-85"></a>

### MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoSeamDriftT8Advanced` · Menu `T8/MiniMax H3/Long Video/Advanced`

![MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_window_frames` | `INT` | 1 to 24 |
| Required | `boundary_frames_json` | `STRING` | Text |
| Required | `color_contract` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `maximum_frame_change` | `FLOAT` | 0.0 to 0.5 |
| Required | `maximum_gain` | `FLOAT` | 1.0 to 1.5 |
| Required | `maximum_offset` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_texture_ratio_deviation` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_drift` | `FLOAT` | 0.0 to 0.25 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Required | `transition_frames` | `INT` | 1 to 240 |
| Optional | `person_roi` | `MASK` | Mask |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-86"></a>

### MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoSamplingPlanT8Advanced` · Menu `T8/MiniMax H3/Long Video/Advanced`

![MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `extra_tail_steps` | `INT` | 0 to 8 |
| Required | `manual_sigmas` | `STRING` | Text |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `tail_spacing` | `COMBO` | Dropdown |
| Output 1 | `sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-87"></a>

### MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoVoiceContextT8Advanced` · Menu `T8/MiniMax H3/Long Video/Advanced`

![MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `cross_boundary_policy` | `COMBO` | Dropdown |
| Required | `dialogue_timeline_json` | `STRING` | Text |
| Required | `first_shot_review_required` | `BOOLEAN` | Boolean |
| Required | `global_prompt` | `STRING` | Text |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `voice_bindings_json` | `STRING` | Text |
| Output 1 | `voice_context_plan` | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` | — |
| Output 2 | `segment_prompts_json` | `STRING` | Text |
| Output 3 | `audio_pin_frames_json` | `STRING` | Text |
| Output 4 | `ready` | `BOOLEAN` | Boolean |
| Output 5 | `first_shot_review_required` | `BOOLEAN` | Boolean |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-88"></a>

### MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoVoiceReviewGateT8Advanced` · Menu `T8/MiniMax H3/Long Video/Advanced`

![MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `first_shot_approved` | `BOOLEAN` | Boolean |
| Required | `voice_context_plan` | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` | — |
| Output 1 | `segment_prompts_json` | `STRING` | Text |
| Output 2 | `audio_pin_frames_json` | `STRING` | Text |
| Output 3 | `released` | `BOOLEAN` | Boolean |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-89"></a>

### FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)

Workflow ID `MiniMaxH3FastH3V2DualModelLongVideoEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP) · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `context_audio` | `COMBO` | Dropdown |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `eav_end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `eav_g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `eav_max_workspace_mib` | `INT` | 4 to 512 |
| Required | `eav_mode` | `COMBO` | Dropdown |
| Required | `eav_start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `eav_tau` | `FLOAT` | -32.0 to 32.0 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `first_frame_reuse` | `COMBO` | Dropdown |
| Required | `global_prompt` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `low_height` | `INT` | 32 to 16384 |
| Required | `low_width` | `INT` | 32 to 16384 |
| Required | `minimum_free_vram_mib` | `INT` | 0 to 65536 |
| Required | `model_pass1` | `MODEL` | Diffusion model |
| Required | `model_pass2` | `MODEL` | Diffusion model |
| Required | `persistent_identity_interval` | `INT` | 1 to 32 |
| Required | `persistent_identity_strategy` | `COMBO` | Dropdown |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `prompt_relay_mode` | `COMBO` | Dropdown |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `second_audio_source` | `COMBO` | Dropdown |
| Required | `second_audio_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `upscaler_model` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `color_match` | `BOOLEAN` | Boolean |
| Optional | `color_match_mode` | `COMBO` | Dropdown |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `low_context_source` | `COMBO` | Dropdown |
| Optional | `persistent_identity_image` | `IMAGE` | Image batch |
| Optional | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Optional | `semantic_bridge_pass1` | `T8_SEMANTIC_BRIDGE` | — |
| Optional | `semantic_bridge_pass2` | `T8_SEMANTIC_BRIDGE` | — |
| Optional | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| Optional | `video_context_mode` | `COMBO` | Dropdown |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_segments` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-90"></a>

### MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoAcceptedContextLoadT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8) · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Connected input |
| Required | `segment_index` | `INT` | Connected input |
| Output 1 | `context` | `H3_T8_CONTEXT` | — |
| Output 2 | `has_context` | `BOOLEAN` | Boolean |
| Output 3 | `accepted_candidate_id` | `STRING` | Text |
| Output 4 | `manifest_revision` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
