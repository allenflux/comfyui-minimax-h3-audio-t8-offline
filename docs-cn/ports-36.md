# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-35.md)　·　[下一页](ports-37.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [H3 Video Outpaint · Plan (EXP)](#node-351) | `MiniMaxH3VideoOutpaintPlanT8` | 11 / 0 | `T8_H3_OUTPAINT_PLAN` · `STRING` |
| [H3 Video Outpaint · Prepare (EXP)](#node-352) | `MiniMaxH3VideoOutpaintPrepareT8` | 9 / 1 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · Serial Sample (EXP)](#node-353) | `MiniMaxH3VideoOutpaintSampleT8` | 5 / 1 | `T8_H3_OUTPAINT_SAMPLED` · `STRING` |
| [H3 Video Outpaint · 保存所选扩画 (EXP)](#node-354) | `MiniMaxH3VideoOutpaintComposeCandidateT8` | 3 / 0 | `VIDEO` · `STRING` |
| [H3 Video Outpaint · 准备区域引导缓存 (EXP)](#node-355) | `MiniMaxH3VideoOutpaintPrepareGuidedT8` | 10 / 1 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 区域引导模型 (EXP)](#node-356) | `MiniMaxH3VideoOutpaintRegionalModelT8` | 3 / 0 | `MODEL` · `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 区域提示/人物保护计划 (EXP)](#node-357) | `MiniMaxH3VideoOutpaintGuidanceT8` | 3 / 0 | `T8_H3_OUTPAINT_GUIDANCE` · `STRING` |
| [H3 Video Outpaint · 恢复已确认候选 (EXP)](#node-358) | `MiniMaxH3VideoOutpaintLoadSelectionT8` | 3 / 0 | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 扩画范围预览 (EXP)](#node-359) | `MiniMaxH3VideoOutpaintGeometryPreviewT8` | 3 / 0 | `T8_H3_OUTPAINT_PLAN` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 接续所选候选 (EXP)](#node-360) | `MiniMaxH3VideoOutpaintContinueCandidateT8` | 2 / 0 | `T8_H3_OUTPAINT_SELECTED_SAMPLED` · `STRING` |

<a name="node-351"></a>

### H3 Video Outpaint · Plan (EXP)

工作流标识 `MiniMaxH3VideoOutpaintPlanT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · Plan (EXP)"]
    A["anchor_x · FLOAT<br/>anchor_y · FLOAT<br/>aspect · COMBO<br/>bottom · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["plan · T8_H3_OUTPAINT_PLAN<br/>plan_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_x` | `FLOAT` | 0 ～ 1 |
| 必填 | `anchor_y` | `FLOAT` | 0 ～ 1 |
| 必填 | `aspect` | `COMBO` | 下拉选项 |
| 必填 | `bottom` | `INT` | 0 ～ 32768 |
| 必填 | `cut_frames_json` | `STRING` | 文本 |
| 必填 | `generation_megapixels` | `FLOAT` | 0.01 ～ 64 |
| 必填 | `left` | `INT` | 0 ～ 32768 |
| 必填 | `right` | `INT` | 0 ～ 32768 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `top` | `INT` | 0 ～ 32768 |
| 必填 | `window_frames` | `COMBO` | 下拉选项 |
| 输出 1 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 输出 2 | `plan_report` | `STRING` | 文本 |

<a name="node-352"></a>

### H3 Video Outpaint · Prepare (EXP)

工作流标识 `MiniMaxH3VideoOutpaintPrepareT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · Prepare (EXP)"]
    A["audio_block_tokens · INT<br/>audio_track · INT<br/>clip · CLIP<br/>plan · T8_H3_OUTPAINT_PLAN<br/>另有 5 项"] -->|必填| N
    B["audio_vae · VAE"] -->|可选| N
    N -->|输出| Z["prepared · T8_H3_OUTPAINT_PREPARED<br/>preparation_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_block_tokens` | `INT` | 1 ～ 128 |
| 必填 | `audio_track` | `INT` | 0 ～ 1000 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `resume_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `run_name` | `STRING` | 文本 |
| 必填 | `shot_prompts_json` | `STRING` | 文本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 输出 2 | `preparation_report` | `STRING` | 文本 |

<a name="node-353"></a>

### H3 Video Outpaint · Serial Sample (EXP)

工作流标识 `MiniMaxH3VideoOutpaintSampleT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · Serial Sample (EXP)"]
    A["model · MODEL<br/>prepared · T8_H3_OUTPAINT_PREPARED<br/>resume · BOOLEAN<br/>seed · INT<br/>另有 1 项"] -->|必填| N
    B["noise_algorithm · COMBO"] -->|可选| N
    N -->|输出| Z["sampled · T8_H3_OUTPAINT_SAMPLED<br/>sampling_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 必填 | `resume` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 可选 | `noise_algorithm` | `COMBO` | 下拉选项 |
| 输出 1 | `sampled` | `T8_H3_OUTPAINT_SAMPLED` | — |
| 输出 2 | `sampling_report` | `STRING` | 文本 |

<a name="node-354"></a>

### H3 Video Outpaint · 保存所选扩画 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintComposeCandidateT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 保存所选扩画 (EXP)"]
    A["output_name · STRING<br/>sampled · T8_H3_OUTPAINT_SELECTED_SAMPLED<br/>video_vae · VAE"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>delivery_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `output_name` | `STRING` | 文本 |
| 必填 | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `delivery_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-355"></a>

### H3 Video Outpaint · 准备区域引导缓存 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintPrepareGuidedT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 准备区域引导缓存 (EXP)"]
    A["audio_block_tokens · INT<br/>audio_track · INT<br/>clip · CLIP<br/>guidance · T8_H3_OUTPAINT_GUIDANCE<br/>另有 6 项"] -->|必填| N
    B["audio_vae · VAE"] -->|可选| N
    N -->|输出| Z["prepared · T8_H3_OUTPAINT_PREPARED<br/>preparation_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_block_tokens` | `INT` | 1 ～ 128 |
| 必填 | `audio_track` | `INT` | 0 ～ 1000 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `guidance` | `T8_H3_OUTPAINT_GUIDANCE` | — |
| 必填 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `resume_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `run_name` | `STRING` | 文本 |
| 必填 | `shot_prompts_json` | `STRING` | 文本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 输出 2 | `preparation_report` | `STRING` | 文本 |

<a name="node-356"></a>

### H3 Video Outpaint · 区域引导模型 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintRegionalModelT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 区域引导模型 (EXP)"]
    A["model · MODEL<br/>prepared · T8_H3_OUTPAINT_PREPARED<br/>query_chunk_rows · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>prepared · T8_H3_OUTPAINT_PREPARED<br/>regional_model_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 输出 3 | `regional_model_report` | `STRING` | 文本 |

<a name="node-357"></a>

### H3 Video Outpaint · 区域提示/人物保护计划 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintGuidanceT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 区域提示/人物保护计划 (EXP)"]
    A["person_boxes_json · STRING<br/>plan · T8_H3_OUTPAINT_PLAN<br/>regions_json · STRING"] -->|必填| N
    N -->|输出| Z["guidance · T8_H3_OUTPAINT_GUIDANCE<br/>guidance_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `person_boxes_json` | `STRING` | 文本 |
| 必填 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 必填 | `regions_json` | `STRING` | 文本 |
| 输出 1 | `guidance` | `T8_H3_OUTPAINT_GUIDANCE` | — |
| 输出 2 | `guidance_report` | `STRING` | 文本 |

<a name="node-358"></a>

### H3 Video Outpaint · 恢复已确认候选 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintLoadSelectionT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 恢复已确认候选 (EXP)"]
    A["candidate_name · STRING<br/>prepared · T8_H3_OUTPAINT_PREPARED<br/>selection_id · STRING"] -->|必填| N
    N -->|输出| Z["selected · T8_H3_OUTPAINT_SELECTED_CANDIDATE<br/>first_frame · IMAGE<br/>selection_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_name` | `STRING` | 文本 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 必填 | `selection_id` | `STRING` | 文本 |
| 输出 1 | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| 输出 2 | `first_frame` | `IMAGE` | 图像批次 |
| 输出 3 | `selection_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-359"></a>

### H3 Video Outpaint · 扩画范围预览 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintGeometryPreviewT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 扩画范围预览 (EXP)"]
    A["frame_index · INT<br/>plan · T8_H3_OUTPAINT_PLAN<br/>preview_max_edge · INT"] -->|必填| N
    N -->|输出| Z["plan · T8_H3_OUTPAINT_PLAN<br/>geometry_preview · IMAGE<br/>preview_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_index` | `INT` | 整数 |
| 必填 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 必填 | `preview_max_edge` | `INT` | 64 ～ 1536 |
| 输出 1 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 输出 2 | `geometry_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `preview_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-360"></a>

### H3 Video Outpaint · 接续所选候选 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintContinueCandidateT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · 接续所选候选 (EXP)"]
    A["model · MODEL<br/>selected · T8_H3_OUTPAINT_SELECTED_CANDIDATE"] -->|必填| N
    N -->|输出| Z["sampled · T8_H3_OUTPAINT_SELECTED_SAMPLED<br/>sampling_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| 输出 1 | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| 输出 2 | `sampling_report` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-35.md)　·　[下一页](ports-37.md)
