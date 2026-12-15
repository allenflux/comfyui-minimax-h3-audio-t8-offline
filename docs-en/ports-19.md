# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Skin Finish / H3肤质收尾 (T8)](#node-181) | `MiniMaxH3SkinFinishT8` | 8 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP)](#node-182) | `MiniMaxH3SkinFinishDichromaticT8Advanced` | 25 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP)](#node-183) | `MiniMaxH3SkinFinishFrequencySplitT8Advanced` | 13 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP)](#node-184) | `MiniMaxH3SkinFinishSurfaceT8Advanced` | 27 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced)](#node-185) | `MiniMaxH3SkinFinishMultiPersonT8Advanced` | 19 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP)](#node-186) | `MiniMaxH3SkinFinishMultiPersonProfileSemanticMaskT8Advanced` | 17 / 1 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP)](#node-187) | `MiniMaxH3SkinFinishMultiPersonSemanticMaskT8Advanced` | 16 / 1 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP)](#node-188) | `MiniMaxH3SkinFinishPerPersonT8Advanced` | 15 / 3 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP)](#node-189) | `MiniMaxH3SkinFinishPersonProfileT8Advanced` | 7 / 1 | `H3_T8_SKIN_FINISH_PERSON_PROFILES` · `STRING` |
| [MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced)](#node-190) | `MiniMaxH3SkinFinishPreviewAuditT8Advanced` | 9 / 2 | `IMAGE` · `AUDIO` · `STRING` |

<a name="node-181"></a>

### MiniMax H3 Skin Finish / H3肤质收尾 (T8)

Workflow ID `MiniMaxH3SkinFinishT8` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish / H3肤质收尾 (T8) · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `tone_adjust` | `FLOAT` | -1.0 to 1.0 |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `skin_mask` | `MASK` | Mask |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `audio` | `AUDIO` | Audio |
| Output 4 | `used_skin_mask` | `MASK` | Mask |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-182"></a>

### MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishDichromaticT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP) · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `chroma_dilution_softness` | `FLOAT` | 0.001 to 0.5 |
| Required | `chroma_dilution_threshold` | `FLOAT` | 0.0 to 0.25 |
| Required | `chunk_frames` | `INT` | 1 to 16 |
| Required | `clipping_epsilon` | `FLOAT` | 0.0001 to 0.05 |
| Required | `diffuse_chroma_softness` | `FLOAT` | 0.001 to 0.5 |
| Required | `diffuse_radius_percent` | `FLOAT` | 0.1 to 8.0 |
| Required | `maximum_mask_area` | `FLOAT` | 0.05 to 1.0 |
| Required | `maximum_mean_abs_change` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_peak_abs_change` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_radius_px` | `INT` | 1 to 192 |
| Required | `maximum_surface_delta` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_texture_ratio` | `FLOAT` | 1.0 to 2.0 |
| Required | `minimum_diffuse_chroma` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_direction_cosine` | `FLOAT` | -1.0 to 0.99 |
| Required | `minimum_mask_area` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_reference_texture` | `FLOAT` | 0.0 to 0.1 |
| Required | `minimum_texture_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `specular_softness_linear` | `FLOAT` | 0.001 to 0.5 |
| Required | `specular_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `specular_threshold_linear` | `FLOAT` | 0.0 to 0.25 |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `specular_candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `effective_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-183"></a>

### MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishFrequencySplitT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP) · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `clipping_epsilon` | `FLOAT` | 0.0001 to 0.05 |
| Required | `low_frequency_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_mask_area` | `FLOAT` | 0.05 to 1.0 |
| Required | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_radius_px` | `INT` | 1 to 128 |
| Required | `minimum_mask_area` | `FLOAT` | 0.0 to 0.25 |
| Required | `separation_radius_percent` | `FLOAT` | 0.1 to 5.0 |
| Required | `source_detail_gain` | `FLOAT` | 0.0 to 1.25 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `frequency_split_candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `effective_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-184"></a>

### MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishSurfaceT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP) · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `blemish_balance` | `FLOAT` | 0.0 to 1.0 |
| Required | `blemish_threshold` | `FLOAT` | 0.0 to 0.1 |
| Required | `broad_highlight_compression` | `FLOAT` | 0.0 to 1.0 |
| Required | `broad_highlight_end` | `FLOAT` | 0.01 to 1.0 |
| Required | `broad_highlight_start` | `FLOAT` | 0.0 to 0.99 |
| Required | `chunk_frames` | `INT` | 1 to 16 |
| Required | `clipping_epsilon` | `FLOAT` | 0.0001 to 0.05 |
| Required | `edge_epsilon` | `FLOAT` | 1e-06 to 0.1 |
| Required | `edge_protection_scale` | `FLOAT` | 0.001 to 0.5 |
| Required | `highlight_compression` | `FLOAT` | 0.0 to 1.0 |
| Required | `highlight_threshold` | `FLOAT` | 0.0 to 0.1 |
| Required | `maximum_mask_area` | `FLOAT` | 0.05 to 1.0 |
| Required | `maximum_mean_abs_change` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 to 0.25 |
| Required | `maximum_peak_abs_change` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_radius_px` | `INT` | 1 to 128 |
| Required | `maximum_surface_delta` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_mask_area` | `FLOAT` | 0.0 to 0.25 |
| Required | `minimum_reference_texture` | `FLOAT` | 0.0 to 0.1 |
| Required | `minimum_texture_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `surface_radius_percent` | `FLOAT` | 0.1 to 5.0 |
| Required | `surface_smoothing` | `FLOAT` | 0.0 to 1.0 |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `used_skin_mask` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `surface_candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `effective_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `report_json` | `STRING` | Text |

<a name="node-185"></a>

### MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced)

Workflow ID `MiniMaxH3SkinFinishMultiPersonT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced) · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `absolute_start_frame` | `INT` | Integer |
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `bbox_ema_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `detection_threshold` | `FLOAT` | 0.1 to 0.95 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `include_neck` | `BOOLEAN` | Boolean |
| Required | `mask_feather_px` | `INT` | 0 to 64 |
| Required | `max_missing_frames` | `INT` | 0 to 8 |
| Required | `maximum_overlap_frames` | `INT` | 0 to 32 |
| Required | `minimum_detail` | `FLOAT` | 0.001 to 0.1 |
| Required | `minimum_face_height_px` | `FLOAT` | 4.0 to 512.0 |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `protect_features` | `BOOLEAN` | Boolean |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `previous_state` | `H3_T8_SKIN_FINISH_SEQUENCE_STATE` | — |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `used_skin_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `sequence_state` | `H3_T8_SKIN_FINISH_SEQUENCE_STATE` | — |
| Output 9 | `report_json` | `STRING` | Text |
| Output 10 | `emitted_absolute_start` | `INT` | Integer |
| Output 11 | `emitted_frame_count` | `INT` | Integer |

<a name="node-186"></a>

### MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishMultiPersonProfileSemanticMaskT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP) · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detection_threshold` | `FLOAT` | 0.05 to 0.99 |
| Required | `feature_protection_px` | `INT` | 0 to 32 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `include_neck` | `BOOLEAN` | Boolean |
| Required | `maximum_alignment_rms` | `FLOAT` | 0.005 to 0.25 |
| Required | `maximum_skin_area_per_frame` | `FLOAT` | 0.01 to 1.0 |
| Required | `minimum_class_probability` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_detail` | `FLOAT` | 0.0 to 0.2 |
| Required | `minimum_face_height_px` | `FLOAT` | 8.0 to 1024.0 |
| Required | `minimum_person_overlap` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_ready_frame_fraction` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_skin_area_per_face` | `FLOAT` | 0.0 to 0.1 |
| Required | `minimum_track_quality` | `FLOAT` | 0.0 to 1.0 |
| Required | `parser_model` | `COMBO` | Dropdown |
| Required | `preview_count` | `INT` | 1 to 8 |
| Required | `profile_crop_expansion` | `FLOAT` | 1.0 to 3.0 |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Optional | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Output 1 | `semantic_skin_mask` | `MASK` | Mask |
| Output 2 | `mask_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-187"></a>

### MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishMultiPersonSemanticMaskT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP) · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detection_threshold` | `FLOAT` | 0.05 to 0.99 |
| Required | `feature_protection_px` | `INT` | 0 to 32 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `include_neck` | `BOOLEAN` | Boolean |
| Required | `maximum_alignment_rms` | `FLOAT` | 0.005 to 0.25 |
| Required | `maximum_skin_area_per_frame` | `FLOAT` | 0.01 to 1.0 |
| Required | `minimum_class_probability` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_detail` | `FLOAT` | 0.0 to 0.2 |
| Required | `minimum_face_height_px` | `FLOAT` | 8.0 to 1024.0 |
| Required | `minimum_person_overlap` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_ready_frame_fraction` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_skin_area_per_face` | `FLOAT` | 0.0 to 0.1 |
| Required | `minimum_track_quality` | `FLOAT` | 0.0 to 1.0 |
| Required | `parser_model` | `COMBO` | Dropdown |
| Required | `preview_count` | `INT` | 1 to 8 |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Optional | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Output 1 | `semantic_skin_mask` | `MASK` | Mask |
| Output 2 | `mask_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-188"></a>

### MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishPerPersonT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP) · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `default_amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `default_policy` | `COMBO` | Dropdown |
| Required | `default_preset` | `COMBO` | Dropdown |
| Required | `default_shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `default_texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `default_tone_adjust` | `FLOAT` | -1.0 to 1.0 |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `preview_count` | `INT` | 1 to 8 |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `semantic_report_json` | `STRING` | Text |
| Required | `semantic_skin_mask` | `MASK` | Mask |
| Required | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| Optional | `profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `used_skin_mask` | `MASK` | Mask |
| Output 6 | `rejected_skin_mask` | `MASK` | Mask |
| Output 7 | `ownership_preview` | `IMAGE` | Image batch |
| Output 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| Output 9 | `report_json` | `STRING` | Text |

<a name="node-189"></a>

### MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP)

Workflow ID `MiniMaxH3SkinFinishPersonProfileT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP) · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `selector` | `STRING` | Text |
| Required | `selector_type` | `COMBO` | Dropdown |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `tone_adjust` | `FLOAT` | -1.0 to 1.0 |
| Optional | `previous_profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| Output 1 | `profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-190"></a>

### MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced)

Workflow ID `MiniMaxH3SkinFinishPreviewAuditT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced) · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `candidate_frames` | `IMAGE` | Image batch |
| Required | `comparison_position` | `FLOAT` | 0.0 to 1.0 |
| Required | `frame_index` | `INT` | Integer |
| Required | `gate_report_json` | `STRING` | Text |
| Required | `rejected_mask` | `MASK` | Mask |
| Required | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `used_mask` | `MASK` | Mask |
| Optional | `audio_passthrough` | `AUDIO` | Audio |
| Optional | `audio_source` | `AUDIO` | Audio |
| Output 1 | `selected` | `IMAGE` | Image batch |
| Output 2 | `split_comparison` | `IMAGE` | Image batch |
| Output 3 | `source_crop` | `IMAGE` | Image batch |
| Output 4 | `candidate_crop` | `IMAGE` | Image batch |
| Output 5 | `mask_preview` | `IMAGE` | Image batch |
| Output 6 | `difference_preview` | `IMAGE` | Image batch |
| Output 7 | `plus_minus_2_loop` | `IMAGE` | Image batch |
| Output 8 | `audio` | `AUDIO` | Audio |
| Output 9 | `review_report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
