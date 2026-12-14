# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)](#node-81) | `MiniMaxH3TwoPassAudioAuditT8Advanced` | 5 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)](#node-82) | `MiniMaxH3TwoPassLatentReconcileT8Advanced` | 4 / 2 | `LATENT` · `CONDITIONING` · `STRING` |
| [MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)](#node-83) | `MiniMaxH3TwoPassSigmaPlanT8Advanced` | 4 / 0 | `SIGMAS` · `STRING` |
| [MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)](#node-84) | `MiniMaxH3LongVideoColorMatchT8Advanced` | 11 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)](#node-85) | `MiniMaxH3LongVideoSeamDriftT8Advanced` | 12 / 1 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)](#node-86) | `MiniMaxH3LongVideoSamplingPlanT8Advanced` | 4 / 0 | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` · `STRING` |
| [MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)](#node-87) | `MiniMaxH3LongVideoVoiceContextT8Advanced` | 9 / 0 | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)](#node-88) | `MiniMaxH3LongVideoVoiceReviewGateT8Advanced` | 2 / 0 | `STRING` · `BOOLEAN` |
| [FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)](#node-89) | `MiniMaxH3FastH3V2DualModelLongVideoEXPT8` | 48 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)](#node-90) | `MiniMaxH3LongVideoAcceptedContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` … |

<a name="node-81"></a>

### MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)

工作流标识 `MiniMaxH3TwoPassAudioAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)"]
    A["expected_audio_strength · FLOAT<br/>fail_on_locked_mismatch · BOOLEAN<br/>locked_atol · FLOAT<br/>second_pass_input · LATENT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["verified_av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `expected_audio_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fail_on_locked_mismatch` | `BOOLEAN` | 布尔值 |
| 必填 | `locked_atol` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `second_pass_input` | `LATENT` | 潜空间样本 |
| 必填 | `second_pass_output` | `LATENT` | 潜空间样本 |
| 输出 1 | `verified_av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-82"></a>

### MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)

工作流标识 `MiniMaxH3TwoPassLatentReconcileT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)"]
    A["audio_policy · COMBO<br/>highres_template · LATENT<br/>learned_latent · LATENT<br/>positive · CONDITIONING"] -->|必填| N
    B["second_pass_audio_source · COMBO<br/>second_pass_audio_strength · FLOAT"] -->|可选| N
    N -->|输出| Z["av_latent · LATENT<br/>positive · CONDITIONING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_policy` | `COMBO` | 下拉选项 |
| 必填 | `highres_template` | `LATENT` | 潜空间样本 |
| 必填 | `learned_latent` | `LATENT` | 潜空间样本 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `second_pass_audio_source` | `COMBO` | 下拉选项 |
| 可选 | `second_pass_audio_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-83"></a>

### MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)

工作流标识 `MiniMaxH3TwoPassSigmaPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)"]
    A["coarse_steps · INT<br/>model · MODEL<br/>refine_steps · INT<br/>restart_base_noise · FLOAT"] -->|必填| N
    N -->|输出| Z["coarse_sigmas · SIGMAS<br/>refine_sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coarse_steps` | `INT` | 1 ～ 1000 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `refine_steps` | `INT` | 1 ～ 1000 |
| 必填 | `restart_base_noise` | `FLOAT` | 0.01 ～ 0.99 |
| 输出 1 | `coarse_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `refine_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-84"></a>

### MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoColorMatchT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)"]
    A["chain_id · STRING<br/>context · H3_T8_CONTEXT<br/>enabled · BOOLEAN<br/>frames · IMAGE<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 接线输入 |
| 必填 | `context` | `H3_T8_CONTEXT` | — |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `maximum_offset` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `minimum_jump` | `FLOAT` | 0.0 ～ 0.1 |
| 必填 | `reference_frames` | `INT` | 1 ～ 24 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `transition_frames` | `INT` | 1 ～ 240 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-85"></a>

### MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoSeamDriftT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)"]
    A["analysis_window_frames · INT<br/>boundary_frames_json · STRING<br/>color_contract · COMBO<br/>frames · IMAGE<br/>另有 8 项"] -->|必填| N
    B["person_roi · MASK"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_window_frames` | `INT` | 1 ～ 24 |
| 必填 | `boundary_frames_json` | `STRING` | 文本 |
| 必填 | `color_contract` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `maximum_frame_change` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `maximum_gain` | `FLOAT` | 1.0 ～ 1.5 |
| 必填 | `maximum_offset` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `maximum_texture_ratio_deviation` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_drift` | `FLOAT` | 0.0 ～ 0.25 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `transition_frames` | `INT` | 1 ～ 240 |
| 可选 | `person_roi` | `MASK` | 遮罩 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-86"></a>

### MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoSamplingPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)"]
    A["extra_tail_steps · INT<br/>manual_sigmas · STRING<br/>mode · COMBO<br/>tail_spacing · COMBO"] -->|必填| N
    N -->|输出| Z["sampling_plan · H3_T8_LONG_VIDEO_SAMPLING_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `extra_tail_steps` | `INT` | 0 ～ 8 |
| 必填 | `manual_sigmas` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `tail_spacing` | `COMBO` | 下拉选项 |
| 输出 1 | `sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-87"></a>

### MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoVoiceContextT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)"]
    A["chain_id · STRING<br/>context_frames · COMBO<br/>cross_boundary_policy · COMBO<br/>dialogue_timeline_json · STRING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["voice_context_plan · H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN<br/>segment_prompts_json · STRING<br/>audio_pin_frames_json · STRING<br/>ready · BOOLEAN<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `cross_boundary_policy` | `COMBO` | 下拉选项 |
| 必填 | `dialogue_timeline_json` | `STRING` | 文本 |
| 必填 | `first_shot_review_required` | `BOOLEAN` | 布尔值 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `voice_bindings_json` | `STRING` | 文本 |
| 输出 1 | `voice_context_plan` | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` | — |
| 输出 2 | `segment_prompts_json` | `STRING` | 文本 |
| 输出 3 | `audio_pin_frames_json` | `STRING` | 文本 |
| 输出 4 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 5 | `first_shot_review_required` | `BOOLEAN` | 布尔值 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-88"></a>

### MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoVoiceReviewGateT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)"]
    A["first_shot_approved · BOOLEAN<br/>voice_context_plan · H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN"] -->|必填| N
    N -->|输出| Z["segment_prompts_json · STRING<br/>audio_pin_frames_json · STRING<br/>released · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `first_shot_approved` | `BOOLEAN` | 布尔值 |
| 必填 | `voice_context_plan` | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` | — |
| 输出 1 | `segment_prompts_json` | `STRING` | 文本 |
| 输出 2 | `audio_pin_frames_json` | `STRING` | 文本 |
| 输出 3 | `released` | `BOOLEAN` | 布尔值 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-89"></a>

### FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)

工作流标识 `MiniMaxH3FastH3V2DualModelLongVideoEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_seam_policy · COMBO<br/>另有 44 项"] -->|必填| N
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
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `low_height` | `INT` | 32 ～ 16384 |
| 必填 | `low_width` | `INT` | 32 ～ 16384 |
| 必填 | `minimum_free_vram_mib` | `INT` | 0 ～ 65536 |
| 必填 | `model_pass1` | `MODEL` | 扩散模型 |
| 必填 | `model_pass2` | `MODEL` | 扩散模型 |
| 必填 | `persistent_identity_interval` | `INT` | 1 ～ 32 |
| 必填 | `persistent_identity_strategy` | `COMBO` | 下拉选项 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `prompt_relay_mode` | `COMBO` | 下拉选项 |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `second_audio_source` | `COMBO` | 下拉选项 |
| 必填 | `second_audio_strength` | `FLOAT` | 0.0 ～ 1.0 |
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

<a name="node-90"></a>

### MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoAcceptedContextLoadT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)"]
    A["chain_id · STRING<br/>segment_index · INT"] -->|必填| N
    N -->|输出| Z["context · H3_T8_CONTEXT<br/>has_context · BOOLEAN<br/>accepted_candidate_id · STRING<br/>manifest_revision · INT<br/>另有 1 项"]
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
| 输出 3 | `accepted_candidate_id` | `STRING` | 文本 |
| 输出 4 | `manifest_revision` | `INT` | 整数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
