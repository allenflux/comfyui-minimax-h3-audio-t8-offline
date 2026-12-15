# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Auto Accept &amp; Continue / 自动接受续跑 (EXP/T8)](#node-91) | `MiniMaxH3LongVideoAutoQueueT8` | 10 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)](#node-92) | `MiniMaxH3LongVideoBackgroundStartT8` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)](#node-93) | `MiniMaxH3LongVideoOrchestratorT8` | 13 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)](#node-94) | `MiniMaxH3LongVideoComposeAcceptedT8` | 6 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)](#node-95) | `MiniMaxH3NFEResumeSamplerT8Advanced` | 12 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)](#node-96) | `MiniMaxH3FreeNoiseLongVideoT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)](#node-97) | `MiniMaxH3HyperFlowSingle8LongVideoEXPT8` | 23 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)](#node-98) | `MiniMaxH3HyperFlowLongVideoEXPT8` | 27 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)](#node-99) | `MiniMaxH3LongVideoInNodeLoopEffectsT8Advanced` | 47 / 13 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)](#node-100) | `MiniMaxH3LongVideoInNodeLoopT8Advanced` | 38 / 11 | `VIDEO` · `STRING` · `INT` |

<a name="node-91"></a>

### MiniMax H3 Auto Accept &amp; Continue / 自动接受续跑 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoAutoQueueT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Auto Accept & Continue / 自动接受续跑 (EXP/T8) · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `auto_accept` | `BOOLEAN` | Connected input |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `candidate_json_path` | `STRING` | Connected input |
| Required | `compose_when_complete` | `BOOLEAN` | Boolean |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `job_id` | `STRING` | Connected input |
| Required | `replace_policy` | `COMBO` | Dropdown |
| Required | `strict_chain_identity` | `BOOLEAN` | Boolean |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `accepted` | `BOOLEAN` | Boolean |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `final_video_path` | `STRING` | Text |
| Output 5 | `background_state_json` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-92"></a>

### MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoBackgroundStartT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Background Start / 后台长视频启动 (EXP/T8) · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `max_retries` | `INT` | 0 to 10 |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `retry_delay_seconds` | `FLOAT` | 0.0 to 300.0 |
| Output 1 | `chain_id` | `STRING` | Text |
| Output 2 | `auto_accept` | `BOOLEAN` | Boolean |
| Output 3 | `job_id` | `STRING` | Text |
| Output 4 | `background_state_json` | `STRING` | Text |

<a name="node-93"></a>

### MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoOrchestratorT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8) · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_seed` | `INT` | Integer |
| Required | `chain_id` | `STRING` | Text |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `global_prompt` | `STRING` | Text |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Output 1 | `chain_id` | `STRING` | Text |
| Output 2 | `segment_index` | `INT` | Integer |
| Output 3 | `length` | `INT` | Integer |
| Output 4 | `context_frames` | `INT` | Integer |
| Output 5 | `trim_start_seconds` | `FLOAT` | Float |
| Output 6 | `final_duration_seconds` | `FLOAT` | Float |
| Output 7 | `timeline_start_seconds` | `FLOAT` | Float |
| Output 8 | `timeline_end_seconds` | `FLOAT` | Float |
| Output 9 | `save_context` | `BOOLEAN` | Boolean |
| Output 10 | `is_final_segment` | `BOOLEAN` | Boolean |
| Output 11 | `prompt` | `STRING` | Text |
| Output 12 | `seed` | `INT` | Integer |
| Output 13 | `has_next` | `BOOLEAN` | Boolean |
| Output 14 | `progress` | `FLOAT` | Float |
| Output 15 | `plan_json` | `STRING` | Text |
| Output 16 | `report_json` | `STRING` | Text |
| Output 17 | `steps` | `INT` | Integer |
| Output 18 | `shift_video` | `FLOAT` | Float |
| Output 19 | `shift_audio` | `FLOAT` | Float |
| Output 20 | `sampler_name` | `COMBO` | Dropdown |
| Output 21 | `scheduler` | `COMBO` | Dropdown |
| Output 22 | `sampling_summary` | `STRING` | Text |

<a name="node-94"></a>

### MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoComposeAcceptedT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8) · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `chain_id` | `STRING` | Text |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `require_final_segment` | `BOOLEAN` | Boolean |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-95"></a>

### MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NFEResumeSamplerT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_replace_existing` | `BOOLEAN` | Boolean |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `checkpoint_path` | `STRING` | Text |
| Required | `confirm_checkpoint_write` | `BOOLEAN` | Boolean |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_contract_id` | `STRING` | Text |
| Required | `run_contract_json` | `STRING` | Text |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 100 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `status` | `STRING` | Text |
| Output 5 | `checkpoint_path` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-96"></a>

### MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)

Workflow ID `MiniMaxH3FreeNoiseLongVideoT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP) · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_seed` | `INT` | Integer |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `reuse_ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-97"></a>

### MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowSingle8LongVideoEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8) · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `color_match` | `BOOLEAN` | Boolean |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `global_prompt` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `hyperflow_file` | `COMBO` | Dropdown |
| Required | `minimum_free_vram_mib` | `INT` | 0 to 65536 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_segments` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-98"></a>

### MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowLongVideoEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8) · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `color_match` | `BOOLEAN` | Boolean |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `global_prompt` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `hyperflow_file` | `COMBO` | Dropdown |
| Required | `low_height` | `INT` | 32 to 16384 |
| Required | `low_width` | `INT` | 32 to 16384 |
| Required | `minimum_free_vram_mib` | `INT` | 0 to 65536 |
| Required | `model_pass1` | `MODEL` | Diffusion model |
| Required | `model_pass2` | `MODEL` | Diffusion model |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `upscaler_model` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_segments` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-99"></a>

### MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoInNodeLoopEffectsT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-099.svg)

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
| Required | `minimum_free_vram_mib` | `INT` | 0 to 65536 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_id` | `STRING` | Text |
| Required | `persistent_identity_interval` | `INT` | 1 to 32 |
| Required | `persistent_identity_strategy` | `COMBO` | Dropdown |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `prompt_relay_mode` | `COMBO` | Dropdown |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `long_video_sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| Optional | `persistent_identity_image` | `IMAGE` | Image batch |
| Optional | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Optional | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_segments` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-100"></a>

### MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LongVideoInNodeLoopT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-100.svg)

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
| Required | `filename_prefix` | `STRING` | Text |
| Required | `first_frame_reuse` | `COMBO` | Dropdown |
| Required | `global_prompt` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_id` | `STRING` | Text |
| Required | `persistent_identity_interval` | `INT` | 1 to 32 |
| Required | `persistent_identity_strategy` | `COMBO` | Dropdown |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `long_video_sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| Optional | `persistent_identity_image` | `IMAGE` | Image batch |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_segments` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
