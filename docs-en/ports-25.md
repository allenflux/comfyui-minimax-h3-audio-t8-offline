# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Face Refine MANUAL512 REL Baseline / 人工验收512相对模式基线 (Advanced)](#node-241) | `MiniMaxH3FaceRefineManual512RelativeBaselineT8Advanced` | 7 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced)](#node-242) | `MiniMaxH3FaceRefineParityLatentT8Advanced` | 7 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced)](#node-243) | `MiniMaxH3FaceRefineParityPlanT8Advanced` | 19 / 0 | `H3_T8_FACE_REFINE_PARITY_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced)](#node-244) | `MiniMaxH3FaceRefineParityStitchT8Advanced` | 11 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced)](#node-245) | `MiniMaxH3FaceRefinePerFrameDenoiseT8Advanced` | 11 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced)](#node-246) | `MiniMaxH3FaceRefineQualityGateT8Advanced` | 11 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced)](#node-247) | `MiniMaxH3FaceRefineSamplerMaskPatchV11T8Advanced` | 4 / 0 | `MODEL` · `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced)](#node-248) | `MiniMaxH3FaceRefineManualReviewT8Advanced` | 8 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced)](#node-249) | `MiniMaxH3FaceRefineWindowExtractT8Advanced` | 4 / 1 | `IMAGE` · `AUDIO` · `H3_T8_FACE_REFINE_WINDOW_MAPPING` … |
| [MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced)](#node-250) | `MiniMaxH3FaceRefineWindowPlanT8Advanced` | 12 / 0 | `H3_T8_FACE_REFINE_WINDOW_PLAN` · `MASK` · `INT` … |

<a name="node-241"></a>

### MiniMax H3 Face Refine MANUAL512 REL Baseline / 人工验收512相对模式基线 (Advanced)

Workflow ID `MiniMaxH3FaceRefineManual512RelativeBaselineT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine MANUAL512 REL Baseline / 人工验收512相对模式基线 (Advanced) · wiring diagram](../docs-cn/art/node-241.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `denoise_report_json` | `STRING` | Connected input |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `latent_report_json` | `STRING` | Connected input |
| Required | `minimum_crop_face_height_px` | `FLOAT` | 64.0 to 512.0 |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `stitch_report_json` | `STRING` | Connected input |
| Output 1 | `candidate_frames` | `IMAGE` | Image batch |
| Output 2 | `baseline_report_json` | `STRING` | Text |

<a name="node-242"></a>

### MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced)

Workflow ID `MiniMaxH3FaceRefineParityLatentT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced) · wiring diagram](../docs-cn/art/node-242.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_multi_shot_exp` | `BOOLEAN` | Boolean |
| Required | `audio_policy` | `COMBO` | Dropdown |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `crops` | `IMAGE` | Image batch |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-243"></a>

### MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced)

Workflow ID `MiniMaxH3FaceRefineParityPlanT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced) · wiring diagram](../docs-cn/art/node-243.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_chunk_frames` | `INT` | 1 to 64 |
| Required | `canvas_mode` | `COMBO` | Dropdown |
| Required | `center_smooth_window` | `INT` | 1 to 121 |
| Required | `confidence` | `FLOAT` | 0.01 to 1.0 |
| Required | `crop_factor` | `FLOAT` | 1.2 to 8.0 |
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
| Required | `size_smooth_window` | `INT` | 1 to 181 |
| Output 1 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Output 2 | `crops` | `IMAGE` | Image batch |
| Output 3 | `reference_crop` | `IMAGE` | Image batch |
| Output 4 | `preview` | `IMAGE` | Image batch |
| Output 5 | `report_json` | `STRING` | Text |
| Output 6 | `canvas_width` | `INT` | Integer |
| Output 7 | `canvas_height` | `INT` | Integer |
| Output 8 | `frame_count` | `INT` | Integer |
| Output 9 | `reference_frame_index` | `INT` | Integer |

<a name="node-244"></a>

### MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced)

Workflow ID `MiniMaxH3FaceRefineParityStitchT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced) · wiring diagram](../docs-cn/art/node-244.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `blend` | `FLOAT` | 0.0 to 1.0 |
| Required | `colour_match` | `FLOAT` | 0.0 to 1.0 |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `feather_source_px` | `FLOAT` | 0.0 to 256.0 |
| Required | `mask_dilation` | `INT` | 0 to 256 |
| Required | `max_face_mean_abs_delta` | `FLOAT` | 0.01 to 1.0 |
| Required | `paste_region` | `COMBO` | Dropdown |
| Required | `processing_device` | `COMBO` | Dropdown |
| Required | `refined_crops` | `IMAGE` | Image batch |
| Required | `undetected_frames` | `COMBO` | Dropdown |
| Output 1 | `candidate_frames` | `IMAGE` | Image batch |
| Output 2 | `changed_mask` | `MASK` | Mask |
| Output 3 | `fallback_mask` | `MASK` | Mask |
| Output 4 | `fallback_count` | `INT` | Integer |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-245"></a>

### MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced)

Workflow ID `MiniMaxH3FaceRefinePerFrameDenoiseT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced) · wiring diagram](../docs-cn/art/node-245.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `face_px_large` | `FLOAT` | 2.0 to 4096.0 |
| Required | `face_px_small` | `FLOAT` | 1.0 to 2048.0 |
| Required | `gamma` | `FLOAT` | 0.05 to 8.0 |
| Required | `require_locked_audio` | `BOOLEAN` | Boolean |
| Required | `scale_mode` | `COMBO` | Dropdown |
| Required | `smooth_frames` | `INT` | 1 to 121 |
| Required | `strength_large_face` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength_small_face` | `FLOAT` | 0.0 to 1.0 |
| Required | `video_mask_mode` | `COMBO` | Dropdown |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-246"></a>

### MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced)

Workflow ID `MiniMaxH3FaceRefineQualityGateT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced) · wiring diagram](../docs-cn/art/node-246.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `changed_mask` | `MASK` | Mask |
| Required | `edge_fade_frames` | `INT` | 0 to 60 |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| Required | `max_face_mean_abs_delta` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_residual_temporal_jitter` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_sharpness_ratio` | `FLOAT` | 0.0 to 20.0 |
| Required | `min_sharpness_ratio` | `FLOAT` | 0.0 to 10.0 |
| Required | `min_structure_ssim` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_accept_run` | `INT` | 1 to 121 |
| Output 1 | `safe_candidate_frames` | `IMAGE` | Image batch |
| Output 2 | `accepted_change_mask` | `MASK` | Mask |
| Output 3 | `rejected_frame_mask` | `MASK` | Mask |
| Output 4 | `accepted_frame_count` | `INT` | Integer |
| Output 5 | `rejected_frame_count` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-247"></a>

### MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced)

Workflow ID `MiniMaxH3FaceRefineSamplerMaskPatchV11T8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

![MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced) · wiring diagram](../docs-cn/art/node-247.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `denoise_report_json` | `STRING` | Connected input |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-248"></a>

### MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced)

Workflow ID `MiniMaxH3FaceRefineManualReviewT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced) · wiring diagram](../docs-cn/art/node-248.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accepted_subranges` | `STRING` | Text |
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `candidate_window_frames` | `IMAGE` | Image batch |
| Required | `changed_mask` | `MASK` | Mask |
| Required | `confirm_accept` | `BOOLEAN` | Boolean |
| Required | `decision` | `COMBO` | Dropdown |
| Required | `edge_fade_frames` | `INT` | 0 to 60 |
| Required | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| Output 1 | `review_frames` | `IMAGE` | Image batch |
| Output 2 | `result_frames` | `IMAGE` | Image batch |
| Output 3 | `accepted_change_mask` | `MASK` | Mask |
| Output 4 | `rejected_change_mask` | `MASK` | Mask |
| Output 5 | `accepted_frame_count` | `INT` | Integer |
| Output 6 | `rejected_frame_count` | `INT` | Integer |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-249"></a>

### MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced)

Workflow ID `MiniMaxH3FaceRefineWindowExtractT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced) · wiring diagram](../docs-cn/art/node-249.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `pad_policy` | `COMBO` | Dropdown |
| Required | `window_index` | `INT` | 0 to 1023 |
| Required | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| Optional | `source_audio` | `AUDIO` | Audio |
| Output 1 | `render_frames` | `IMAGE` | Image batch |
| Output 2 | `render_audio` | `AUDIO` | Audio |
| Output 3 | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| Output 4 | `source_start_seconds` | `FLOAT` | Float |
| Output 5 | `render_duration_seconds` | `FLOAT` | Float |
| Output 6 | `accept_relative_ranges_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-250"></a>

### MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced)

Workflow ID `MiniMaxH3FaceRefineWindowPlanT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

![MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced) · wiring diagram](../docs-cn/art/node-250.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `context_after_frames` | `INT` | Integer |
| Required | `context_before_frames` | `INT` | Integer |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `fps` | `FLOAT` | 0.01 to 240.0 |
| Required | `max_render_frames` | `INT` | Integer |
| Required | `min_render_frames` | `INT` | Integer |
| Required | `overlap_policy` | `COMBO` | Dropdown |
| Required | `range_mode` | `COMBO` | Dropdown |
| Required | `repair_ranges` | `STRING` | Text |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Required | `short_shot_policy` | `COMBO` | Dropdown |
| Output 1 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| Output 2 | `repair_mask_preview` | `MASK` | Mask |
| Output 3 | `window_count` | `INT` | Integer |
| Output 4 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)
