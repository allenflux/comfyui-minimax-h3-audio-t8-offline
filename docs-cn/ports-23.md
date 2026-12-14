# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3EnhanceAVideoT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video / FETA (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampling_profile` | `COMBO` | 下拉选项 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-222"></a>

### MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoReferenceComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-223"></a>

### MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP)"]
    A["av_latent · LATENT<br/>runtime · H3_T8_EAV_RUNTIME"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-224"></a>

### MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced)

工作流标识 `MiniMaxH3FaceRefineConditioningT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced)"]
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
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-225"></a>

### MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced)

工作流标识 `MiniMaxH3FaceRefinePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced)"]
    A["analysis_chunk_frames · INT<br/>canvas_size · COMBO<br/>confidence · FLOAT<br/>crop_context_scale · FLOAT<br/>另有 14 项"] -->|必填| N
    N -->|输出| Z["face_plan · H3_T8_FACE_REFINE_PLAN<br/>crops · IMAGE<br/>preview · IMAGE<br/>report_json · STRING<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_chunk_frames` | `INT` | 1 ～ 64 |
| 必填 | `canvas_size` | `COMBO` | 下拉选项 |
| 必填 | `confidence` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `crop_context_scale` | `FLOAT` | 1.2 ～ 8.0 |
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
| 必填 | `smoothing_radius` | `INT` | 0 ～ 24 |
| 输出 1 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| 输出 2 | `crops` | `IMAGE` | 图像批次 |
| 输出 3 | `preview` | `IMAGE` | 图像批次 |
| 输出 4 | `report_json` | `STRING` | 文本 |
| 输出 5 | `canvas_width` | `INT` | 整数 |
| 输出 6 | `canvas_height` | `INT` | 整数 |
| 输出 7 | `frame_count` | `INT` | 整数 |

<a name="node-226"></a>

### MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced)

工作流标识 `MiniMaxH3FaceRefineSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced)"]
    A["av_latent · LATENT<br/>denoise · FLOAT<br/>model · MODEL<br/>sampler_name · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `denoise` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-227"></a>

### MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced)

工作流标识 `MiniMaxH3FaceRefineStitchAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced)"]
    A["base_frames · IMAGE<br/>blend_strength · FLOAT<br/>color_match_strength · FLOAT<br/>face_plan · H3_T8_FACE_REFINE_PLAN<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["candidate_frames · IMAGE<br/>changed_mask · MASK<br/>fallback_mask · MASK<br/>fallback_count · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `blend_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `color_match_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| 必填 | `fallback_neighbor_frames` | `INT` | 0 ～ 12 |
| 必填 | `feather_source_px` | `FLOAT` | 0.5 ～ 256.0 |
| 必填 | `max_face_mean_abs_delta` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `paste_region` | `COMBO` | 下拉选项 |
| 必填 | `processing_device` | `COMBO` | 下拉选项 |
| 必填 | `refined_crops` | `IMAGE` | 图像批次 |
| 输出 1 | `candidate_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `changed_mask` | `MASK` | 遮罩 |
| 输出 3 | `fallback_mask` | `MASK` | 遮罩 |
| 输出 4 | `fallback_count` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-228"></a>

### MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced)

工作流标识 `MiniMaxH3RectifiedFlowRestartSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced)"]
    A["av_latent · LATENT<br/>model · MODEL<br/>restart_seed · INT<br/>restart_steps · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `restart_seed` | `INT` | 整数 |
| 必填 | `restart_steps` | `INT` | 0 ～ 8 |
| 必填 | `restart_video_sigma` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-229"></a>

### MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced)

工作流标识 `MiniMaxH3MotionQualityAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced)"]
    A["fps · FLOAT<br/>frames · IMAGE<br/>freeze_delta_ceiling · FLOAT<br/>high_motion_delta_floor · FLOAT<br/>另有 8 项"] -->|必填| N
    B["face_mask · MASK"] -->|可选| N
    N -->|输出| Z["risk_detected · BOOLEAN<br/>risk_range_count · INT<br/>risk_ranges_json · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `freeze_delta_ceiling` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `high_motion_delta_floor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `repair_context_frames` | `INT` | 整数 |
| 必填 | `roi_height` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `roi_mode` | `COMBO` | 下拉选项 |
| 必填 | `roi_width` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `roi_x` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `roi_y` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sharpness_ratio_floor` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `temporal_instability_multiplier` | `FLOAT` | 1.0 ～ 100.0 |
| 可选 | `face_mask` | `MASK` | 遮罩 |
| 输出 1 | `risk_detected` | `BOOLEAN` | 布尔值 |
| 输出 2 | `risk_range_count` | `INT` | 整数 |
| 输出 3 | `risk_ranges_json` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-230"></a>

### MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced)

工作流标识 `MiniMaxH3MotionRepairPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced)"]
    A["audit_report_json · STRING<br/>audit_scope · COMBO<br/>context_after_frames · INT<br/>context_before_frames · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["repair_plan · H3_T8_REPAIR_PLAN<br/>repair_count · INT<br/>repair_plan_json · STRING<br/>mapping_report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audit_report_json` | `STRING` | 文本 |
| 必填 | `audit_scope` | `COMBO` | 下拉选项 |
| 必填 | `context_after_frames` | `INT` | 整数 |
| 必填 | `context_before_frames` | `INT` | 整数 |
| 必填 | `mapping_basis` | `COMBO` | 下拉选项 |
| 必填 | `prompt_addendum` | `STRING` | 文本 |
| 必填 | `repair_mode` | `COMBO` | 下拉选项 |
| 必填 | `seed_stride` | `INT` | 整数 |
| 必填 | `single_shot_index` | `INT` | 0 ～ 100000 |
| 必填 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 输出 1 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| 输出 2 | `repair_count` | `INT` | 整数 |
| 输出 3 | `repair_plan_json` | `STRING` | 文本 |
| 输出 4 | `mapping_report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)
