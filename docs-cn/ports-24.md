# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3ModelTimeBiasSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Smooth Model-Time Bias / 平滑模型时间偏置 (Advanced)"]
    A["av_latent · LATENT<br/>bias · FLOAT<br/>bias_domain · COMBO<br/>end_progress · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `bias` | `FLOAT` | -0.5 ～ 0.0 |
| 必填 | `bias_domain` | `COMBO` | 下拉选项 |
| 必填 | `end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-232"></a>

### MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced)

工作流标识 `MiniMaxH3SpatioTemporalGuidanceT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced)"]
    A["double_blocks · STRING<br/>end_progress · FLOAT<br/>model · MODEL<br/>rescale · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `rescale` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-233"></a>

### MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced)

工作流标识 `MiniMaxH3TemporalDetailEnhanceT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced)"]
    A["blur_radius · INT<br/>blur_sigma · FLOAT<br/>frame_chunk_size · INT<br/>frames · IMAGE<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blur_radius` | `INT` | 0 ～ 8 |
| 必填 | `blur_sigma` | `FLOAT` | 0.1 ～ 8.0 |
| 必填 | `frame_chunk_size` | `INT` | 1 ～ 64 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `maximum_output_megapixels` | `FLOAT` | 0.1 ～ 64.0 |
| 必填 | `motion_threshold` | `FLOAT` | 0.001 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `temporal_guard` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `upscale_factor` | `FLOAT` | 1.0 ～ 4.0 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-234"></a>

### MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced)

工作流标识 `MiniMaxH3TwoPassDetailMixerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced)"]
    A["av_latent · LATENT<br/>bias · FLOAT<br/>bias_domain · COMBO<br/>bias_end_progress · FLOAT<br/>另有 18 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>actual_nfe · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `bias` | `FLOAT` | -0.5 ～ 0.0 |
| 必填 | `bias_domain` | `COMBO` | 下拉选项 |
| 必填 | `bias_end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `bias_start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `enable_model_time_bias` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_restart` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_stg` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_tail` | `BOOLEAN` | 布尔值 |
| 必填 | `extra_tail_steps` | `INT` | 0 ～ 8 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `refine_sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `restart_seed` | `INT` | 整数 |
| 必填 | `restart_steps` | `INT` | 0 ～ 8 |
| 必填 | `restart_video_sigma` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `stg_double_blocks` | `STRING` | 文本 |
| 必填 | `stg_end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `stg_scale` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `stg_start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tail_spacing` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `actual_nfe` | `INT` | 整数 |
| 输出 5 | `planned_joint_av_forwards` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-235"></a>

### MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced)

工作流标识 `MiniMaxH3FaceCastMergeT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced)"]
    A["profile · H3_T8_MULTIFACE_CHARACTER_PROFILE"] -->|必填| N
    B["previous_cast · H3_T8_MULTIFACE_CAST"] -->|可选| N
    N -->|输出| Z["face_cast · H3_T8_MULTIFACE_CAST<br/>reference_contact_sheet · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `profile` | `H3_T8_MULTIFACE_CHARACTER_PROFILE` | — |
| 可选 | `previous_cast` | `H3_T8_MULTIFACE_CAST` | — |
| 输出 1 | `face_cast` | `H3_T8_MULTIFACE_CAST` | — |
| 输出 2 | `reference_contact_sheet` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-236"></a>

### MiniMax H3 Face Character Profile / 多人角色参考 (Advanced)

工作流标识 `MiniMaxH3FaceCharacterProfileT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 Face Character Profile / 多人角色参考 (Advanced)"]
    A["character_id · STRING<br/>reference_face_policy · COMBO<br/>reference_images · IMAGE"] -->|必填| N
    N -->|输出| Z["character_profile · H3_T8_MULTIFACE_CHARACTER_PROFILE<br/>reference_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `character_id` | `STRING` | 文本 |
| 必填 | `reference_face_policy` | `COMBO` | 下拉选项 |
| 必填 | `reference_images` | `IMAGE` | 图像批次 |
| 输出 1 | `character_profile` | `H3_T8_MULTIFACE_CHARACTER_PROFILE` | — |
| 输出 2 | `reference_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-237"></a>

### MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced)

工作流标识 `MiniMaxH3FaceTrackAssignT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced)"]
    A["face_cast · H3_T8_MULTIFACE_CAST<br/>frames · IMAGE<br/>identity_mode · COMBO<br/>identity_samples_per_track · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["identity_assignment · H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT<br/>assignment_preview · IMAGE<br/>report_json · STRING<br/>track_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `face_cast` | `H3_T8_MULTIFACE_CAST` | — |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `identity_mode` | `COMBO` | 下拉选项 |
| 必填 | `identity_samples_per_track` | `INT` | 1 ～ 8 |
| 必填 | `manual_assignments_json` | `STRING` | 文本 |
| 必填 | `minimum_margin` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_similarity` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `preview_stride` | `INT` | 1 ～ 120 |
| 必填 | `strict_identity` | `BOOLEAN` | 布尔值 |
| 必填 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 输出 1 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 输出 2 | `assignment_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `track_count` | `INT` | 整数 |

<a name="node-238"></a>

### MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced)

工作流标识 `MiniMaxH3MultiFaceCompositeT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced)"]
    A["accept_candidate · BOOLEAN<br/>base_frames · IMAGE<br/>candidate_window · IMAGE<br/>changed_mask · MASK<br/>另有 2 项"] -->|必填| N
    B["previous_composite · H3_T8_MULTIFACE_COMPOSITE"] -->|可选| N
    N -->|输出| Z["composited_frames · IMAGE<br/>composite_state · H3_T8_MULTIFACE_COMPOSITE<br/>report_json · STRING<br/>applied_job_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `candidate_window` | `IMAGE` | 图像批次 |
| 必填 | `changed_mask` | `MASK` | 遮罩 |
| 必填 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 必填 | `overlap_policy` | `COMBO` | 下拉选项 |
| 可选 | `previous_composite` | `H3_T8_MULTIFACE_COMPOSITE` | — |
| 输出 1 | `composited_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `composite_state` | `H3_T8_MULTIFACE_COMPOSITE` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `applied_job_count` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-239"></a>

### MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced)

工作流标识 `MiniMaxH3MultiFaceRepairJobT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced)"]
    A["analysis_chunk_frames · INT<br/>canvas_mode · COMBO<br/>center_smooth_window · INT<br/>character_id · STRING<br/>另有 9 项"] -->|必填| N
    B["crop_scale_mode · COMBO<br/>target_face_px · FLOAT"] -->|可选| N
    N -->|输出| Z["face_plan · H3_T8_FACE_REFINE_PARITY_PLAN<br/>base_window · IMAGE<br/>crops · IMAGE<br/>identity_references · IMAGE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `canvas_mode` | `COMBO` | 下拉选项 |
| 必填 | `center_smooth_window` | `INT` | 1 ～ 121 |
| 必填 | `character_id` | `STRING` | 文本 |
| 必填 | `crop_factor` | `FLOAT` | 1.2 ～ 8.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `identity_assignment` | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` | — |
| 必填 | `identity_guard` | `COMBO` | 下拉选项 |
| 必填 | `minimum_similarity` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `shot_id` | `INT` | 0 ～ 999 |
| 必填 | `size_smooth_window` | `INT` | 1 ～ 181 |
| 必填 | `window_frame_count` | `INT` | 整数 |
| 必填 | `window_start_in_shot` | `INT` | 0 ～ 100000 |
| 可选 | `crop_scale_mode` | `COMBO` | 下拉选项 |
| 可选 | `target_face_px` | `FLOAT` | 96.0 ～ 512.0 |
| 输出 1 | `face_plan` | `H3_T8_FACE_REFINE_PARITY_PLAN` | — |
| 输出 2 | `base_window` | `IMAGE` | 图像批次 |
| 输出 3 | `crops` | `IMAGE` | 图像批次 |
| 输出 4 | `identity_references` | `IMAGE` | 图像批次 |
| 输出 5 | `source_reference_crop` | `IMAGE` | 图像批次 |
| 输出 6 | `preview` | `IMAGE` | 图像批次 |
| 输出 7 | `report_json` | `STRING` | 文本 |
| 输出 8 | `absolute_start_frame` | `INT` | 整数 |
| 输出 9 | `window_frame_count` | `INT` | 整数 |

<a name="node-240"></a>

### MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced)

工作流标识 `MiniMaxH3SAM31MultiPersonTrackT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person`

```mermaid
flowchart LR
    N["MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced)"]
    A["analysis_max_side · COMBO<br/>conditioning · CONDITIONING<br/>detect_interval · INT<br/>detection_threshold · FLOAT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["track_plan · H3_T8_SAM31_MULTIFACE_TRACK_PLAN<br/>colored_preview · IMAGE<br/>report_json · STRING<br/>shot_count · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_max_side` | `COMBO` | 下拉选项 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `detect_interval` | `INT` | 1 ～ 24 |
| 必填 | `detection_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fps` | `FLOAT` | 0.01 ～ 240.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `maximum_people` | `INT` | 2 ～ 3 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `preview_stride` | `INT` | 1 ～ 120 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `track_plan` | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` | — |
| 输出 2 | `colored_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `shot_count` | `INT` | 整数 |
| 输出 5 | `shot_local_track_count` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)
