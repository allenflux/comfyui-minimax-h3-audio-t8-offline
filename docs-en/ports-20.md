# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Skin Finish Quality Stream / 语义低内存肤质收尾 (Advanced EXP)](#node-191) | `MiniMaxH3SkinFinishQualityVideoStreamT8Advanced` | 28 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP)](#node-192) | `MiniMaxH3SkinFinishSafetyAuditT8Advanced` | 12 / 3 | `IMAGE` · `AUDIO` · `BOOLEAN` … |
| [MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP)](#node-193) | `MiniMaxH3SkinFinishSemanticMaskT8Advanced` | 11 / 0 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP)](#node-194) | `MiniMaxH3SkinFinishSpecularFrequencyT8Advanced` | 19 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP)](#node-195) | `MiniMaxH3SkinFinishTimelineT8Advanced` | 11 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP)](#node-196) | `MiniMaxH3SkinFinishTextureGuardT8Advanced` | 13 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP)](#node-197) | `MiniMaxH3SkinFinishTimelineKeyframeT8Advanced` | 11 / 1 | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` · `STRING` |
| [MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced)](#node-198) | `MiniMaxH3SkinFinishVideoFinalizeT8Advanced` | 5 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced)](#node-199) | `MiniMaxH3SkinFinishVideoStreamT8Advanced` | 17 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP)](#node-200) | `MiniMaxH3FlashVSRModelT8Advanced` | 3 / 0 | `H3_T8_FLASHVSR_MODEL` · `STRING` |

<a name="node-191"></a>

### MiniMax H3 Skin Finish Quality Stream / 语义低内存肤质收尾 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishQualityVideoStreamT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Quality Stream / 语义低内存肤质收尾 (Advanced EXP) · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_ema_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_frames` | `INT` | 1 to 8 |
| Required | `crf` | `FLOAT` | 0.0 to 51.0 |
| Required | `crop_expansion` | `FLOAT` | 1.0 to 3.0 |
| Required | `detection_threshold` | `FLOAT` | 0.1 to 0.95 |
| Required | `feature_protection_px` | `INT` | 0 to 64 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `highlight_protection` | `FLOAT` | 0.1 to 1.0 |
| Required | `low_frequency_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_feather_px` | `INT` | 0 to 8 |
| Required | `maximum_faces` | `INT` | 1 to 12 |
| Required | `maximum_radius_px` | `INT` | 1 to 128 |
| Required | `maximum_temporal_effect_jump` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_class_probability` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_detail` | `FLOAT` | 0.001 to 0.1 |
| Required | `minimum_face_height_px` | `FLOAT` | 8.0 to 512.0 |
| Required | `minimum_texture_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `scene_cut_threshold` | `FLOAT` | 0.05 to 1.0 |
| Required | `separation_radius_percent` | `FLOAT` | 0.1 to 5.0 |
| Required | `shadow_protection` | `FLOAT` | 0.0 to 0.9 |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `source_detail_gain` | `FLOAT` | 0.0 to 1.25 |
| Required | `source_video` | `VIDEO` | Video |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-192"></a>

### MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishSafetyAuditT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP) · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `audit_scope` | `COMBO` | Dropdown |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `maximum_mean_abs_change` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_peak_abs_change` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_temporal_effect_jump` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_track_leak_fraction` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_temporal_pixels` | `INT` | 1 to 1048576 |
| Required | `scene_cut_reset_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `temporal_policy` | `COMBO` | Dropdown |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio_passthrough` | `AUDIO` | Audio |
| Optional | `audio_source` | `AUDIO` | Audio |
| Optional | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Output 1 | `selected` | `IMAGE` | Image batch |
| Output 2 | `gated_candidate` | `IMAGE` | Image batch |
| Output 3 | `source` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `hard_gate_pass` | `BOOLEAN` | Boolean |
| Output 6 | `failed_frame_count` | `INT` | Integer |
| Output 7 | `failure_preview` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-193"></a>

### MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishSemanticMaskT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP) · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `crop_expansion` | `FLOAT` | 1.0 to 3.0 |
| Required | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| Required | `feature_protection_px` | `INT` | 0 to 32 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `include_neck` | `BOOLEAN` | Boolean |
| Required | `maximum_skin_area` | `FLOAT` | 0.01 to 1.0 |
| Required | `minimum_class_probability` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_face_weight` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_skin_area` | `FLOAT` | 0.0 to 0.25 |
| Required | `parser_model` | `COMBO` | Dropdown |
| Required | `preview_count` | `INT` | 1 to 8 |
| Output 1 | `semantic_skin_mask` | `MASK` | Mask |
| Output 2 | `mask_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-194"></a>

### MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishSpecularFrequencyT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP) · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `clipping_epsilon` | `FLOAT` | 0.0001 to 0.05 |
| Required | `highlight_detail_suppression` | `FLOAT` | 0.0 to 1.0 |
| Required | `highlight_end` | `FLOAT` | 0.05 to 1.0 |
| Required | `highlight_start` | `FLOAT` | 0.0 to 0.95 |
| Required | `low_frequency_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_mask_area` | `FLOAT` | 0.05 to 1.0 |
| Required | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_radius_px` | `INT` | 1 to 128 |
| Required | `maximum_specular_delta` | `FLOAT` | 0.0 to 0.1 |
| Required | `minimum_mask_area` | `FLOAT` | 0.0 to 0.25 |
| Required | `positive_detail_threshold` | `FLOAT` | 0.0 to 0.05 |
| Required | `separation_radius_percent` | `FLOAT` | 0.1 to 5.0 |
| Required | `source_detail_gain` | `FLOAT` | 0.0 to 1.25 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `treatment_intent_scale` | `FLOAT` | 0.0001 to 0.1 |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `specular_frequency_candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `effective_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-195"></a>

### MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishTimelineT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP) · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `preview_count` | `INT` | 1 to 8 |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `semantic_report_json` | `STRING` | Text |
| Required | `semantic_skin_mask` | `MASK` | Mask |
| Required | `studio_timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Required | `timeline_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `used_skin_mask` | `MASK` | Mask |
| Output 6 | `rejected_skin_mask` | `MASK` | Mask |
| Output 7 | `ownership_preview` | `IMAGE` | Image batch |
| Output 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| Output 9 | `report_json` | `STRING` | Text |

<a name="node-196"></a>

### MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishTextureGuardT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP) · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `clipping_epsilon` | `FLOAT` | 0.0001 to 0.05 |
| Required | `highlight_protection` | `FLOAT` | 0.55 to 1.0 |
| Required | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_reference_texture` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_texture_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `shadow_protection` | `FLOAT` | 0.0 to 0.45 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `texture_radius` | `INT` | 1 to 8 |
| Required | `transition_width` | `FLOAT` | 0.001 to 0.25 |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `guarded_candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `effective_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-197"></a>

### MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishTimelineKeyframeT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP) · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `frame_in_shot` | `INT` | Integer |
| Required | `interpolation_to_next` | `COMBO` | Dropdown |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `selector` | `STRING` | Text |
| Required | `selector_type` | `COMBO` | Dropdown |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `studio_shot_index` | `INT` | 0 to 511 |
| Required | `studio_timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `tone_adjust` | `FLOAT` | -1.0 to 1.0 |
| Optional | `previous_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| Output 1 | `timeline_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-198"></a>

### MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced)

Workflow ID `MiniMaxH3SkinFinishVideoFinalizeT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced) · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `crf` | `FLOAT` | 0.0 to 51.0 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `processed_frames` | `IMAGE` | Image batch |
| Required | `source_video` | `VIDEO` | Video |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-199"></a>

### MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced)

Workflow ID `MiniMaxH3SkinFinishVideoStreamT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced) · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_ema_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `crf` | `FLOAT` | 0.0 to 51.0 |
| Required | `detection_threshold` | `FLOAT` | 0.1 to 0.95 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `mask_feather_px` | `INT` | 0 to 64 |
| Required | `maximum_faces` | `INT` | 1 to 12 |
| Required | `minimum_detail` | `FLOAT` | 0.001 to 0.1 |
| Required | `minimum_face_height_px` | `FLOAT` | 4.0 to 512.0 |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `scene_cut_threshold` | `FLOAT` | 0.05 to 1.0 |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `source_video` | `VIDEO` | Video |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-200"></a>

### MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP)

Workflow ID `MiniMaxH3FlashVSRModelT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

![MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model_directory` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Output 1 | `flashvsr_model` | `H3_T8_FLASHVSR_MODEL` | — |
| Output 2 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
