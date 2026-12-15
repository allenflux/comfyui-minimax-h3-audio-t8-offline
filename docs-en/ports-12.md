# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)](#node-111) | `MiniMaxH3PromptRelayLongVideoConditioningT8Advanced` | 22 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)](#node-112) | `MiniMaxH3PromptRelayLongVideoPlanT8Advanced` | 6 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Review &amp; Accept / 预览并接受候选 (EXP/T8)](#node-113) | `MiniMaxH3LongVideoAcceptCandidateT8` | 4 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)](#node-114) | `MiniMaxH3LongVideoContextSaveT8` | 6 / 0 | `STRING` |
| [MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)](#node-115) | `MiniMaxH3LongVideoCandidateSaveT8` | 16 / 0 | `STRING` |
| [MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)](#node-116) | `MiniMaxH3LongVideoPlannerT8` | 7 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)](#node-117) | `MiniMaxH3DualModelLongVideoEXPT8` | 53 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)](#node-118) | `MiniMaxH3DanceMotionSourceEXPT8` | 4 / 2 | `H3_T8_DANCE_MOTION` · `STRING` · `AUDIO` |
| [MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)](#node-119) | `MiniMaxH3LocalMVInNodeRendererT8Advanced` | 21 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)](#node-120) | `MiniMaxH3LocalMVVocalLockRendererV2T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |

<a name="node-111"></a>

### MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)

Workflow ID `MiniMaxH3PromptRelayLongVideoConditioningT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced) · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `context` | `H3_T8_CONTEXT` | — |
| Required | `context_audio` | `COMBO` | Dropdown |
| Required | `context_frames` | `INT` | Connected input |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Connected input |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `segment_index` | `INT` | Connected input |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `first_frame_reuse` | `COMBO` | Dropdown |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `persistent_identity_image` | `IMAGE` | Image batch |
| Optional | `persistent_identity_interval` | `INT` | 1 to 32 |
| Optional | `persistent_identity_strategy` | `COMBO` | Dropdown |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `av_latent` | `LATENT` | Latent samples |
| Output 4 | `mux_audio` | `AUDIO` | Audio |
| Output 5 | `conditioned_prompt` | `STRING` | Text |
| Output 6 | `media_map_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-112"></a>

### MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)

Workflow ID `MiniMaxH3PromptRelayLongVideoPlanT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced) · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `context_frames` | `INT` | Connected input |
| Required | `length` | `INT` | Connected input |
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `segment_index` | `INT` | Connected input |
| Required | `timeline_end_seconds` | `FLOAT` | Connected input |
| Required | `timeline_start_seconds` | `FLOAT` | Connected input |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-113"></a>

### MiniMax H3 Review &amp; Accept / 预览并接受候选 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoAcceptCandidateT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Review & Accept / 预览并接受候选 (EXP/T8) · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_json_path` | `STRING` | Connected input |
| Required | `replace_policy` | `COMBO` | Dropdown |
| Required | `strict_chain_identity` | `BOOLEAN` | Boolean |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `accepted` | `BOOLEAN` | Boolean |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-114"></a>

### MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoContextSaveT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8) · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `chain_id` | `STRING` | Connected input |
| Required | `model_id` | `STRING` | Text |
| Required | `sampling_summary` | `STRING` | Text |
| Required | `save_context` | `BOOLEAN` | Connected input |
| Required | `segment_index` | `INT` | Connected input |
| Output 1 | `context_path` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-115"></a>

### MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoCandidateSaveT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8) · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `candidate_id` | `STRING` | Text |
| Required | `chain_id` | `STRING` | Connected input |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `model_id` | `STRING` | Text |
| Required | `parent_candidate_id` | `STRING` | Connected input |
| Required | `parent_manifest_revision` | `INT` | Connected input |
| Required | `prompt` | `STRING` | Connected input |
| Required | `sampling_summary` | `STRING` | Text |
| Required | `save_context` | `BOOLEAN` | Connected input |
| Required | `seed` | `INT` | Connected input |
| Required | `segment_index` | `INT` | Connected input |
| Required | `timeline_start_seconds` | `FLOAT` | Connected input |
| Output 1 | `candidate_json_path` | `STRING` | Text |
| Output 2 | `candidate_video_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-116"></a>

### MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoPlannerT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8) · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `is_final_segment` | `BOOLEAN` | Boolean |
| Required | `minimum_render_frames` | `INT` | Integer |
| Required | `new_duration_seconds` | `FLOAT` | Float |
| Required | `segment_index` | `INT` | 0 to 99999 |
| Required | `timeline_start_seconds` | `FLOAT` | -1.0 to 86400.0 |
| Output 1 | `chain_id` | `STRING` | Text |
| Output 2 | `segment_index` | `INT` | Integer |
| Output 3 | `length` | `INT` | Integer |
| Output 4 | `context_frames` | `INT` | Integer |
| Output 5 | `trim_start_seconds` | `FLOAT` | Float |
| Output 6 | `final_duration_seconds` | `FLOAT` | Float |
| Output 7 | `timeline_start_seconds` | `FLOAT` | Float |
| Output 8 | `timeline_end_seconds` | `FLOAT` | Float |
| Output 9 | `save_context` | `BOOLEAN` | Boolean |
| Output 10 | `report_json` | `STRING` | Text |

<a name="node-117"></a>

### MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)

Workflow ID `MiniMaxH3DualModelLongVideoEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8) · wiring diagram](../docs-cn/art/node-117.svg)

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
| Required | `coarse_steps` | `COMBO` | Dropdown |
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
| Required | `first_shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `first_shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `global_prompt` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `low_height` | `INT` | 32 to 16384 |
| Required | `low_width` | `INT` | 32 to 16384 |
| Required | `minimum_free_vram_mib` | `INT` | 0 to 65536 |
| Required | `model_pass1` | `MODEL` | Diffusion model |
| Required | `model_pass2` | `MODEL` | Diffusion model |
| Required | `persistent_identity_interval` | `INT` | 1 to 32 |
| Required | `persistent_identity_strategy` | `COMBO` | Dropdown |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `prompt_relay_mode` | `COMBO` | Dropdown |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `refine_steps` | `COMBO` | Dropdown |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `second_audio_source` | `COMBO` | Dropdown |
| Required | `second_audio_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `second_shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `second_shift_video` | `FLOAT` | 0.01 to 100.0 |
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

<a name="node-118"></a>

### MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)

Workflow ID `MiniMaxH3DanceMotionSourceEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8) · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source_fps_denominator` | `INT` | 1 to 10000 |
| Required | `source_fps_numerator` | `INT` | 1 to 240000 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `source_start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Optional | `source_audio` | `AUDIO` | Audio |
| Optional | `source_fps` | `FLOAT` | Connected input |
| Output 1 | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| Output 2 | `report_json` | `STRING` | Text |
| Output 3 | `aligned_original_audio` | `AUDIO` | Audio |

<a name="node-119"></a>

### MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LocalMVInNodeRendererT8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `full_song` | `AUDIO` | Audio |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_id` | `STRING` | Text |
| Required | `mv_prompt_plan` | `H3_T8_MV_PROMPT_PLAN` | — |
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_scenes` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-120"></a>

### MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LocalMVVocalLockRendererV2T8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `full_song` | `AUDIO` | Audio |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_id` | `STRING` | Text |
| Required | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `video_vae` | `VAE` | VAE |
| Required | `vocal_lock_audio` | `AUDIO` | Audio |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_scenes` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
