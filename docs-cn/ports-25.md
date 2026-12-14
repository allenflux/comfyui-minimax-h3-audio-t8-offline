# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3FaceRefineManual512RelativeBaselineT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine MANUAL512 REL Baseline / 人工验收512相对模式基线 (Advanced)"]
    A["candidate_frames · IMAGE<br/>denoise_report_json · STRING<br/>face_plan · H3_T8_FACE_REFINE_PARITY_PLAN<br/>latent_report_json · STRING<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["candidate_frames · IMAGE<br/>baseline_report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `denoise_report_json` | `STRING` | 接线输入 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `latent_report_json` | `STRING` | 接线输入 |
| 必填 | `minimum_crop_face_height_px` | `FLOAT` | 64.0 ～ 512.0 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `stitch_report_json` | `STRING` | 接线输入 |
| 输出 1 | `candidate_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `baseline_report_json` | `STRING` | 文本 |

<a name="node-242"></a>

### MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced)

工作流标识 `MiniMaxH3FaceRefineParityLatentT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced)"]
    A["allow_multi_shot_exp · BOOLEAN<br/>audio_policy · COMBO<br/>av_latent · LATENT<br/>crops · IMAGE<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_multi_shot_exp` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_policy` | `COMBO` | 下拉选项 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `crops` | `IMAGE` | 图像批次 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-243"></a>

### MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced)

工作流标识 `MiniMaxH3FaceRefineParityPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced)"]
    A["analysis_chunk_frames · INT<br/>canvas_mode · COMBO<br/>center_smooth_window · INT<br/>confidence · FLOAT<br/>另有 15 项"] -->|必填| N
    N -->|输出| Z["face_plan · H3_T8_FACE_REFINE_PARITY_PLAN<br/>crops · IMAGE<br/>reference_crop · IMAGE<br/>preview · IMAGE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_chunk_frames` | `INT` | 1 ～ 64 |
| 必填 | `canvas_mode` | `COMBO` | 下拉选项 |
| 必填 | `center_smooth_window` | `INT` | 1 ～ 121 |
| 必填 | `confidence` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `crop_factor` | `FLOAT` | 1.2 ～ 8.0 |
| 必填 | `detector_device` | `COMBO` | 下拉选项 |
| 必填 | `detector_mode` | `COMBO` | 下拉选项 |
| 必填 | `detector_model` | `COMBO` | 下拉选项 |
| 必填 | `fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `manual_roi_height` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `manual_roi_width` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `manual_roi_x` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `manual_roi_y` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_gap_frames` | `INT` | 0 ～ 48 |
| 必填 | `max_track_jump` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `require_h3_grid` | `BOOLEAN` | 布尔值 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `size_smooth_window` | `INT` | 1 ～ 181 |
| 输出 1 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 输出 2 | `crops` | `IMAGE` | 图像批次 |
| 输出 3 | `reference_crop` | `IMAGE` | 图像批次 |
| 输出 4 | `preview` | `IMAGE` | 图像批次 |
| 输出 5 | `report_json` | `STRING` | 文本 |
| 输出 6 | `canvas_width` | `INT` | 整数 |
| 输出 7 | `canvas_height` | `INT` | 整数 |
| 输出 8 | `frame_count` | `INT` | 整数 |
| 输出 9 | `reference_frame_index` | `INT` | 整数 |

<a name="node-244"></a>

### MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced)

工作流标识 `MiniMaxH3FaceRefineParityStitchT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced)"]
    A["base_frames · IMAGE<br/>blend · FLOAT<br/>colour_match · FLOAT<br/>face_plan · H3_T8_FACE_REFINE_PARITY_PLAN<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["candidate_frames · IMAGE<br/>changed_mask · MASK<br/>fallback_mask · MASK<br/>fallback_count · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `blend` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `colour_match` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `feather_source_px` | `FLOAT` | 0.0 ～ 256.0 |
| 必填 | `mask_dilation` | `INT` | 0 ～ 256 |
| 必填 | `max_face_mean_abs_delta` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `paste_region` | `COMBO` | 下拉选项 |
| 必填 | `processing_device` | `COMBO` | 下拉选项 |
| 必填 | `refined_crops` | `IMAGE` | 图像批次 |
| 必填 | `undetected_frames` | `COMBO` | 下拉选项 |
| 输出 1 | `candidate_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `changed_mask` | `MASK` | 遮罩 |
| 输出 3 | `fallback_mask` | `MASK` | 遮罩 |
| 输出 4 | `fallback_count` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-245"></a>

### MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced)

工作流标识 `MiniMaxH3FaceRefinePerFrameDenoiseT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced)"]
    A["av_latent · LATENT<br/>face_plan · H3_T8_FACE_REFINE_PARITY_PLAN<br/>face_px_large · FLOAT<br/>face_px_small · FLOAT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `face_px_large` | `FLOAT` | 2.0 ～ 4096.0 |
| 必填 | `face_px_small` | `FLOAT` | 1.0 ～ 2048.0 |
| 必填 | `gamma` | `FLOAT` | 0.05 ～ 8.0 |
| 必填 | `require_locked_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `scale_mode` | `COMBO` | 下拉选项 |
| 必填 | `smooth_frames` | `INT` | 1 ～ 121 |
| 必填 | `strength_large_face` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength_small_face` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `video_mask_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-246"></a>

### MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced)

工作流标识 `MiniMaxH3FaceRefineQualityGateT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced)"]
    A["base_frames · IMAGE<br/>candidate_frames · IMAGE<br/>changed_mask · MASK<br/>edge_fade_frames · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["safe_candidate_frames · IMAGE<br/>accepted_change_mask · MASK<br/>rejected_frame_mask · MASK<br/>accepted_frame_count · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `candidate_frames` | `IMAGE` | 图像批次 |
| 必填 | `changed_mask` | `MASK` | 遮罩 |
| 必填 | `edge_fade_frames` | `INT` | 0 ～ 60 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `max_face_mean_abs_delta` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_residual_temporal_jitter` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_sharpness_ratio` | `FLOAT` | 0.0 ～ 20.0 |
| 必填 | `min_sharpness_ratio` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `min_structure_ssim` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_accept_run` | `INT` | 1 ～ 121 |
| 输出 1 | `safe_candidate_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `accepted_change_mask` | `MASK` | 遮罩 |
| 输出 3 | `rejected_frame_mask` | `MASK` | 遮罩 |
| 输出 4 | `accepted_frame_count` | `INT` | 整数 |
| 输出 5 | `rejected_frame_count` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-247"></a>

### MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced)

工作流标识 `MiniMaxH3FaceRefineSamplerMaskPatchV11T8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Parity`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced)"]
    A["av_latent · LATENT<br/>denoise_report_json · STRING<br/>enabled · BOOLEAN<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `denoise_report_json` | `STRING` | 接线输入 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-248"></a>

### MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced)

工作流标识 `MiniMaxH3FaceRefineManualReviewT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced)"]
    A["accepted_subranges · STRING<br/>base_frames · IMAGE<br/>candidate_window_frames · IMAGE<br/>changed_mask · MASK<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["review_frames · IMAGE<br/>result_frames · IMAGE<br/>accepted_change_mask · MASK<br/>rejected_change_mask · MASK<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accepted_subranges` | `STRING` | 文本 |
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `candidate_window_frames` | `IMAGE` | 图像批次 |
| 必填 | `changed_mask` | `MASK` | 遮罩 |
| 必填 | `confirm_accept` | `BOOLEAN` | 布尔值 |
| 必填 | `decision` | `COMBO` | 下拉选项 |
| 必填 | `edge_fade_frames` | `INT` | 0 ～ 60 |
| 必填 | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| 输出 1 | `review_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `result_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `accepted_change_mask` | `MASK` | 遮罩 |
| 输出 4 | `rejected_change_mask` | `MASK` | 遮罩 |
| 输出 5 | `accepted_frame_count` | `INT` | 整数 |
| 输出 6 | `rejected_frame_count` | `INT` | 整数 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-249"></a>

### MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced)

工作流标识 `MiniMaxH3FaceRefineWindowExtractT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced)"]
    A["base_frames · IMAGE<br/>pad_policy · COMBO<br/>window_index · INT<br/>window_plan · H3_T8_FACE_REFINE_WINDOW_PLAN"] -->|必填| N
    B["source_audio · AUDIO"] -->|可选| N
    N -->|输出| Z["render_frames · IMAGE<br/>render_audio · AUDIO<br/>window_mapping · H3_T8_FACE_REFINE_WINDOW_MAPPING<br/>source_start_seconds · FLOAT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `pad_policy` | `COMBO` | 下拉选项 |
| 必填 | `window_index` | `INT` | 0 ～ 1023 |
| 必填 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| 可选 | `source_audio` | `AUDIO` | 音频 |
| 输出 1 | `render_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `render_audio` | `AUDIO` | 音频 |
| 输出 3 | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| 输出 4 | `source_start_seconds` | `FLOAT` | 浮点数 |
| 输出 5 | `render_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `accept_relative_ranges_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-250"></a>

### MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced)

工作流标识 `MiniMaxH3FaceRefineWindowPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced)"]
    A["base_frames · IMAGE<br/>context_after_frames · INT<br/>context_before_frames · INT<br/>enabled · BOOLEAN<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["window_plan · H3_T8_FACE_REFINE_WINDOW_PLAN<br/>repair_mask_preview · MASK<br/>window_count · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `context_after_frames` | `INT` | 整数 |
| 必填 | `context_before_frames` | `INT` | 整数 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `max_render_frames` | `INT` | 整数 |
| 必填 | `min_render_frames` | `INT` | 整数 |
| 必填 | `overlap_policy` | `COMBO` | 下拉选项 |
| 必填 | `range_mode` | `COMBO` | 下拉选项 |
| 必填 | `repair_ranges` | `STRING` | 文本 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `short_shot_policy` | `COMBO` | 下拉选项 |
| 输出 1 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| 输出 2 | `repair_mask_preview` | `MASK` | 遮罩 |
| 输出 3 | `window_count` | `INT` | 整数 |
| 输出 4 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)
