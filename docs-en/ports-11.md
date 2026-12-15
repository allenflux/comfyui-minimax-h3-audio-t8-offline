# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)](#node-101) | `MiniMaxH3LongVideoConditioningT8` | 20 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)](#node-102) | `MiniMaxH3NativeLatentCheckpointLoadT8Advanced` | 4 / 0 | `LATENT` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)](#node-103) | `MiniMaxH3NativeLatentCheckpointSaveT8Advanced` | 6 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)](#node-104) | `MiniMaxH3NativeLatentContinuationConcatT8Advanced` | 6 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)](#node-105) | `MiniMaxH3NativeLatentResumeManifestT8Advanced` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)](#node-106) | `MiniMaxH3NativeLatentTimelineConcatT8Advanced` | 4 / 1 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)](#node-107) | `MiniMaxH3NativeMaskedVideoContextT8Advanced` | 4 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)](#node-108) | `MiniMaxH3NFERunContractT8Advanced` | 5 / 0 | `STRING` |
| [MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)](#node-109) | `MiniMaxH3LongVideoContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)](#node-110) | `MiniMaxH3ProgressiveLongVideoEXPT8` | 37 / 5 | `VIDEO` · `STRING` |

<a name="node-101"></a>

### MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoConditioningT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8) · wiring diagram](../docs-cn/art/node-101.svg)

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
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Connected input |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prompt` | `STRING` | Text |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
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

<a name="node-102"></a>

### MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeLatentCheckpointLoadT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_path` | `STRING` | Text |
| Required | `expected_file_sha256` | `STRING` | Text |
| Required | `expected_manifest_json` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `resume_verified` | `BOOLEAN` | Boolean |
| Output 4 | `checkpoint_id` | `STRING` | Text |
| Output 5 | `content_sha256` | `STRING` | Text |
| Output 6 | `file_sha256` | `STRING` | Text |
| Output 7 | `manifest_json` | `STRING` | Text |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-103"></a>

### MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeLatentCheckpointSaveT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `checkpoint_id` | `STRING` | Text |
| Required | `confirm_save` | `BOOLEAN` | Boolean |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `verify_after_write` | `BOOLEAN` | Boolean |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `checkpoint_path` | `STRING` | Text |
| Output 4 | `file_sha256` | `STRING` | Text |
| Output 5 | `manifest_json` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-104"></a>

### MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeLatentContinuationConcatT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_context_policy` | `COMBO` | Dropdown |
| Required | `conditioning_report_json` | `STRING` | Connected input |
| Required | `continuation_segment` | `LATENT` | Latent samples |
| Required | `output_device` | `COMBO` | Dropdown |
| Required | `planner_report_json` | `STRING` | Connected input |
| Required | `timeline_latent` | `LATENT` | Latent samples |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `physical_frame_count` | `INT` | Integer |
| Output 3 | `visible_frame_count` | `INT` | Integer |
| Output 4 | `trim_tail_frames_after_decode` | `INT` | Integer |
| Output 5 | `audio_latent_steps` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-105"></a>

### MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeLatentResumeManifestT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `checkpoint_id` | `STRING` | Text |
| Required | `expected_manifest_json` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `mismatch_policy` | `COMBO` | Dropdown |
| Output 1 | `status` | `STRING` | Text |
| Output 2 | `resume_verified` | `BOOLEAN` | Boolean |
| Output 3 | `content_sha256` | `STRING` | Text |
| Output 4 | `manifest_json` | `STRING` | Text |

<a name="node-106"></a>

### MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeLatentTimelineConcatT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `first_segment` | `LATENT` | Latent samples |
| Required | `output_device` | `COMBO` | Dropdown |
| Required | `require_identical_metadata` | `BOOLEAN` | Boolean |
| Required | `second_segment` | `LATENT` | Latent samples |
| Optional | `additional_segments` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `total_frame_count` | `INT` | Integer |
| Output 3 | `segment_count` | `INT` | Integer |
| Output 4 | `audio_latent_steps` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-107"></a>

### MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)

Workflow ID `MiniMaxH3NativeMaskedVideoContextT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `conditioning_report_json` | `STRING` | Connected input |
| Required | `context` | `H3_T8_CONTEXT` | — |
| Required | `planner_report_json` | `STRING` | Connected input |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `trim_context_frames` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-108"></a>

### MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)

Workflow ID `MiniMaxH3NFERunContractT8Advanced` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioned_prompt` | `STRING` | Text |
| Required | `conditioning_report` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `media_map_json` | `STRING` | Text |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `run_contract_json` | `STRING` | Text |
| Output 2 | `contract_sha256` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-109"></a>

### MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)

Workflow ID `MiniMaxH3LongVideoContextLoadT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8) · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Connected input |
| Required | `segment_index` | `INT` | Connected input |
| Output 1 | `context` | `H3_T8_CONTEXT` | — |
| Output 2 | `has_context` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-110"></a>

### MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)

Workflow ID `MiniMaxH3ProgressiveLongVideoEXPT8` · Menu `T8/MiniMax H3/Long Video/Experimental`

![MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8) · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `context_audio` | `COMBO` | Dropdown |
| Required | `context_frames` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `eav_end_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Required | `eav_g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `eav_max_workspace_mib` | `INT` | 4 to 512 |
| Required | `eav_mode` | `COMBO` | Dropdown |
| Required | `eav_start_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Required | `eav_tau` | `FLOAT` | -32.0 to 32.0 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `global_prompt` | `STRING` | Text |
| Required | `guide_resize` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 64 to 8192 |
| Required | `low_evaluations` | `INT` | 1 to 999 |
| Required | `low_scale` | `FLOAT` | 0.25 to 0.99 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `render_window_frames` | `INT` | Integer |
| Required | `reserve_vram_mib` | `INT` | 512 to 32768 |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `segment_prompts_json` | `STRING` | Text |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Required | `upscaler_model` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 64 to 8192 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `model_hires` | `MODEL` | Diffusion model |
| Optional | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
