# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Enhance-A-Video / FETA (Advanced EXP)](#node-221) | `MiniMaxH3EnhanceAVideoT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP)](#node-222) | `MiniMaxH3EnhanceAVideoReferenceComposerT8Advanced` | 8 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP)](#node-223) | `MiniMaxH3EnhanceAVideoAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced)](#node-224) | `MiniMaxH3FaceRefineConditioningT8Advanced` | 7 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced)](#node-225) | `MiniMaxH3FaceRefinePlanT8Advanced` | 18 / 0 | `H3_T8_FACE_REFINE_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced)](#node-226) | `MiniMaxH3FaceRefineSamplerT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced)](#node-227) | `MiniMaxH3FaceRefineStitchAuditT8Advanced` | 10 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced)](#node-228) | `MiniMaxH3RectifiedFlowRestartSamplerT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced)](#node-229) | `MiniMaxH3MotionQualityAuditT8Advanced` | 12 / 1 | `BOOLEAN` · `INT` · `STRING` |
| [MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced)](#node-230) | `MiniMaxH3MotionRepairPlanT8Advanced` | 10 / 0 | `H3_T8_REPAIR_PLAN` · `INT` · `STRING` |

<a name="node-221"></a>

### MiniMax H3 Enhance-A-Video / FETA (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video / FETA (Advanced EXP) · wiring diagram](../docs-cn/art/node-221.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampling_profile` | `COMBO` | Dropdown |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-222"></a>

### MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoReferenceComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP) · wiring diagram](../docs-cn/art/node-222.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-223"></a>

### MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoAuditT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP) · wiring diagram](../docs-cn/art/node-223.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-224"></a>

### MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced)

Workflow ID `MiniMaxH3FaceRefineConditioningT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced) · wiring diagram](../docs-cn/art/node-224.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_multi_shot_exp` | `BOOLEAN` | Boolean |
| Required | `audio_policy` | `COMBO` | Dropdown |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `crops` | `IMAGE` | Image batch |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-225"></a>

### MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced)

Workflow ID `MiniMaxH3FaceRefinePlanT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced) · wiring diagram](../docs-cn/art/node-225.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_chunk_frames` | `INT` | 1 to 64 |
| Required | `canvas_size` | `COMBO` | Dropdown |
| Required | `confidence` | `FLOAT` | 0.01 to 1.0 |
| Required | `crop_context_scale` | `FLOAT` | 1.2 to 8.0 |
| Required | `detector_device` | `COMBO` | Dropdown |
| Required | `detector_mode` | `COMBO` | Dropdown |
| Required | `detector_model` | `COMBO` | Dropdown |
| Required | `fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `manual_roi_height` | `FLOAT` | 0.01 to 1.0 |
| Required | `manual_roi_width` | `FLOAT` | 0.01 to 1.0 |
| Required | `manual_roi_x` | `FLOAT` | 0.0 to 1.0 |
| Required | `manual_roi_y` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_gap_frames` | `INT` | 0 to 48 |
| Required | `max_track_jump` | `FLOAT` | 0.01 to 1.0 |
| Required | `require_h3_grid` | `BOOLEAN` | Boolean |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Required | `smoothing_radius` | `INT` | 0 to 24 |
| Output 1 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| Output 2 | `crops` | `IMAGE` | Image batch |
| Output 3 | `preview` | `IMAGE` | Image batch |
| Output 4 | `report_json` | `STRING` | Text |
| Output 5 | `canvas_width` | `INT` | Integer |
| Output 6 | `canvas_height` | `INT` | Integer |
| Output 7 | `frame_count` | `INT` | Integer |

<a name="node-226"></a>

### MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced)

Workflow ID `MiniMaxH3FaceRefineSamplerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced) · wiring diagram](../docs-cn/art/node-226.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `denoise` | `FLOAT` | 0.01 to 1.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-227"></a>

### MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced)

Workflow ID `MiniMaxH3FaceRefineStitchAuditT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced) · wiring diagram](../docs-cn/art/node-227.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `blend_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `color_match_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| Required | `fallback_neighbor_frames` | `INT` | 0 to 12 |
| Required | `feather_source_px` | `FLOAT` | 0.5 to 256.0 |
| Required | `max_face_mean_abs_delta` | `FLOAT` | 0.01 to 1.0 |
| Required | `paste_region` | `COMBO` | Dropdown |
| Required | `processing_device` | `COMBO` | Dropdown |
| Required | `refined_crops` | `IMAGE` | Image batch |
| Output 1 | `candidate_frames` | `IMAGE` | Image batch |
| Output 2 | `changed_mask` | `MASK` | Mask |
| Output 3 | `fallback_mask` | `MASK` | Mask |
| Output 4 | `fallback_count` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-228"></a>

### MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced)

Workflow ID `MiniMaxH3RectifiedFlowRestartSamplerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced) · wiring diagram](../docs-cn/art/node-228.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `restart_seed` | `INT` | Integer |
| Required | `restart_steps` | `INT` | 0 to 8 |
| Required | `restart_video_sigma` | `FLOAT` | 0.0 to 0.5 |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 10000 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-229"></a>

### MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced)

Workflow ID `MiniMaxH3MotionQualityAuditT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced) · wiring diagram](../docs-cn/art/node-229.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `freeze_delta_ceiling` | `FLOAT` | 0.0 to 1.0 |
| Required | `high_motion_delta_floor` | `FLOAT` | 0.0 to 1.0 |
| Required | `repair_context_frames` | `INT` | Integer |
| Required | `roi_height` | `FLOAT` | 0.01 to 1.0 |
| Required | `roi_mode` | `COMBO` | Dropdown |
| Required | `roi_width` | `FLOAT` | 0.01 to 1.0 |
| Required | `roi_x` | `FLOAT` | 0.0 to 1.0 |
| Required | `roi_y` | `FLOAT` | 0.0 to 1.0 |
| Required | `sharpness_ratio_floor` | `FLOAT` | 0.01 to 1.0 |
| Required | `temporal_instability_multiplier` | `FLOAT` | 1.0 to 100.0 |
| Optional | `face_mask` | `MASK` | Mask |
| Output 1 | `risk_detected` | `BOOLEAN` | Boolean |
| Output 2 | `risk_range_count` | `INT` | Integer |
| Output 3 | `risk_ranges_json` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-230"></a>

### MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced)

Workflow ID `MiniMaxH3MotionRepairPlanT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced) · wiring diagram](../docs-cn/art/node-230.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audit_report_json` | `STRING` | Text |
| Required | `audit_scope` | `COMBO` | Dropdown |
| Required | `context_after_frames` | `INT` | Integer |
| Required | `context_before_frames` | `INT` | Integer |
| Required | `mapping_basis` | `COMBO` | Dropdown |
| Required | `prompt_addendum` | `STRING` | Text |
| Required | `repair_mode` | `COMBO` | Dropdown |
| Required | `seed_stride` | `INT` | Integer |
| Required | `single_shot_index` | `INT` | 0 to 100000 |
| Required | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Output 1 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| Output 2 | `repair_count` | `INT` | Integer |
| Output 3 | `repair_plan_json` | `STRING` | Text |
| Output 4 | `mapping_report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)
