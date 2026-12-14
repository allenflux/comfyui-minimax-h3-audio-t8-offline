# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-33.md)　·　[下一页](ports-35.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Selective Repair Compose / 修复合成 (Advanced)](#node-331) | `MiniMaxH3SelectiveRepairComposeT8Advanced` | 8 / 0 | `STRING` |
| [MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced)](#node-332) | `MiniMaxH3SelectiveRepairStageT8Advanced` | 2 / 0 | `H3_T8_REPAIR_STAGED` · `STRING` |
| [MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced)](#node-333) | `MiniMaxH3SelectiveSegmentRepairT8Advanced` | 10 / 0 | `H3_T8_REPAIR_PLAN` · `STRING` |
| [MiniMax H3 Sound Canvas / 声音画布 (Advanced)](#node-334) | `MiniMaxH3SoundCanvasT8Advanced` | 4 / 0 | `H3_T8_SOUND_CANVAS` · `STRING` |
| [MiniMax H3 Studio Shot Select / 镜头选择 (Advanced)](#node-335) | `MiniMaxH3StudioShotSelectT8Advanced` | 2 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` |
| [MiniMax H3 Studio Timeline / 创作时间轴 (Advanced)](#node-336) | `MiniMaxH3StudioTimelineT8Advanced` | 9 / 2 | `H3_T8_STUDIO_TIMELINE` · `STRING` |
| [MiniMax H3 Unified Cast / 统一角色表 (Advanced)](#node-337) | `MiniMaxH3UnifiedCastT8Advanced` | 2 / 0 | `H3_T8_UNIFIED_CAST` · `STRING` |
| [T8 Context IR Prompt Compiler / IR提示词编译 (Advanced)](#node-338) | `MiniMaxH3ContextIRPromptCompilerT8Advanced` | 6 / 5 | `H3_T8_PROMPT_PACKET` · `STRING` |
| [T8 Context IR Provider / 参考语义理解 (Advanced)](#node-339) | `MiniMaxH3ContextIRProviderT8Advanced` | 12 / 3 | `H3_T8_CONTEXT_IR` · `STRING` |
| [T8 Video Prompt Compiler / 多后端提示词编译 (Advanced)](#node-340) | `MiniMaxH3PromptCompilerT8Advanced` | 5 / 6 | `H3_T8_PROMPT_PACKET` · `STRING` |

<a name="node-331"></a>

### MiniMax H3 Selective Repair Compose / 修复合成 (Advanced)

工作流标识 `MiniMaxH3SelectiveRepairComposeT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Selective Repair Compose / 修复合成 (Advanced)"]
    A["audio_seam_policy · COMBO<br/>bridge_ms · FLOAT<br/>chain_id · STRING<br/>compose_mode · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["output_video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `compose_mode` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `repair_manifest_path` | `STRING` | 接线输入 |
| 必填 | `require_final_segment` | `BOOLEAN` | 布尔值 |
| 输出 1 | `output_video_path` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-332"></a>

### MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced)

工作流标识 `MiniMaxH3SelectiveRepairStageT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced)"]
    A["candidate_json_path · STRING<br/>repair_execution · H3_T8_REPAIR_EXECUTION"] -->|必填| N
    N -->|输出| Z["staged_repair · H3_T8_REPAIR_STAGED<br/>candidate_video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_json_path` | `STRING` | 接线输入 |
| 必填 | `repair_execution` | `H3_T8_REPAIR_EXECUTION` | — |
| 输出 1 | `staged_repair` | `H3_T8_REPAIR_STAGED` | — |
| 输出 2 | `candidate_video_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-333"></a>

### MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced)

工作流标识 `MiniMaxH3SelectiveSegmentRepairT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced)"]
    A["context_after_frames · INT<br/>context_before_frames · INT<br/>manual_indices · STRING<br/>prompt_addendum · STRING<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["repair_plan · H3_T8_REPAIR_PLAN<br/>repair_plan_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `context_after_frames` | `INT` | 整数 |
| 必填 | `context_before_frames` | `INT` | 整数 |
| 必填 | `manual_indices` | `STRING` | 文本 |
| 必填 | `prompt_addendum` | `STRING` | 文本 |
| 必填 | `quality_report_json` | `STRING` | 文本 |
| 必填 | `repair_mode` | `COMBO` | 下拉选项 |
| 必填 | `seed_stride` | `INT` | 整数 |
| 必填 | `selection_policy` | `COMBO` | 下拉选项 |
| 必填 | `thresholds_json` | `STRING` | 文本 |
| 必填 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 输出 1 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| 输出 2 | `repair_plan_json` | `STRING` | 文本 |

<a name="node-334"></a>

### MiniMax H3 Sound Canvas / 声音画布 (Advanced)

工作流标识 `MiniMaxH3SoundCanvasT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Sound Canvas / 声音画布 (Advanced)"]
    A["allow_dialogue_overlap · BOOLEAN<br/>events_json · STRING<br/>no_unrequested_speech · BOOLEAN<br/>total_duration_seconds · FLOAT"] -->|必填| N
    N -->|输出| Z["sound_canvas · H3_T8_SOUND_CANVAS<br/>h3_audio_prompt · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_dialogue_overlap` | `BOOLEAN` | 布尔值 |
| 必填 | `events_json` | `STRING` | 文本 |
| 必填 | `no_unrequested_speech` | `BOOLEAN` | 布尔值 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 1 | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| 输出 2 | `h3_audio_prompt` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-335"></a>

### MiniMax H3 Studio Shot Select / 镜头选择 (Advanced)

工作流标识 `MiniMaxH3StudioShotSelectT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Studio Shot Select / 镜头选择 (Advanced)"]
    A["shot_index · INT<br/>timeline · H3_T8_STUDIO_TIMELINE"] -->|必填| N
    N -->|输出| Z["prompt_packet · H3_T8_PROMPT_PACKET<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>length · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shot_index` | `INT` | 0 ～ 100000 |
| 必填 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 输出 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `length` | `INT` | 整数 |
| 输出 5 | `seed` | `INT` | 整数 |
| 输出 6 | `shot_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-336"></a>

### MiniMax H3 Studio Timeline / 创作时间轴 (Advanced)

工作流标识 `MiniMaxH3StudioTimelineT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Studio Timeline / 创作时间轴 (Advanced)"]
    A["base_seed · INT<br/>default_aspect_ratio · STRING<br/>default_backend · COMBO<br/>default_duration_seconds · FLOAT<br/>另有 5 项"] -->|必填| N
    B["cast · H3_T8_UNIFIED_CAST<br/>sound_canvas · H3_T8_SOUND_CANVAS"] -->|可选| N
    N -->|输出| Z["timeline · H3_T8_STUDIO_TIMELINE<br/>timeline_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `default_aspect_ratio` | `STRING` | 文本 |
| 必填 | `default_backend` | `COMBO` | 下拉选项 |
| 必填 | `default_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `project_id` | `STRING` | 文本 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `shots_json` | `STRING` | 文本 |
| 必填 | `split_long_shots` | `BOOLEAN` | 布尔值 |
| 必填 | `strict_exact_dialogue` | `BOOLEAN` | 布尔值 |
| 可选 | `cast` | `H3_T8_UNIFIED_CAST` | — |
| 可选 | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| 输出 1 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 输出 2 | `timeline_json` | `STRING` | 文本 |

<a name="node-337"></a>

### MiniMax H3 Unified Cast / 统一角色表 (Advanced)

工作流标识 `MiniMaxH3UnifiedCastT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Unified Cast / 统一角色表 (Advanced)"]
    A["cast_json · STRING<br/>strict_identity · BOOLEAN"] -->|必填| N
    N -->|输出| Z["cast · H3_T8_UNIFIED_CAST<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cast_json` | `STRING` | 文本 |
| 必填 | `strict_identity` | `BOOLEAN` | 布尔值 |
| 输出 1 | `cast` | `H3_T8_UNIFIED_CAST` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-338"></a>

### T8 Context IR Prompt Compiler / IR提示词编译 (Advanced)

工作流标识 `MiniMaxH3ContextIRPromptCompilerT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["T8 Context IR Prompt Compiler / IR提示词编译 (Advanced)"]
    A["aspect_ratio · STRING<br/>backend · COMBO<br/>context_ir · H3_T8_CONTEXT_IR<br/>duration_seconds · FLOAT<br/>另有 2 项"] -->|必填| N
    B["cast · H3_T8_UNIFIED_CAST<br/>cast_ids · STRING<br/>dialogue · STRING<br/>negative_prompt · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["prompt_packet · H3_T8_PROMPT_PACKET<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>audio_prompt · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `aspect_ratio` | `STRING` | 文本 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `context_ir` | `H3_T8_CONTEXT_IR` | — |
| 必填 | `duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `strict_exact_dialogue` | `BOOLEAN` | 布尔值 |
| 可选 | `cast` | `H3_T8_UNIFIED_CAST` | — |
| 可选 | `cast_ids` | `STRING` | 文本 |
| 可选 | `dialogue` | `STRING` | 文本 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| 输出 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `audio_prompt` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-339"></a>

### T8 Context IR Provider / 参考语义理解 (Advanced)

工作流标识 `MiniMaxH3ContextIRProviderT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["T8 Context IR Provider / 参考语义理解 (Advanced)"]
    A["api_key_env · STRING<br/>confirm_external_upload · BOOLEAN<br/>creative_brief · STRING<br/>endpoint · STRING<br/>另有 8 项"] -->|必填| N
    B["audio_transcript · STRING<br/>exact_dialogue · STRING<br/>reference_images · IMAGE"] -->|可选| N
    N -->|输出| Z["context_ir · H3_T8_CONTEXT_IR<br/>context_ir_json · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key_env` | `STRING` | 文本 |
| 必填 | `confirm_external_upload` | `BOOLEAN` | 布尔值 |
| 必填 | `creative_brief` | `STRING` | 文本 |
| 必填 | `endpoint` | `STRING` | 文本 |
| 必填 | `jpeg_quality` | `INT` | 30 ～ 95 |
| 必填 | `local_context_ir_json` | `STRING` | 文本 |
| 必填 | `maximum_image_edge` | `INT` | 128 ～ 2048 |
| 必填 | `maximum_response_bytes` | `INT` | 4096 ～ 4194304 |
| 必填 | `maximum_visual_frames` | `INT` | 1 ～ 32 |
| 必填 | `provider_mode` | `COMBO` | 下拉选项 |
| 必填 | `provider_model` | `STRING` | 文本 |
| 必填 | `timeout_seconds` | `FLOAT` | 1.0 ～ 600.0 |
| 可选 | `audio_transcript` | `STRING` | 文本 |
| 可选 | `exact_dialogue` | `STRING` | 文本 |
| 可选 | `reference_images` | `IMAGE` | 图像批次 |
| 输出 1 | `context_ir` | `H3_T8_CONTEXT_IR` | — |
| 输出 2 | `context_ir_json` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-340"></a>

### T8 Video Prompt Compiler / 多后端提示词编译 (Advanced)

工作流标识 `MiniMaxH3PromptCompilerT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["T8 Video Prompt Compiler / 多后端提示词编译 (Advanced)"]
    A["aspect_ratio · STRING<br/>backend · COMBO<br/>duration_seconds · FLOAT<br/>prompt · STRING<br/>另有 1 项"] -->|必填| N
    B["cast · H3_T8_UNIFIED_CAST<br/>cast_ids · STRING<br/>creative_brief_json · STRING<br/>dialogue · STRING<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["prompt_packet · H3_T8_PROMPT_PACKET<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>audio_prompt · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `aspect_ratio` | `STRING` | 文本 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `strict_exact_dialogue` | `BOOLEAN` | 布尔值 |
| 可选 | `cast` | `H3_T8_UNIFIED_CAST` | — |
| 可选 | `cast_ids` | `STRING` | 文本 |
| 可选 | `creative_brief_json` | `STRING` | 文本 |
| 可选 | `dialogue` | `STRING` | 文本 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| 输出 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `audio_prompt` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-33.md)　·　[下一页](ports-35.md)
