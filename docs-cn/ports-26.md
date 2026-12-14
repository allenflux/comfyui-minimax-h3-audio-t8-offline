# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3FaceRefineWindowStudioCommitT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Window Studio Commit / 人工决策提交 (Advanced)"]
    A["accepted_subranges · STRING<br/>auto_continue · BOOLEAN<br/>base_frames · IMAGE<br/>candidate_window_frames · IMAGE<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["review_frames · IMAGE<br/>current_result_frames · IMAGE<br/>accepted_change_mask · MASK<br/>rejected_change_mask · MASK<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accepted_subranges` | `STRING` | 文本 |
| 必填 | `auto_continue` | `BOOLEAN` | 接线输入 |
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `candidate_window_frames` | `IMAGE` | 图像批次 |
| 必填 | `changed_mask` | `MASK` | 遮罩 |
| 必填 | `confirm_accept` | `BOOLEAN` | 布尔值 |
| 必填 | `decision` | `COMBO` | 下拉选项 |
| 必填 | `edge_fade_frames` | `INT` | 0 ～ 60 |
| 必填 | `job_id` | `STRING` | 接线输入 |
| 必填 | `studio_id` | `STRING` | 文本 |
| 必填 | `window_mapping` | `H3_T8_FACE_REFINE_WINDOW_MAPPING` | — |
| 必填 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| 输出 1 | `review_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `current_result_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `accepted_change_mask` | `MASK` | 遮罩 |
| 输出 4 | `rejected_change_mask` | `MASK` | 遮罩 |
| 输出 5 | `committed` | `BOOLEAN` | 布尔值 |
| 输出 6 | `manifest_path` | `STRING` | 文本 |
| 输出 7 | `resolved_window_count` | `INT` | 整数 |
| 输出 8 | `complete` | `BOOLEAN` | 布尔值 |
| 输出 9 | `background_state_json` | `STRING` | 文本 |
| 输出 10 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-252"></a>

### MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced)

工作流标识 `MiniMaxH3FaceRefineWindowStudioComposeT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced)"]
    A["base_frames · IMAGE<br/>studio_id · STRING<br/>window_plan · H3_T8_FACE_REFINE_WINDOW_PLAN"] -->|必填| N
    B["commit_barrier · STRING"] -->|可选| N
    N -->|输出| Z["result_frames · IMAGE<br/>combined_accepted_mask · MASK<br/>complete · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `studio_id` | `STRING` | 文本 |
| 必填 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| 可选 | `commit_barrier` | `STRING` | 接线输入 |
| 输出 1 | `result_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `combined_accepted_mask` | `MASK` | 遮罩 |
| 输出 3 | `complete` | `BOOLEAN` | 布尔值 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-253"></a>

### MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced)

工作流标识 `MiniMaxH3FaceRefineWindowStudioStartT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Face Refine Window`

```mermaid
flowchart LR
    N["MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced)"]
    A["execution_mode · COMBO<br/>max_retries · INT<br/>release_policy · COMBO<br/>retry_delay_seconds · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["window_index · INT<br/>chain_id · STRING<br/>auto_continue · BOOLEAN<br/>job_id · STRING<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `max_retries` | `INT` | 0 ～ 10 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `retry_delay_seconds` | `FLOAT` | 0.0 ～ 300.0 |
| 必填 | `studio_id` | `STRING` | 文本 |
| 必填 | `window_plan` | `H3_T8_FACE_REFINE_WINDOW_PLAN` | — |
| 输出 1 | `window_index` | `INT` | 整数 |
| 输出 2 | `chain_id` | `STRING` | 文本 |
| 输出 3 | `auto_continue` | `BOOLEAN` | 布尔值 |
| 输出 4 | `job_id` | `STRING` | 文本 |
| 输出 5 | `manifest_path` | `STRING` | 文本 |
| 输出 6 | `complete` | `BOOLEAN` | 布尔值 |
| 输出 7 | `background_state_json` | `STRING` | 文本 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-254"></a>

### MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced)

工作流标识 `MiniMaxH3MotionAutoGateT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced)"]
    A["baseline_audio · AUDIO<br/>baseline_frames · IMAGE<br/>motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>repaired_audio · AUDIO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>did_repair · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `baseline_audio` | `AUDIO` | 音频 |
| 必填 | `baseline_frames` | `IMAGE` | 图像批次 |
| 必填 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `repaired_audio` | `AUDIO` | 音频 |
| 必填 | `repaired_frames` | `IMAGE` | 图像批次 |
| 必填 | `should_repair` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `did_repair` | `BOOLEAN` | 布尔值 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-255"></a>

### MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced)

工作流标识 `MiniMaxH3MotionOverloadAnalyzeT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced)"]
    A["av_latent · LATENT<br/>bridge_tokens · INT<br/>fps · FLOAT<br/>frames · IMAGE<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>heat_preview · IMAGE<br/>should_repair · BOOLEAN<br/>expanded_frames · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `bridge_tokens` | `INT` | 0 ～ 20 |
| 必填 | `fps` | `FLOAT` | 24.0 ～ 24.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `manual_ranges` | `STRING` | 文本 |
| 必填 | `max_hold` | `INT` | 2 ～ 8 |
| 必填 | `minimum_hot_frames` | `INT` | 整数 |
| 必填 | `minimum_profile_contrast` | `FLOAT` | 1.0 ～ 20.0 |
| 必填 | `minimum_residual_motion` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `overload_threshold` | `FLOAT` | 0.5 ～ 20.0 |
| 输出 1 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 输出 2 | `heat_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `should_repair` | `BOOLEAN` | 布尔值 |
| 输出 4 | `expanded_frames` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-256"></a>

### MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced)

工作流标识 `MiniMaxH3MotionRecoverAVT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced)"]
    A["audio_mode · COMBO<br/>generated_audio · AUDIO<br/>generated_frames · IMAGE<br/>motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `generated_audio` | `AUDIO` | 音频 |
| 必填 | `generated_frames` | `IMAGE` | 图像批次 |
| 必填 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `pass1_audio` | `AUDIO` | 音频 |
| 必填 | `pass1_mix` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-257"></a>

### MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced)

工作流标识 `MiniMaxH3MotionRecoveryComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced)"]
    A["av_latent · LATENT<br/>denoise_fraction · FLOAT<br/>minimum_second_pass_nfe · INT<br/>mode · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>sigmas · SIGMAS<br/>motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>actual_second_pass_nfe · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `denoise_fraction` | `FLOAT` | 0.05 ～ 1.0 |
| 必填 | `minimum_second_pass_nfe` | `INT` | 1 ～ 100 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 输出 4 | `actual_second_pass_nfe` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-258"></a>

### MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced)

工作流标识 `MiniMaxH3MotionRetimingPrepareT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced)"]
    A["audio_seed_mode · COMBO<br/>frames · IMAGE<br/>motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>video_vae · VAE"] -->|必填| N
    B["audio_vae · VAE<br/>source_audio · AUDIO"] -->|可选| N
    N -->|输出| Z["av_latent · LATENT<br/>smeared_frames · IMAGE<br/>smeared_audio_seed · AUDIO<br/>motion_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seed_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |
| 可选 | `source_audio` | `AUDIO` | 音频 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `smeared_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `smeared_audio_seed` | `AUDIO` | 音频 |
| 输出 4 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-259"></a>

### MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced)

工作流标识 `MiniMaxH3MotionSegmentPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced)"]
    A["baseline_audio · AUDIO<br/>coverage · COMBO<br/>frames · IMAGE<br/>handle_frames · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["segment_frames · IMAGE<br/>window_plan · H3_T8_MOTION_RECOVERY_PLAN<br/>first_frame · IMAGE<br/>last_frame · IMAGE<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `baseline_audio` | `AUDIO` | 音频 |
| 必填 | `coverage` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `handle_frames` | `INT` | 2 ～ 48 |
| 必填 | `max_expanded_frames` | `INT` | 整数 |
| 必填 | `motion_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `window_index` | `INT` | 0 ～ 999 |
| 输出 1 | `segment_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `window_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 输出 3 | `first_frame` | `IMAGE` | 图像批次 |
| 输出 4 | `last_frame` | `IMAGE` | 图像批次 |
| 输出 5 | `segment_audio` | `AUDIO` | 音频 |
| 输出 6 | `window_count` | `INT` | 整数 |
| 输出 7 | `window_index` | `INT` | 整数 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-260"></a>

### MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced)

工作流标识 `MiniMaxH3MotionWindowCollectT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Motion Recovery`

```mermaid
flowchart LR
    N["MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced)"]
    A["baseline_audio · AUDIO<br/>baseline_frames · IMAGE<br/>feather_frames · INT<br/>recovered_audio · AUDIO<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>complete · BOOLEAN<br/>windows_on_disk · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `baseline_audio` | `AUDIO` | 音频 |
| 必填 | `baseline_frames` | `IMAGE` | 图像批次 |
| 必填 | `feather_frames` | `INT` | 0 ～ 24 |
| 必填 | `recovered_audio` | `AUDIO` | 音频 |
| 必填 | `recovered_segment` | `IMAGE` | 图像批次 |
| 必填 | `run_name` | `STRING` | 文本 |
| 必填 | `store_dir` | `STRING` | 文本 |
| 必填 | `store_dtype` | `COMBO` | 下拉选项 |
| 必填 | `window_plan` | `H3_T8_MOTION_RECOVERY_PLAN` | — |
| 必填 | `write_window` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `complete` | `BOOLEAN` | 布尔值 |
| 输出 4 | `windows_on_disk` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)
