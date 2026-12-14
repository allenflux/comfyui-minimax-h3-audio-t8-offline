# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)](#node-111) | `MiniMaxH3PromptRelayLongVideoConditioningT8Advanced` | 22 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)](#node-112) | `MiniMaxH3PromptRelayLongVideoPlanT8Advanced` | 6 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Review &amp; Accept / 预览并接受候选 (EXP/T8)](#node-113) | `MiniMaxH3LongVideoAcceptCandidateT8` | 4 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)](#node-114) | `MiniMaxH3LongVideoContextSaveT8` | 6 / 0 | `STRING` |
| [MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)](#node-115) | `MiniMaxH3LongVideoCandidateSaveT8` | 16 / 0 | `STRING` |
| [MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)](#node-116) | `MiniMaxH3LongVideoPlannerT8` | 7 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)](#node-117) | `MiniMaxH3DualModelLongVideoEXPT8` | 53 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)](#node-118) | `MiniMaxH3DanceMotionSourceEXPT8` | 4 / 2 | `H3_T8_DANCE_MOTION` · `STRING` · `AUDIO` |
| [MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)](#node-119) | `MiniMaxH3LocalMVInNodeRendererT8Advanced` | 21 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)](#node-120) | `MiniMaxH3LocalMVVocalLockRendererV2T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |

<a name="node-111"></a>

### MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)

工作流标识 `MiniMaxH3PromptRelayLongVideoConditioningT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_vae · VAE<br/>另有 18 项"] -->|必填| N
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
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 接线输入 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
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

<a name="node-112"></a>

### MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)

工作流标识 `MiniMaxH3PromptRelayLongVideoPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)"]
    A["context_frames · INT<br/>length · INT<br/>prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>segment_index · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>compiled_prompt · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `context_frames` | `INT` | 接线输入 |
| 必填 | `length` | `INT` | 接线输入 |
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 必填 | `timeline_end_seconds` | `FLOAT` | 接线输入 |
| 必填 | `timeline_start_seconds` | `FLOAT` | 接线输入 |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-113"></a>

### MiniMax H3 Review &amp; Accept / 预览并接受候选 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoAcceptCandidateT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Review   Accept / 预览并接受候选 (EXP/T8)"]
    A["accept_candidate · BOOLEAN<br/>candidate_json_path · STRING<br/>replace_policy · COMBO<br/>strict_chain_identity · BOOLEAN"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>accepted · BOOLEAN<br/>manifest_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_json_path` | `STRING` | 接线输入 |
| 必填 | `replace_policy` | `COMBO` | 下拉选项 |
| 必填 | `strict_chain_identity` | `BOOLEAN` | 布尔值 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `accepted` | `BOOLEAN` | 布尔值 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-114"></a>

### MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoContextSaveT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)"]
    A["av_latent · LATENT<br/>chain_id · STRING<br/>model_id · STRING<br/>sampling_summary · STRING<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["context_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `chain_id` | `STRING` | 接线输入 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `sampling_summary` | `STRING` | 文本 |
| 必填 | `save_context` | `BOOLEAN` | 接线输入 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 输出 1 | `context_path` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-115"></a>

### MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoCandidateSaveT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)"]
    A["audio · AUDIO<br/>av_latent · LATENT<br/>bit_depth · COMBO<br/>candidate_id · STRING<br/>另有 12 项"] -->|必填| N
    N -->|输出| Z["candidate_json_path · STRING<br/>candidate_video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `candidate_id` | `STRING` | 文本 |
| 必填 | `chain_id` | `STRING` | 接线输入 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `parent_candidate_id` | `STRING` | 接线输入 |
| 必填 | `parent_manifest_revision` | `INT` | 接线输入 |
| 必填 | `prompt` | `STRING` | 接线输入 |
| 必填 | `sampling_summary` | `STRING` | 文本 |
| 必填 | `save_context` | `BOOLEAN` | 接线输入 |
| 必填 | `seed` | `INT` | 接线输入 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 必填 | `timeline_start_seconds` | `FLOAT` | 接线输入 |
| 输出 1 | `candidate_json_path` | `STRING` | 文本 |
| 输出 2 | `candidate_video_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-116"></a>

### MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoPlannerT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)"]
    A["chain_id · STRING<br/>context_frames · COMBO<br/>is_final_segment · BOOLEAN<br/>minimum_render_frames · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["chain_id · STRING<br/>segment_index · INT<br/>length · INT<br/>context_frames · INT<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `is_final_segment` | `BOOLEAN` | 布尔值 |
| 必填 | `minimum_render_frames` | `INT` | 整数 |
| 必填 | `new_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `segment_index` | `INT` | 0 ～ 99999 |
| 必填 | `timeline_start_seconds` | `FLOAT` | -1.0 ～ 86400.0 |
| 输出 1 | `chain_id` | `STRING` | 文本 |
| 输出 2 | `segment_index` | `INT` | 整数 |
| 输出 3 | `length` | `INT` | 整数 |
| 输出 4 | `context_frames` | `INT` | 整数 |
| 输出 5 | `trim_start_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `final_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 7 | `timeline_start_seconds` | `FLOAT` | 浮点数 |
| 输出 8 | `timeline_end_seconds` | `FLOAT` | 浮点数 |
| 输出 9 | `save_context` | `BOOLEAN` | 布尔值 |
| 输出 10 | `report_json` | `STRING` | 文本 |

<a name="node-117"></a>

### MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)

工作流标识 `MiniMaxH3DualModelLongVideoEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_seam_policy · COMBO<br/>另有 49 项"] -->|必填| N
    B["color_match · BOOLEAN<br/>color_match_mode · COMBO<br/>drive_audio · AUDIO<br/>final_audio · AUDIO<br/>另有 14 项"] -->|可选| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_segments · INT<br/>另有 2 项"]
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
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `coarse_steps` | `COMBO` | 下拉选项 |
| 必填 | `context_audio` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `eav_end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `eav_g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `eav_max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `eav_mode` | `COMBO` | 下拉选项 |
| 必填 | `eav_start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `eav_tau` | `FLOAT` | -32.0 ～ 32.0 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `first_frame_reuse` | `COMBO` | 下拉选项 |
| 必填 | `first_shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `first_shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `low_height` | `INT` | 32 ～ 16384 |
| 必填 | `low_width` | `INT` | 32 ～ 16384 |
| 必填 | `minimum_free_vram_mib` | `INT` | 0 ～ 65536 |
| 必填 | `model_pass1` | `MODEL` | 扩散模型 |
| 必填 | `model_pass2` | `MODEL` | 扩散模型 |
| 必填 | `persistent_identity_interval` | `INT` | 1 ～ 32 |
| 必填 | `persistent_identity_strategy` | `COMBO` | 下拉选项 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `prompt_relay_mode` | `COMBO` | 下拉选项 |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `refine_steps` | `COMBO` | 下拉选项 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `second_audio_source` | `COMBO` | 下拉选项 |
| 必填 | `second_audio_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `second_shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `second_shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `upscaler_model` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `color_match` | `BOOLEAN` | 布尔值 |
| 可选 | `color_match_mode` | `COMBO` | 下拉选项 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `low_context_source` | `COMBO` | 下拉选项 |
| 可选 | `persistent_identity_image` | `IMAGE` | 图像批次 |
| 可选 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 可选 | `semantic_bridge_pass1` | `T8_SEMANTIC_BRIDGE` | — |
| 可选 | `semantic_bridge_pass2` | `T8_SEMANTIC_BRIDGE` | — |
| 可选 | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| 可选 | `video_context_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_segments` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-118"></a>

### MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)

工作流标识 `MiniMaxH3DanceMotionSourceEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)"]
    A["source_fps_denominator · INT<br/>source_fps_numerator · INT<br/>source_frames · IMAGE<br/>source_start_seconds · FLOAT"] -->|必填| N
    B["source_audio · AUDIO<br/>source_fps · FLOAT"] -->|可选| N
    N -->|输出| Z["source_motion · H3_T8_DANCE_MOTION<br/>report_json · STRING<br/>aligned_original_audio · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source_fps_denominator` | `INT` | 1 ～ 10000 |
| 必填 | `source_fps_numerator` | `INT` | 1 ～ 240000 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `source_start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 可选 | `source_audio` | `AUDIO` | 音频 |
| 可选 | `source_fps` | `FLOAT` | 接线输入 |
| 输出 1 | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |
| 输出 3 | `aligned_original_audio` | `AUDIO` | 音频 |

<a name="node-119"></a>

### MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LocalMVInNodeRendererT8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)"]
    A["audio_vae · VAE<br/>base_seed · INT<br/>bit_depth · COMBO<br/>chain_id · STRING<br/>另有 17 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_scenes · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `full_song` | `AUDIO` | 音频 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `mv_prompt_plan` | `H3_T8_MV_PROMPT_PLAN` | — |
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_scenes` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-120"></a>

### MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LocalMVVocalLockRendererV2T8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)"]
    A["audio_vae · VAE<br/>base_seed · INT<br/>bit_depth · COMBO<br/>chain_id · STRING<br/>另有 18 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_scenes · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `full_song` | `AUDIO` | 音频 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `vocal_lock_audio` | `AUDIO` | 音频 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_scenes` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
