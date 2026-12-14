# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3SkinFinishQualityVideoStreamT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Quality Stream / 语义低内存肤质收尾 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>amount · FLOAT<br/>bbox_ema_alpha · FLOAT<br/>chunk_frames · INT<br/>另有 24 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_ema_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 8 |
| 必填 | `crf` | `FLOAT` | 0.0 ～ 51.0 |
| 必填 | `crop_expansion` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `detection_threshold` | `FLOAT` | 0.1 ～ 0.95 |
| 必填 | `feature_protection_px` | `INT` | 0 ～ 64 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `highlight_protection` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `low_frequency_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_feather_px` | `INT` | 0 ～ 8 |
| 必填 | `maximum_faces` | `INT` | 1 ～ 12 |
| 必填 | `maximum_radius_px` | `INT` | 1 ～ 128 |
| 必填 | `maximum_temporal_effect_jump` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_class_probability` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_detail` | `FLOAT` | 0.001 ～ 0.1 |
| 必填 | `minimum_face_height_px` | `FLOAT` | 8.0 ～ 512.0 |
| 必填 | `minimum_texture_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `separation_radius_percent` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `shadow_protection` | `FLOAT` | 0.0 ～ 0.9 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `source_detail_gain` | `FLOAT` | 0.0 ～ 1.25 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-192"></a>

### MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishSafetyAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>audit_scope · COMBO<br/>candidate_frames · IMAGE<br/>maximum_mean_abs_change · FLOAT<br/>另有 8 项"] -->|必填| N
    B["audio_passthrough · AUDIO<br/>audio_source · AUDIO<br/>track_plan · H3_T8_SAM31_MULTIFACE_TRACK_PLAN"] -->|可选| N
    N -->|输出| Z["selected · IMAGE<br/>gated_candidate · IMAGE<br/>source · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `audit_scope` | `COMBO` | 下拉选项 |
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `maximum_mean_abs_change` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_peak_abs_change` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_temporal_effect_jump` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_track_leak_fraction` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_temporal_pixels` | `INT` | 1 ～ 1048576 |
| 必填 | `scene_cut_reset_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `temporal_policy` | `COMBO` | 下拉选项 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio_passthrough` | `AUDIO` | 音频 |
| 可选 | `audio_source` | `AUDIO` | 音频 |
| 可选 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 输出 1 | `selected` | `IMAGE` | 图像批次 |
| 输出 2 | `gated_candidate` | `IMAGE` | 图像批次 |
| 输出 3 | `source` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `hard_gate_pass` | `BOOLEAN` | 布尔值 |
| 输出 6 | `failed_frame_count` | `INT` | 整数 |
| 输出 7 | `failure_preview` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-193"></a>

### MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishSemanticMaskT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP)"]
    A["crop_expansion · FLOAT<br/>face_plan · H3_T8_FACE_REFINE_PLAN<br/>feature_protection_px · INT<br/>frames · IMAGE<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["semantic_skin_mask · MASK<br/>mask_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crop_expansion` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| 必填 | `feature_protection_px` | `INT` | 0 ～ 32 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `include_neck` | `BOOLEAN` | 布尔值 |
| 必填 | `maximum_skin_area` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `minimum_class_probability` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_face_weight` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_skin_area` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `parser_model` | `COMBO` | 下拉选项 |
| 必填 | `preview_count` | `INT` | 1 ～ 8 |
| 输出 1 | `semantic_skin_mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-194"></a>

### MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishSpecularFrequencyT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>candidate_frames · IMAGE<br/>chunk_frames · INT<br/>clipping_epsilon · FLOAT<br/>另有 15 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["specular_frequency_candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `clipping_epsilon` | `FLOAT` | 0.0001 ～ 0.05 |
| 必填 | `highlight_detail_suppression` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `highlight_end` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `highlight_start` | `FLOAT` | 0.0 ～ 0.95 |
| 必填 | `low_frequency_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_mask_area` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_radius_px` | `INT` | 1 ～ 128 |
| 必填 | `maximum_specular_delta` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `minimum_mask_area` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `positive_detail_threshold` | `FLOAT` | 0.0 ～ 0.05 |
| 必填 | `separation_radius_percent` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `source_detail_gain` | `FLOAT` | 0.0 ～ 1.25 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `treatment_intent_scale` | `FLOAT` | 0.0001 ～ 0.1 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `specular_frequency_candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `effective_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-195"></a>

### MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishTimelineT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>chunk_frames · INT<br/>execution_mode · COMBO<br/>frames · IMAGE<br/>另有 7 项"] -->|必填| N
    B["audio · AUDIO<br/>identity_assignment · H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT"] -->|可选| N
    N -->|输出| Z["candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `preview_count` | `INT` | 1 ～ 8 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `semantic_report_json` | `STRING` | 文本 |
| 必填 | `semantic_skin_mask` | `MASK` | 遮罩 |
| 必填 | `studio_timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 必填 | `timeline_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `used_skin_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_skin_mask` | `MASK` | 遮罩 |
| 输出 7 | `ownership_preview` | `IMAGE` | 图像批次 |
| 输出 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| 输出 9 | `report_json` | `STRING` | 文本 |

<a name="node-196"></a>

### MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishTextureGuardT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>candidate_frames · IMAGE<br/>chunk_frames · INT<br/>clipping_epsilon · FLOAT<br/>另有 9 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["guarded_candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `clipping_epsilon` | `FLOAT` | 0.0001 ～ 0.05 |
| 必填 | `highlight_protection` | `FLOAT` | 0.55 ～ 1.0 |
| 必填 | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_reference_texture` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_texture_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `shadow_protection` | `FLOAT` | 0.0 ～ 0.45 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `texture_radius` | `INT` | 1 ～ 8 |
| 必填 | `transition_width` | `FLOAT` | 0.001 ～ 0.25 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `guarded_candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `effective_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-197"></a>

### MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishTimelineKeyframeT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP)"]
    A["amount · FLOAT<br/>frame_in_shot · INT<br/>interpolation_to_next · COMBO<br/>preset · COMBO<br/>另有 7 项"] -->|必填| N
    B["previous_plan · H3_T8_SKIN_FINISH_TIMELINE_PLAN"] -->|可选| N
    N -->|输出| Z["timeline_plan · H3_T8_SKIN_FINISH_TIMELINE_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `frame_in_shot` | `INT` | 整数 |
| 必填 | `interpolation_to_next` | `COMBO` | 下拉选项 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `selector` | `STRING` | 文本 |
| 必填 | `selector_type` | `COMBO` | 下拉选项 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `studio_shot_index` | `INT` | 0 ～ 511 |
| 必填 | `studio_timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tone_adjust` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `previous_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| 输出 1 | `timeline_plan` | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-198"></a>

### MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced)

工作流标识 `MiniMaxH3SkinFinishVideoFinalizeT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced)"]
    A["accept_candidate · BOOLEAN<br/>crf · FLOAT<br/>filename_prefix · STRING<br/>processed_frames · IMAGE<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `crf` | `FLOAT` | 0.0 ～ 51.0 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `processed_frames` | `IMAGE` | 图像批次 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-199"></a>

### MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced)

工作流标识 `MiniMaxH3SkinFinishVideoStreamT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced)"]
    A["accept_candidate · BOOLEAN<br/>amount · FLOAT<br/>bbox_ema_alpha · FLOAT<br/>chunk_frames · INT<br/>另有 13 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_ema_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `crf` | `FLOAT` | 0.0 ～ 51.0 |
| 必填 | `detection_threshold` | `FLOAT` | 0.1 ～ 0.95 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `mask_feather_px` | `INT` | 0 ～ 64 |
| 必填 | `maximum_faces` | `INT` | 1 ～ 12 |
| 必填 | `minimum_detail` | `FLOAT` | 0.001 ～ 0.1 |
| 必填 | `minimum_face_height_px` | `FLOAT` | 4.0 ～ 512.0 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-200"></a>

### MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP)

工作流标识 `MiniMaxH3FlashVSRModelT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

```mermaid
flowchart LR
    N["MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP)"]
    A["mode · COMBO<br/>model_directory · COMBO<br/>precision · COMBO"] -->|必填| N
    N -->|输出| Z["flashvsr_model · H3_T8_FLASHVSR_MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model_directory` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 输出 1 | `flashvsr_model` | `H3_T8_FLASHVSR_MODEL` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
