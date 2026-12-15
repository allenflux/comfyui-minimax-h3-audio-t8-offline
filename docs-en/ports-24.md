# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Smooth Model-Time Bias / 平滑模型时间偏置 (Advanced)](#node-231) | `MiniMaxH3ModelTimeBiasSamplerT8Advanced` | 9 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced)](#node-232) | `MiniMaxH3SpatioTemporalGuidanceT8Advanced` | 7 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced)](#node-233) | `MiniMaxH3TemporalDetailEnhanceT8Advanced` | 9 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced)](#node-234) | `MiniMaxH3TwoPassDetailMixerT8Advanced` | 22 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced)](#node-235) | `MiniMaxH3FaceCastMergeT8Advanced` | 1 / 1 | `H3_T8_MULTIFACE_CAST` · `IMAGE` · `STRING` |
| [MiniMax H3 Face Character Profile / 多人角色参考 (Advanced)](#node-236) | `MiniMaxH3FaceCharacterProfileT8Advanced` | 3 / 0 | `H3_T8_MULTIFACE_CHARACTER_PROFILE` · `IMAGE` · `STRING` |
| [MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced)](#node-237) | `MiniMaxH3FaceTrackAssignT8Advanced` | 10 / 0 | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` · `IMAGE` · `STRING` … |
| [MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced)](#node-238) | `MiniMaxH3MultiFaceCompositeT8Advanced` | 6 / 1 | `IMAGE` · `H3_T8_MULTIFACE_COMPOSITE` · `STRING` … |
| [MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced)](#node-239) | `MiniMaxH3MultiFaceRepairJobT8Advanced` | 13 / 2 | `H3_T8_FACE_REFINE_PARITY_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced)](#node-240) | `MiniMaxH3SAM31MultiPersonTrackT8Advanced` | 11 / 0 | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` · `IMAGE` · `STRING` … |

<a name="node-231"></a>

### MiniMax H3 Smooth Model-Time Bias / 平滑模型时间偏置 (Advanced)

Workflow ID `MiniMaxH3ModelTimeBiasSamplerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Smooth Model-Time Bias / 平滑模型时间偏置 (Advanced) · wiring diagram](../docs-cn/art/node-231.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `bias` | `FLOAT` | -0.5 to 0.0 |
| Required | `bias_domain` | `COMBO` | Dropdown |
| Required | `end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `steps` | `INT` | 1 to 10000 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-232"></a>

### MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced)

Workflow ID `MiniMaxH3SpatioTemporalGuidanceT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced) · wiring diagram](../docs-cn/art/node-232.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `double_blocks` | `STRING` | Text |
| Required | `end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `rescale` | `FLOAT` | 0.0 to 1.0 |
| Required | `scale` | `FLOAT` | 0.0 to 5.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `start_progress` | `FLOAT` | 0.0 to 0.99 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-233"></a>

### MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced)

Workflow ID `MiniMaxH3TemporalDetailEnhanceT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced) · wiring diagram](../docs-cn/art/node-233.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blur_radius` | `INT` | 0 to 8 |
| Required | `blur_sigma` | `FLOAT` | 0.1 to 8.0 |
| Required | `frame_chunk_size` | `INT` | 1 to 64 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `maximum_output_megapixels` | `FLOAT` | 0.1 to 64.0 |
| Required | `motion_threshold` | `FLOAT` | 0.001 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `temporal_guard` | `FLOAT` | 0.0 to 1.0 |
| Required | `upscale_factor` | `FLOAT` | 1.0 to 4.0 |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-234"></a>

### MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced)

Workflow ID `MiniMaxH3TwoPassDetailMixerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced) · wiring diagram](../docs-cn/art/node-234.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `bias` | `FLOAT` | -0.5 to 0.0 |
| Required | `bias_domain` | `COMBO` | Dropdown |
| Required | `bias_end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `bias_start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `enable_model_time_bias` | `BOOLEAN` | Boolean |
| Required | `enable_restart` | `BOOLEAN` | Boolean |
| Required | `enable_stg` | `BOOLEAN` | Boolean |
| Required | `enable_tail` | `BOOLEAN` | Boolean |
| Required | `extra_tail_steps` | `INT` | 0 to 8 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `refine_sigmas` | `SIGMAS` | Sigma schedule |
| Required | `restart_seed` | `INT` | Integer |
| Required | `restart_steps` | `INT` | 0 to 8 |
| Required | `restart_video_sigma` | `FLOAT` | 0.0 to 0.5 |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `stg_double_blocks` | `STRING` | Text |
| Required | `stg_end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `stg_scale` | `FLOAT` | 0.0 to 5.0 |
| Required | `stg_start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tail_spacing` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `actual_nfe` | `INT` | Integer |
| Output 5 | `planned_joint_av_forwards` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-235"></a>

### MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced)

Workflow ID `MiniMaxH3FaceCastMergeT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced) · wiring diagram](../docs-cn/art/node-235.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `profile` | `H3_T8_MULTIFACE_CHARACTER_PROFILE` | — |
| Optional | `previous_cast` | `H3_T8_MULTIFACE_CAST` | — |
| Output 1 | `face_cast` | `H3_T8_MULTIFACE_CAST` | — |
| Output 2 | `reference_contact_sheet` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-236"></a>

### MiniMax H3 Face Character Profile / 多人角色参考 (Advanced)

Workflow ID `MiniMaxH3FaceCharacterProfileT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 Face Character Profile / 多人角色参考 (Advanced) · wiring diagram](../docs-cn/art/node-236.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `character_id` | `STRING` | Text |
| Required | `reference_face_policy` | `COMBO` | Dropdown |
| Required | `reference_images` | `IMAGE` | Image batch |
| Output 1 | `character_profile` | `H3_T8_MULTIFACE_CHARACTER_PROFILE` | — |
| Output 2 | `reference_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-237"></a>

### MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced)

Workflow ID `MiniMaxH3FaceTrackAssignT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced) · wiring diagram](../docs-cn/art/node-237.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `face_cast` | `H3_T8_MULTIFACE_CAST` | — |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `identity_mode` | `COMBO` | Dropdown |
| Required | `identity_samples_per_track` | `INT` | 1 to 8 |
| Required | `manual_assignments_json` | `STRING` | Text |
| Required | `minimum_margin` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_similarity` | `FLOAT` | -1.0 to 1.0 |
| Required | `preview_stride` | `INT` | 1 to 120 |
| Required | `strict_identity` | `BOOLEAN` | Boolean |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Output 1 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Output 2 | `assignment_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `track_count` | `INT` | Integer |

<a name="node-238"></a>

### MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced)

Workflow ID `MiniMaxH3MultiFaceCompositeT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced) · wiring diagram](../docs-cn/art/node-238.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `candidate_window` | `IMAGE` | Image batch |
| Required | `changed_mask` | `MASK` | Mask |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `overlap_policy` | `COMBO` | Dropdown |
| Optional | `previous_composite` | `H3_T8_MULTIFACE_COMPOSITE` | — |
| Output 1 | `composited_frames` | `IMAGE` | Image batch |
| Output 2 | `composite_state` | `H3_T8_MULTIFACE_COMPOSITE` | — |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `applied_job_count` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-239"></a>

### MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced)

Workflow ID `MiniMaxH3MultiFaceRepairJobT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced) · wiring diagram](../docs-cn/art/node-239.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_chunk_frames` | `INT` | 1 to 32 |
| Required | `canvas_mode` | `COMBO` | Dropdown |
| Required | `center_smooth_window` | `INT` | 1 to 121 |
| Required | `character_id` | `STRING` | Text |
| Required | `crop_factor` | `FLOAT` | 1.2 to 8.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Required | `identity_guard` | `COMBO` | Dropdown |
| Required | `minimum_similarity` | `FLOAT` | -1.0 to 1.0 |
| Required | `shot_id` | `INT` | 0 to 999 |
| Required | `size_smooth_window` | `INT` | 1 to 181 |
| Required | `window_frame_count` | `INT` | Integer |
| Required | `window_start_in_shot` | `INT` | 0 to 100000 |
| Optional | `crop_scale_mode` | `COMBO` | Dropdown |
| Optional | `target_face_px` | `FLOAT` | 96.0 to 512.0 |
| Output 1 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Output 2 | `base_window` | `IMAGE` | Image batch |
| Output 3 | `crops` | `IMAGE` | Image batch |
| Output 4 | `identity_references` | `IMAGE` | Image batch |
| Output 5 | `source_reference_crop` | `IMAGE` | Image batch |
| Output 6 | `preview` | `IMAGE` | Image batch |
| Output 7 | `report_json` | `STRING` | Text |
| Output 8 | `absolute_start_frame` | `INT` | Integer |
| Output 9 | `window_frame_count` | `INT` | Integer |

<a name="node-240"></a>

### MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced)

Workflow ID `MiniMaxH3SAM31MultiPersonTrackT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

![MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced) · wiring diagram](../docs-cn/art/node-240.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_max_side` | `COMBO` | Dropdown |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `detect_interval` | `INT` | 1 to 24 |
| Required | `detection_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `maximum_people` | `INT` | 2 to 3 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `preview_stride` | `INT` | 1 to 120 |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Output 2 | `colored_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `shot_count` | `INT` | Integer |
| Output 5 | `shot_local_track_count` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)
