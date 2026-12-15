# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Face Refine Window Studio Commit / 人工决策提交 (Advanced)](#node-251) | `MiniMaxH3FaceRefineWindowStudioCommitT8Advanced` | 12 / 0 | `IMAGE` · `MASK` · `BOOLEAN` … |
| [MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced)](#node-252) | `MiniMaxH3FaceRefineWindowStudioComposeT8Advanced` | 3 / 1 | `IMAGE` · `MASK` · `BOOLEAN` … |
| [MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced)](#node-253) | `MiniMaxH3FaceRefineWindowStudioStartT8Advanced` | 6 / 0 | `INT` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced)](#node-254) | `MiniMaxH3MotionAutoGateT8Advanced` | 6 / 0 | `IMAGE` · `AUDIO` · `BOOLEAN` … |
| [MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced)](#node-255) | `MiniMaxH3MotionOverloadAnalyzeT8Advanced` | 11 / 0 | `H3_T8_MOTION_RECOVERY_PLAN` · `IMAGE` · `BOOLEAN` … |
| [MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced)](#node-256) | `MiniMaxH3MotionRecoverAVT8Advanced` | 6 / 0 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced)](#node-257) | `MiniMaxH3MotionRecoveryComposerT8Advanced` | 6 / 0 | `LATENT` · `SIGMAS` · `H3_T8_MOTION_RECOVERY_PLAN` … |
| [MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced)](#node-258) | `MiniMaxH3MotionRetimingPrepareT8Advanced` | 4 / 2 | `LATENT` · `IMAGE` · `AUDIO` … |
| [MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced)](#node-259) | `MiniMaxH3MotionSegmentPlanT8Advanced` | 7 / 0 | `IMAGE` · `H3_T8_MOTION_RECOVERY_PLAN` · `AUDIO` … |
| [MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced)](#node-260) | `MiniMaxH3MotionWindowCollectT8Advanced` | 10 / 0 | `IMAGE` · `AUDIO` · `BOOLEAN` … |

<a name="node-251"></a>

### MiniMax H3 Face Refine Window Studio Commit / 人工决策提交 (Advanced)

Workflow ID `MiniMaxH3FaceRefineWindowStudioCommitT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Window Studio Commit / 人工决策提交 (Advanced) · wiring diagram](../docs-cn/art/node-251.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accepted_subranges` | `STRING` | Text |
| Required | `auto_continue` | `BOOLEAN` | Connected input |
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `candidate_window_frames` | `IMAGE` | Image batch |
| Required | `changed_mask` | `MASK` | Mask |
| Required | `confirm_accept` | `BOOLEAN` | Boolean |
| Required | `decision` | `COMBO` | Dropdown |
| Required | `edge_fade_frames` | `INT` | 0 to 60 |
| Required | `job_id` | `STRING` | Connected input |
| Required | `studio_id` | `STRING` | Text |
| Required | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| Required | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| Output 1 | `review_frames` | `IMAGE` | Image batch |
| Output 2 | `current_result_frames` | `IMAGE` | Image batch |
| Output 3 | `accepted_change_mask` | `MASK` | Mask |
| Output 4 | `rejected_change_mask` | `MASK` | Mask |
| Output 5 | `committed` | `BOOLEAN` | Boolean |
| Output 6 | `manifest_path` | `STRING` | Text |
| Output 7 | `resolved_window_count` | `INT` | Integer |
| Output 8 | `complete` | `BOOLEAN` | Boolean |
| Output 9 | `background_state_json` | `STRING` | Text |
| Output 10 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-252"></a>

### MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced)

Workflow ID `MiniMaxH3FaceRefineWindowStudioComposeT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced) · wiring diagram](../docs-cn/art/node-252.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `studio_id` | `STRING` | Text |
| Required | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| Optional | `commit_barrier` | `STRING` | Connected input |
| Output 1 | `result_frames` | `IMAGE` | Image batch |
| Output 2 | `combined_accepted_mask` | `MASK` | Mask |
| Output 3 | `complete` | `BOOLEAN` | Boolean |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-253"></a>

### MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced)

Workflow ID `MiniMaxH3FaceRefineWindowStudioStartT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced) · wiring diagram](../docs-cn/art/node-253.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `max_retries` | `INT` | 0 to 10 |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `retry_delay_seconds` | `FLOAT` | 0.0 to 300.0 |
| Required | `studio_id` | `STRING` | Text |
| Required | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| Output 1 | `window_index` | `INT` | Integer |
| Output 2 | `chain_id` | `STRING` | Text |
| Output 3 | `auto_continue` | `BOOLEAN` | Boolean |
| Output 4 | `job_id` | `STRING` | Text |
| Output 5 | `manifest_path` | `STRING` | Text |
| Output 6 | `complete` | `BOOLEAN` | Boolean |
| Output 7 | `background_state_json` | `STRING` | Text |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-254"></a>

### MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced)

Workflow ID `MiniMaxH3MotionAutoGateT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced) · wiring diagram](../docs-cn/art/node-254.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `baseline_audio` | `AUDIO` | Audio |
| Required | `baseline_frames` | `IMAGE` | Image batch |
| Required | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `repaired_audio` | `AUDIO` | Audio |
| Required | `repaired_frames` | `IMAGE` | Image batch |
| Required | `should_repair` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `did_repair` | `BOOLEAN` | Boolean |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-255"></a>

### MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced)

Workflow ID `MiniMaxH3MotionOverloadAnalyzeT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced) · wiring diagram](../docs-cn/art/node-255.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `bridge_tokens` | `INT` | 0 to 20 |
| Required | `fps` | `FLOAT` | 24.0 to 24.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `manual_ranges` | `STRING` | Text |
| Required | `max_hold` | `INT` | 2 to 8 |
| Required | `minimum_hot_frames` | `INT` | Integer |
| Required | `minimum_profile_contrast` | `FLOAT` | 1.0 to 20.0 |
| Required | `minimum_residual_motion` | `FLOAT` | 0.0 to 1.0 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `overload_threshold` | `FLOAT` | 0.5 to 20.0 |
| Output 1 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Output 2 | `heat_preview` | `IMAGE` | Image batch |
| Output 3 | `should_repair` | `BOOLEAN` | Boolean |
| Output 4 | `expanded_frames` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-256"></a>

### MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced)

Workflow ID `MiniMaxH3MotionRecoverAVT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced) · wiring diagram](../docs-cn/art/node-256.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `generated_audio` | `AUDIO` | Audio |
| Required | `generated_frames` | `IMAGE` | Image batch |
| Required | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `pass1_audio` | `AUDIO` | Audio |
| Required | `pass1_mix` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-257"></a>

### MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced)

Workflow ID `MiniMaxH3MotionRecoveryComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced) · wiring diagram](../docs-cn/art/node-257.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `denoise_fraction` | `FLOAT` | 0.05 to 1.0 |
| Required | `minimum_second_pass_nfe` | `INT` | 1 to 100 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 3 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Output 4 | `actual_second_pass_nfe` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-258"></a>

### MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced)

Workflow ID `MiniMaxH3MotionRetimingPrepareT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced) · wiring diagram](../docs-cn/art/node-258.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seed_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `audio_vae` | `VAE` | VAE |
| Optional | `source_audio` | `AUDIO` | Audio |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `smeared_frames` | `IMAGE` | Image batch |
| Output 3 | `smeared_audio_seed` | `AUDIO` | Audio |
| Output 4 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-259"></a>

### MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced)

Workflow ID `MiniMaxH3MotionSegmentPlanT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced) · wiring diagram](../docs-cn/art/node-259.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `baseline_audio` | `AUDIO` | Audio |
| Required | `coverage` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `handle_frames` | `INT` | 2 to 48 |
| Required | `max_expanded_frames` | `INT` | Integer |
| Required | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `window_index` | `INT` | 0 to 999 |
| Output 1 | `segment_frames` | `IMAGE` | Image batch |
| Output 2 | `window_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Output 3 | `first_frame` | `IMAGE` | Image batch |
| Output 4 | `last_frame` | `IMAGE` | Image batch |
| Output 5 | `segment_audio` | `AUDIO` | Audio |
| Output 6 | `window_count` | `INT` | Integer |
| Output 7 | `window_index` | `INT` | Integer |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-260"></a>

### MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced)

Workflow ID `MiniMaxH3MotionWindowCollectT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

![MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced) · wiring diagram](../docs-cn/art/node-260.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `baseline_audio` | `AUDIO` | Audio |
| Required | `baseline_frames` | `IMAGE` | Image batch |
| Required | `feather_frames` | `INT` | 0 to 24 |
| Required | `recovered_audio` | `AUDIO` | Audio |
| Required | `recovered_segment` | `IMAGE` | Image batch |
| Required | `run_name` | `STRING` | Text |
| Required | `store_dir` | `STRING` | Text |
| Required | `store_dtype` | `COMBO` | Dropdown |
| Required | `window_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| Required | `write_window` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `complete` | `BOOLEAN` | Boolean |
| Output 4 | `windows_on_disk` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)
