# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3SkinFinishT8`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish / H3肤质收尾 (T8)"]
    A["amount · FLOAT<br/>chunk_frames · INT<br/>execution_mode · COMBO<br/>frames · IMAGE<br/>另有 4 项"] -->|必填| N
    B["audio · AUDIO<br/>skin_mask · MASK"] -->|可选| N
    N -->|输出| Z["candidate · IMAGE<br/>source · IMAGE<br/>audio · AUDIO<br/>used_skin_mask · MASK<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tone_adjust` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `skin_mask` | `MASK` | 遮罩 |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `audio` | `AUDIO` | 音频 |
| 输出 4 | `used_skin_mask` | `MASK` | 遮罩 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-182"></a>

### MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishDichromaticT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>amount · FLOAT<br/>chroma_dilution_softness · FLOAT<br/>chroma_dilution_threshold · FLOAT<br/>另有 21 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["specular_candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chroma_dilution_softness` | `FLOAT` | 0.001 ～ 0.5 |
| 必填 | `chroma_dilution_threshold` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 16 |
| 必填 | `clipping_epsilon` | `FLOAT` | 0.0001 ～ 0.05 |
| 必填 | `diffuse_chroma_softness` | `FLOAT` | 0.001 ～ 0.5 |
| 必填 | `diffuse_radius_percent` | `FLOAT` | 0.1 ～ 8.0 |
| 必填 | `maximum_mask_area` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `maximum_mean_abs_change` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_peak_abs_change` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_radius_px` | `INT` | 1 ～ 192 |
| 必填 | `maximum_surface_delta` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_texture_ratio` | `FLOAT` | 1.0 ～ 2.0 |
| 必填 | `minimum_diffuse_chroma` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_direction_cosine` | `FLOAT` | -1.0 ～ 0.99 |
| 必填 | `minimum_mask_area` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_reference_texture` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `minimum_texture_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `specular_softness_linear` | `FLOAT` | 0.001 ～ 0.5 |
| 必填 | `specular_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `specular_threshold_linear` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `specular_candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `effective_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-183"></a>

### MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishFrequencySplitT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>candidate_frames · IMAGE<br/>chunk_frames · INT<br/>clipping_epsilon · FLOAT<br/>另有 9 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["frequency_split_candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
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
| 必填 | `low_frequency_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_mask_area` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_radius_px` | `INT` | 1 ～ 128 |
| 必填 | `minimum_mask_area` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `separation_radius_percent` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `source_detail_gain` | `FLOAT` | 0.0 ～ 1.25 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `frequency_split_candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `effective_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-184"></a>

### MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishSurfaceT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>amount · FLOAT<br/>blemish_balance · FLOAT<br/>blemish_threshold · FLOAT<br/>另有 23 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["surface_candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `blemish_balance` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `blemish_threshold` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `broad_highlight_compression` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `broad_highlight_end` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `broad_highlight_start` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 16 |
| 必填 | `clipping_epsilon` | `FLOAT` | 0.0001 ～ 0.05 |
| 必填 | `edge_epsilon` | `FLOAT` | 1e-06 ～ 0.1 |
| 必填 | `edge_protection_scale` | `FLOAT` | 0.001 ～ 0.5 |
| 必填 | `highlight_compression` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `highlight_threshold` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `maximum_mask_area` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `maximum_mean_abs_change` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_new_clipped_fraction` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_peak_abs_change` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_radius_px` | `INT` | 1 ～ 128 |
| 必填 | `maximum_surface_delta` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_mask_area` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_reference_texture` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `minimum_texture_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `surface_radius_percent` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `surface_smoothing` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `used_skin_mask` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `surface_candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `effective_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-185"></a>

### MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced)

工作流标识 `MiniMaxH3SkinFinishMultiPersonT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced)"]
    A["absolute_start_frame · INT<br/>accept_candidate · BOOLEAN<br/>amount · FLOAT<br/>bbox_ema_alpha · FLOAT<br/>另有 15 项"] -->|必填| N
    B["audio · AUDIO<br/>previous_state · H3_T8_SKIN_FINISH_SEQUENCE_STATE"] -->|可选| N
    N -->|输出| Z["candidate · IMAGE<br/>source · IMAGE<br/>selected · IMAGE<br/>audio · AUDIO<br/>另有 7 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `absolute_start_frame` | `INT` | 整数 |
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bbox_ema_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `detection_threshold` | `FLOAT` | 0.1 ～ 0.95 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `include_neck` | `BOOLEAN` | 布尔值 |
| 必填 | `mask_feather_px` | `INT` | 0 ～ 64 |
| 必填 | `max_missing_frames` | `INT` | 0 ～ 8 |
| 必填 | `maximum_overlap_frames` | `INT` | 0 ～ 32 |
| 必填 | `minimum_detail` | `FLOAT` | 0.001 ～ 0.1 |
| 必填 | `minimum_face_height_px` | `FLOAT` | 4.0 ～ 512.0 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `protect_features` | `BOOLEAN` | 布尔值 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `previous_state` | `H3_T8_SKIN_FINISH_SEQUENCE_STATE` | — |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `used_skin_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `sequence_state` | `H3_T8_SKIN_FINISH_SEQUENCE_STATE` | — |
| 输出 9 | `report_json` | `STRING` | 文本 |
| 输出 10 | `emitted_absolute_start` | `INT` | 整数 |
| 输出 11 | `emitted_frame_count` | `INT` | 整数 |

<a name="node-186"></a>

### MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishMultiPersonProfileSemanticMaskT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP)"]
    A["detection_threshold · FLOAT<br/>feature_protection_px · INT<br/>frames · IMAGE<br/>include_neck · BOOLEAN<br/>另有 13 项"] -->|必填| N
    B["identity_assignment · H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT"] -->|可选| N
    N -->|输出| Z["semantic_skin_mask · MASK<br/>mask_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detection_threshold` | `FLOAT` | 0.05 ～ 0.99 |
| 必填 | `feature_protection_px` | `INT` | 0 ～ 32 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `include_neck` | `BOOLEAN` | 布尔值 |
| 必填 | `maximum_alignment_rms` | `FLOAT` | 0.005 ～ 0.25 |
| 必填 | `maximum_skin_area_per_frame` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `minimum_class_probability` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_detail` | `FLOAT` | 0.0 ～ 0.2 |
| 必填 | `minimum_face_height_px` | `FLOAT` | 8.0 ～ 1024.0 |
| 必填 | `minimum_person_overlap` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_ready_frame_fraction` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_skin_area_per_face` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `minimum_track_quality` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `parser_model` | `COMBO` | 下拉选项 |
| 必填 | `preview_count` | `INT` | 1 ～ 8 |
| 必填 | `profile_crop_expansion` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 可选 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 输出 1 | `semantic_skin_mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-187"></a>

### MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishMultiPersonSemanticMaskT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP)"]
    A["detection_threshold · FLOAT<br/>feature_protection_px · INT<br/>frames · IMAGE<br/>include_neck · BOOLEAN<br/>另有 12 项"] -->|必填| N
    B["identity_assignment · H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT"] -->|可选| N
    N -->|输出| Z["semantic_skin_mask · MASK<br/>mask_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detection_threshold` | `FLOAT` | 0.05 ～ 0.99 |
| 必填 | `feature_protection_px` | `INT` | 0 ～ 32 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `include_neck` | `BOOLEAN` | 布尔值 |
| 必填 | `maximum_alignment_rms` | `FLOAT` | 0.005 ～ 0.25 |
| 必填 | `maximum_skin_area_per_frame` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `minimum_class_probability` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_detail` | `FLOAT` | 0.0 ～ 0.2 |
| 必填 | `minimum_face_height_px` | `FLOAT` | 8.0 ～ 1024.0 |
| 必填 | `minimum_person_overlap` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_ready_frame_fraction` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_skin_area_per_face` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `minimum_track_quality` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `parser_model` | `COMBO` | 下拉选项 |
| 必填 | `preview_count` | `INT` | 1 ～ 8 |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 可选 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 输出 1 | `semantic_skin_mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-188"></a>

### MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishPerPersonT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>chunk_frames · INT<br/>default_amount · FLOAT<br/>default_policy · COMBO<br/>另有 11 项"] -->|必填| N
    B["audio · AUDIO<br/>identity_assignment · H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT<br/>profiles · H3_T8_SKIN_FINISH_PERSON_PROFILES"] -->|可选| N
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
| 必填 | `default_amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `default_policy` | `COMBO` | 下拉选项 |
| 必填 | `default_preset` | `COMBO` | 下拉选项 |
| 必填 | `default_shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `default_texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `default_tone_adjust` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `preview_count` | `INT` | 1 ～ 8 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `semantic_report_json` | `STRING` | 文本 |
| 必填 | `semantic_skin_mask` | `MASK` | 遮罩 |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 可选 | `profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `used_skin_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_skin_mask` | `MASK` | 遮罩 |
| 输出 7 | `ownership_preview` | `IMAGE` | 图像批次 |
| 输出 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| 输出 9 | `report_json` | `STRING` | 文本 |

<a name="node-189"></a>

### MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP)

工作流标识 `MiniMaxH3SkinFinishPersonProfileT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP)"]
    A["amount · FLOAT<br/>preset · COMBO<br/>selector · STRING<br/>selector_type · COMBO<br/>另有 3 项"] -->|必填| N
    B["previous_profiles · H3_T8_SKIN_FINISH_PERSON_PROFILES"] -->|可选| N
    N -->|输出| Z["profiles · H3_T8_SKIN_FINISH_PERSON_PROFILES<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `selector` | `STRING` | 文本 |
| 必填 | `selector_type` | `COMBO` | 下拉选项 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tone_adjust` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `previous_profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| 输出 1 | `profiles` | `H3_T8_SKIN_FINISH_PERSON_PROFILES` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-190"></a>

### MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced)

工作流标识 `MiniMaxH3SkinFinishPreviewAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced)"]
    A["accept_candidate · BOOLEAN<br/>candidate_frames · IMAGE<br/>comparison_position · FLOAT<br/>frame_index · INT<br/>另有 5 项"] -->|必填| N
    B["audio_passthrough · AUDIO<br/>audio_source · AUDIO"] -->|可选| N
    N -->|输出| Z["selected · IMAGE<br/>split_comparison · IMAGE<br/>source_crop · IMAGE<br/>candidate_crop · IMAGE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `comparison_position` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `frame_index` | `INT` | 整数 |
| 必填 | `gate_report_json` | `STRING` | 文本 |
| 必填 | `rejected_mask` | `MASK` | 遮罩 |
| 必填 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `used_mask` | `MASK` | 遮罩 |
| 可选 | `audio_passthrough` | `AUDIO` | 音频 |
| 可选 | `audio_source` | `AUDIO` | 音频 |
| 输出 1 | `selected` | `IMAGE` | 图像批次 |
| 输出 2 | `split_comparison` | `IMAGE` | 图像批次 |
| 输出 3 | `source_crop` | `IMAGE` | 图像批次 |
| 输出 4 | `candidate_crop` | `IMAGE` | 图像批次 |
| 输出 5 | `mask_preview` | `IMAGE` | 图像批次 |
| 输出 6 | `difference_preview` | `IMAGE` | 图像批次 |
| 输出 7 | `plus_minus_2_loop` | `IMAGE` | 图像批次 |
| 输出 8 | `audio` | `AUDIO` | 音频 |
| 输出 9 | `review_report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
