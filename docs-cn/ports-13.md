# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)](#node-121) | `MiniMaxH3LocalMVVocalLockVisualRendererV3T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)](#node-122) | `MiniMaxH3MVRef2VAPromptCompilerT8Advanced` | 7 / 0 | `H3_T8_MV_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)](#node-123) | `MiniMaxH3MVVocalLockPromptCompilerV2T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)](#node-124) | `MiniMaxH3MVVocalLockScenePlannerV2T8Advanced` | 8 / 0 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)](#node-125) | `MiniMaxH3MVVocalLockVisualDirectorV3T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)](#node-126) | `MiniMaxH3MVVocalScenePlannerT8Advanced` | 7 / 1 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |
| [Meridian 1 · 模型与资源（INT8/T8）](#node-127) | `MiniMaxH3MeridianConfigEXPT8` | 7 / 2 | `T8_MERIDIAN_RUNTIME` · `STRING` |
| [Meridian 2 · 素材窗口与几何（T8）](#node-128) | `MiniMaxH3MeridianMaterialEXPT8` | 3 / 2 | `T8_MERIDIAN_MATERIAL` · `IMAGE` · `STRING` |
| [Meridian 3 · 运镜／时间编辑器（T8）](#node-129) | `MiniMaxH3MeridianCameraEXPT8` | 5 / 0 | `T8_MERIDIAN_PREPARED` · `STRING` · `IMAGE` |
| [Meridian 4 · 原生3前向生成（T8）](#node-130) | `MiniMaxH3MeridianGenerateEXPT8` | 4 / 0 | `VIDEO` · `STRING` |

<a name="node-121"></a>

### MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LocalMVVocalLockVisualRendererV3T8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)"]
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

<a name="node-122"></a>

### MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)

工作流标识 `MiniMaxH3MVRef2VAPromptCompilerT8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)"]
    A["camera_pattern · STRING<br/>exact_lyrics_json · STRING<br/>global_creative_prompt · STRING<br/>non_vocal_action · STRING<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["mv_prompt_plan · H3_T8_MV_PROMPT_PLAN<br/>segment_prompts_json · STRING<br/>prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS<br/>prompt_preview · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_pattern` | `STRING` | 文本 |
| 必填 | `exact_lyrics_json` | `STRING` | 文本 |
| 必填 | `global_creative_prompt` | `STRING` | 文本 |
| 必填 | `non_vocal_action` | `STRING` | 文本 |
| 必填 | `performer_description` | `STRING` | 文本 |
| 必填 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| 必填 | `visual_style` | `STRING` | 文本 |
| 输出 1 | `mv_prompt_plan` | `H3_T8_MV_PROMPT_PLAN` | — |
| 输出 2 | `segment_prompts_json` | `STRING` | 文本 |
| 输出 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 4 | `prompt_preview` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-123"></a>

### MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)

工作流标识 `MiniMaxH3MVVocalLockPromptCompilerV2T8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)"]
    A["camera_pattern · STRING<br/>exact_vocal_text_json · STRING<br/>global_creative_prompt · STRING<br/>non_vocal_action · STRING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["mv_vocal_lock_prompt_plan · H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN<br/>segment_prompts_json · STRING<br/>prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS<br/>prompt_preview · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_pattern` | `STRING` | 文本 |
| 必填 | `exact_vocal_text_json` | `STRING` | 文本 |
| 必填 | `global_creative_prompt` | `STRING` | 文本 |
| 必填 | `non_vocal_action` | `STRING` | 文本 |
| 必填 | `performer_description` | `STRING` | 文本 |
| 必填 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| 必填 | `visual_style` | `STRING` | 文本 |
| 必填 | `vocal_content_type` | `COMBO` | 下拉选项 |
| 必填 | `vocal_language` | `STRING` | 文本 |
| 输出 1 | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| 输出 2 | `segment_prompts_json` | `STRING` | 文本 |
| 输出 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 4 | `prompt_preview` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-124"></a>

### MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)

工作流标识 `MiniMaxH3MVVocalLockScenePlannerV2T8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)"]
    A["analysis_hop_ms · INT<br/>full_song · AUDIO<br/>manual_boundaries_json · STRING<br/>max_scene_seconds · FLOAT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["scene_plan · H3_T8_MV_SCENE_PLAN<br/>scene_count · INT<br/>duration_seconds · FLOAT<br/>timeline_json · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_hop_ms` | `INT` | 20 ～ 500 |
| 必填 | `full_song` | `AUDIO` | 音频 |
| 必填 | `manual_boundaries_json` | `STRING` | 文本 |
| 必填 | `max_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `min_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `target_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `vocal_active_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `vocal_lock_audio` | `AUDIO` | 音频 |
| 输出 1 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| 输出 2 | `scene_count` | `INT` | 整数 |
| 输出 3 | `duration_seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `timeline_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-125"></a>

### MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)

工作流标识 `MiniMaxH3MVVocalLockVisualDirectorV3T8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)"]
    A["exact_vocal_text_json · STRING<br/>global_creative_prompt · STRING<br/>non_vocal_action · STRING<br/>performer_description · STRING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["mv_vocal_lock_prompt_plan · H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN<br/>segment_prompts_json · STRING<br/>prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS<br/>prompt_preview · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `exact_vocal_text_json` | `STRING` | 文本 |
| 必填 | `global_creative_prompt` | `STRING` | 文本 |
| 必填 | `non_vocal_action` | `STRING` | 文本 |
| 必填 | `performer_description` | `STRING` | 文本 |
| 必填 | `scene_directions_json` | `STRING` | 文本 |
| 必填 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| 必填 | `visual_style` | `STRING` | 文本 |
| 必填 | `vocal_content_type` | `COMBO` | 下拉选项 |
| 必填 | `vocal_language` | `STRING` | 文本 |
| 输出 1 | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| 输出 2 | `segment_prompts_json` | `STRING` | 文本 |
| 输出 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 4 | `prompt_preview` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-126"></a>

### MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)

工作流标识 `MiniMaxH3MVVocalScenePlannerT8Advanced`　·　菜单 `T8/MiniMax H3/MV & Lip Sync/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)"]
    A["analysis_hop_ms · INT<br/>full_song · AUDIO<br/>manual_boundaries_json · STRING<br/>max_scene_seconds · FLOAT<br/>另有 3 项"] -->|必填| N
    B["vocal_stem · AUDIO"] -->|可选| N
    N -->|输出| Z["scene_plan · H3_T8_MV_SCENE_PLAN<br/>scene_count · INT<br/>duration_seconds · FLOAT<br/>timeline_json · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_hop_ms` | `INT` | 20 ～ 500 |
| 必填 | `full_song` | `AUDIO` | 音频 |
| 必填 | `manual_boundaries_json` | `STRING` | 文本 |
| 必填 | `max_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `min_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `target_scene_seconds` | `FLOAT` | 浮点数 |
| 必填 | `vocal_policy` | `COMBO` | 下拉选项 |
| 可选 | `vocal_stem` | `AUDIO` | 音频 |
| 输出 1 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| 输出 2 | `scene_count` | `INT` | 整数 |
| 输出 3 | `duration_seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `timeline_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-127"></a>

### Meridian 1 · 模型与资源（INT8/T8）

工作流标识 `MiniMaxH3MeridianConfigEXPT8`　·　菜单 `T8/MiniMax H3/Meridian (EXP)`

```mermaid
flowchart LR
    N["Meridian 1 · 模型与资源 INT8/T8"]
    A["cache_directory · STRING<br/>cache_gib · FLOAT<br/>model_path · STRING<br/>omega_checkpoint · STRING<br/>另有 3 项"] -->|必填| N
    B["model · MODEL<br/>video_vae · VAE"] -->|可选| N
    N -->|输出| Z["runtime · T8_MERIDIAN_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cache_directory` | `STRING` | 文本 |
| 必填 | `cache_gib` | `FLOAT` | 浮点数 |
| 必填 | `model_path` | `STRING` | 文本 |
| 必填 | `omega_checkpoint` | `STRING` | 文本 |
| 必填 | `omega_source_directory` | `STRING` | 文本 |
| 必填 | `source_directory` | `STRING` | 文本 |
| 必填 | `vae_path` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `runtime` | `T8_MERIDIAN_RUNTIME` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-128"></a>

### Meridian 2 · 素材窗口与几何（T8）

工作流标识 `MiniMaxH3MeridianMaterialEXPT8`　·　菜单 `T8/MiniMax H3/Meridian (EXP)`

```mermaid
flowchart LR
    N["Meridian 2 · 素材窗口与几何 T8"]
    A["runtime · T8_MERIDIAN_RUNTIME<br/>start_frame · INT<br/>window_frames · INT"] -->|必填| N
    B["image · IMAGE<br/>video · VIDEO"] -->|可选| N
    N -->|输出| Z["material · T8_MERIDIAN_MATERIAL<br/>source_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `runtime` | `T8_MERIDIAN_RUNTIME` | — |
| 必填 | `start_frame` | `INT` | 整数 |
| 必填 | `window_frames` | `INT` | 整数 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `video` | `VIDEO` | 视频 |
| 输出 1 | `material` | `T8_MERIDIAN_MATERIAL` | — |
| 输出 2 | `source_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-129"></a>

### Meridian 3 · 运镜／时间编辑器（T8）

工作流标识 `MiniMaxH3MeridianCameraEXPT8`　·　菜单 `T8/MiniMax H3/Meridian (EXP)`

```mermaid
flowchart LR
    N["Meridian 3 · 运镜 时间编辑器 T8"]
    A["camera_plan · STRING<br/>frames · INT<br/>material · T8_MERIDIAN_MATERIAL<br/>preset · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["prepared · T8_MERIDIAN_PREPARED<br/>canonical_plan · STRING<br/>warp_preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_plan` | `STRING` | 文本 |
| 必填 | `frames` | `INT` | 整数 |
| 必填 | `material` | `T8_MERIDIAN_MATERIAL` | — |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | 浮点数 |
| 输出 1 | `prepared` | `T8_MERIDIAN_PREPARED` | — |
| 输出 2 | `canonical_plan` | `STRING` | 文本 |
| 输出 3 | `warp_preview` | `IMAGE` | 图像批次 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-130"></a>

### Meridian 4 · 原生3前向生成（T8）

工作流标识 `MiniMaxH3MeridianGenerateEXPT8`　·　菜单 `T8/MiniMax H3/Meridian (EXP)`

```mermaid
flowchart LR
    N["Meridian 4 · 原生3前向生成 T8"]
    A["audio_mode · COMBO<br/>output_directory · STRING<br/>prepared · T8_MERIDIAN_PREPARED<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `prepared` | `T8_MERIDIAN_PREPARED` | — |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
