# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)](#node-101) | `MiniMaxH3LongVideoConditioningT8` | 20 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)](#node-102) | `MiniMaxH3NativeLatentCheckpointLoadT8Advanced` | 4 / 0 | `LATENT` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)](#node-103) | `MiniMaxH3NativeLatentCheckpointSaveT8Advanced` | 6 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)](#node-104) | `MiniMaxH3NativeLatentContinuationConcatT8Advanced` | 6 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)](#node-105) | `MiniMaxH3NativeLatentResumeManifestT8Advanced` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)](#node-106) | `MiniMaxH3NativeLatentTimelineConcatT8Advanced` | 4 / 1 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)](#node-107) | `MiniMaxH3NativeMaskedVideoContextT8Advanced` | 4 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)](#node-108) | `MiniMaxH3NFERunContractT8Advanced` | 5 / 0 | `STRING` |
| [MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)](#node-109) | `MiniMaxH3LongVideoContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)](#node-110) | `MiniMaxH3ProgressiveLongVideoEXPT8` | 37 / 5 | `VIDEO` · `STRING` |

<a name="node-101"></a>

### MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoConditioningT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_vae · VAE<br/>另有 16 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>first_frame_reuse · COMBO<br/>另有 9 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>av_latent · LATENT<br/>mux_audio · AUDIO<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `context` | `H3_T8_CONTEXT` | — |
| 必填 | `context_audio` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `INT` | 接线输入 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 接线输入 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `first_frame_reuse` | `COMBO` | 下拉选项 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `persistent_identity_image` | `IMAGE` | 图像批次 |
| 可选 | `persistent_identity_interval` | `INT` | 1 ～ 32 |
| 可选 | `persistent_identity_strategy` | `COMBO` | 下拉选项 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `mux_audio` | `AUDIO` | 音频 |
| 输出 5 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 6 | `media_map_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-102"></a>

### MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeLatentCheckpointLoadT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)"]
    A["checkpoint_path · STRING<br/>expected_file_sha256 · STRING<br/>expected_manifest_json · STRING<br/>hash_chunk_megabytes · INT"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>status · STRING<br/>resume_verified · BOOLEAN<br/>checkpoint_id · STRING<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_path` | `STRING` | 文本 |
| 必填 | `expected_file_sha256` | `STRING` | 文本 |
| 必填 | `expected_manifest_json` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `resume_verified` | `BOOLEAN` | 布尔值 |
| 输出 4 | `checkpoint_id` | `STRING` | 文本 |
| 输出 5 | `content_sha256` | `STRING` | 文本 |
| 输出 6 | `file_sha256` | `STRING` | 文本 |
| 输出 7 | `manifest_json` | `STRING` | 文本 |
| 输出 8 | `report_json` | `STRING` | 文本 |

<a name="node-103"></a>

### MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeLatentCheckpointSaveT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)"]
    A["av_latent · LATENT<br/>checkpoint_id · STRING<br/>confirm_save · BOOLEAN<br/>filename_prefix · STRING<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>status · STRING<br/>checkpoint_path · STRING<br/>file_sha256 · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `checkpoint_id` | `STRING` | 文本 |
| 必填 | `confirm_save` | `BOOLEAN` | 布尔值 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `verify_after_write` | `BOOLEAN` | 布尔值 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `checkpoint_path` | `STRING` | 文本 |
| 输出 4 | `file_sha256` | `STRING` | 文本 |
| 输出 5 | `manifest_json` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-104"></a>

### MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeLatentContinuationConcatT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)"]
    A["audio_context_policy · COMBO<br/>conditioning_report_json · STRING<br/>continuation_segment · LATENT<br/>output_device · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>physical_frame_count · INT<br/>visible_frame_count · INT<br/>trim_tail_frames_after_decode · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_context_policy` | `COMBO` | 下拉选项 |
| 必填 | `conditioning_report_json` | `STRING` | 接线输入 |
| 必填 | `continuation_segment` | `LATENT` | 潜空间样本 |
| 必填 | `output_device` | `COMBO` | 下拉选项 |
| 必填 | `planner_report_json` | `STRING` | 接线输入 |
| 必填 | `timeline_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `physical_frame_count` | `INT` | 整数 |
| 输出 3 | `visible_frame_count` | `INT` | 整数 |
| 输出 4 | `trim_tail_frames_after_decode` | `INT` | 整数 |
| 输出 5 | `audio_latent_steps` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-105"></a>

### MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeLatentResumeManifestT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)"]
    A["av_latent · LATENT<br/>checkpoint_id · STRING<br/>expected_manifest_json · STRING<br/>hash_chunk_megabytes · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["status · STRING<br/>resume_verified · BOOLEAN<br/>content_sha256 · STRING<br/>manifest_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `checkpoint_id` | `STRING` | 文本 |
| 必填 | `expected_manifest_json` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `mismatch_policy` | `COMBO` | 下拉选项 |
| 输出 1 | `status` | `STRING` | 文本 |
| 输出 2 | `resume_verified` | `BOOLEAN` | 布尔值 |
| 输出 3 | `content_sha256` | `STRING` | 文本 |
| 输出 4 | `manifest_json` | `STRING` | 文本 |

<a name="node-106"></a>

### MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeLatentTimelineConcatT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)"]
    A["first_segment · LATENT<br/>output_device · COMBO<br/>require_identical_metadata · BOOLEAN<br/>second_segment · LATENT"] -->|必填| N
    B["additional_segments · COMFY_AUTOGROW_V3"] -->|可选| N
    N -->|输出| Z["av_latent · LATENT<br/>total_frame_count · INT<br/>segment_count · INT<br/>audio_latent_steps · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `first_segment` | `LATENT` | 潜空间样本 |
| 必填 | `output_device` | `COMBO` | 下拉选项 |
| 必填 | `require_identical_metadata` | `BOOLEAN` | 布尔值 |
| 必填 | `second_segment` | `LATENT` | 潜空间样本 |
| 可选 | `additional_segments` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `total_frame_count` | `INT` | 整数 |
| 输出 3 | `segment_count` | `INT` | 整数 |
| 输出 4 | `audio_latent_steps` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-107"></a>

### MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)

工作流标识 `MiniMaxH3NativeMaskedVideoContextT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)"]
    A["av_latent · LATENT<br/>conditioning_report_json · STRING<br/>context · H3_T8_CONTEXT<br/>planner_report_json · STRING"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>trim_context_frames · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `conditioning_report_json` | `STRING` | 接线输入 |
| 必填 | `context` | `H3_T8_CONTEXT` | — |
| 必填 | `planner_report_json` | `STRING` | 接线输入 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `trim_context_frames` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-108"></a>

### MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NFERunContractT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)"]
    A["conditioned_prompt · STRING<br/>conditioning_report · STRING<br/>hash_chunk_megabytes · INT<br/>media_map_json · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["run_contract_json · STRING<br/>contract_sha256 · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioned_prompt` | `STRING` | 文本 |
| 必填 | `conditioning_report` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `media_map_json` | `STRING` | 文本 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `run_contract_json` | `STRING` | 文本 |
| 输出 2 | `contract_sha256` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-109"></a>

### MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoContextLoadT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)"]
    A["chain_id · STRING<br/>segment_index · INT"] -->|必填| N
    N -->|输出| Z["context · H3_T8_CONTEXT<br/>has_context · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 接线输入 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 输出 1 | `context` | `H3_T8_CONTEXT` | — |
| 输出 2 | `has_context` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-110"></a>

### MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)

工作流标识 `MiniMaxH3ProgressiveLongVideoEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)"]
    A["audio_bridge_ms · FLOAT<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_seam_policy · COMBO<br/>另有 33 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>model_hires · MODEL<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `context_audio` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `eav_end_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `eav_g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `eav_max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `eav_mode` | `COMBO` | 下拉选项 |
| 必填 | `eav_start_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `eav_tau` | `FLOAT` | -32.0 ～ 32.0 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `guide_resize` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 64 ～ 8192 |
| 必填 | `low_evaluations` | `INT` | 1 ～ 999 |
| 必填 | `low_scale` | `FLOAT` | 0.25 ～ 0.99 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `reserve_vram_mib` | `INT` | 512 ～ 32768 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `upscaler_model` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 64 ～ 8192 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `model_hires` | `MODEL` | 扩散模型 |
| 可选 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
