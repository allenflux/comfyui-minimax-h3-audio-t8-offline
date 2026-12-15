# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-35.md) · [Next](ports-37.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3VideoOutpaintPlanT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · Plan (EXP) · wiring diagram](../docs-cn/art/node-351.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_x` | `FLOAT` | 0 to 1 |
| Required | `anchor_y` | `FLOAT` | 0 to 1 |
| Required | `aspect` | `COMBO` | Dropdown |
| Required | `bottom` | `INT` | 0 to 32768 |
| Required | `cut_frames_json` | `STRING` | Text |
| Required | `generation_megapixels` | `FLOAT` | 0.01 to 64 |
| Required | `left` | `INT` | 0 to 32768 |
| Required | `right` | `INT` | 0 to 32768 |
| Required | `source_video` | `VIDEO` | Video |
| Required | `top` | `INT` | 0 to 32768 |
| Required | `window_frames` | `COMBO` | Dropdown |
| Output 1 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Output 2 | `plan_report` | `STRING` | Text |

<a name="node-352"></a>

### H3 Video Outpaint · Prepare (EXP)

Workflow ID `MiniMaxH3VideoOutpaintPrepareT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · Prepare (EXP) · wiring diagram](../docs-cn/art/node-352.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_block_tokens` | `INT` | 1 to 128 |
| Required | `audio_track` | `INT` | 0 to 1000 |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Required | `prompt` | `STRING` | Text |
| Required | `resume_audio` | `BOOLEAN` | Boolean |
| Required | `run_name` | `STRING` | Text |
| Required | `shot_prompts_json` | `STRING` | Text |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `audio_vae` | `VAE` | VAE |
| Output 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Output 2 | `preparation_report` | `STRING` | Text |

<a name="node-353"></a>

### H3 Video Outpaint · Serial Sample (EXP)

Workflow ID `MiniMaxH3VideoOutpaintSampleT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · Serial Sample (EXP) · wiring diagram](../docs-cn/art/node-353.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Required | `resume` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 100 |
| Optional | `noise_algorithm` | `COMBO` | Dropdown |
| Output 1 | `sampled` | `T8_H3_OUTPAINT_SAMPLED` | — |
| Output 2 | `sampling_report` | `STRING` | Text |

<a name="node-354"></a>

### H3 Video Outpaint · 保存所选扩画 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintComposeCandidateT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 保存所选扩画 (EXP) · wiring diagram](../docs-cn/art/node-354.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `output_name` | `STRING` | Text |
| Required | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `delivery_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-355"></a>

### H3 Video Outpaint · 准备区域引导缓存 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintPrepareGuidedT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 准备区域引导缓存 (EXP) · wiring diagram](../docs-cn/art/node-355.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_block_tokens` | `INT` | 1 to 128 |
| Required | `audio_track` | `INT` | 0 to 1000 |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `guidance` | `T8_H3_OUTPAINT_GUIDANCE` | — |
| Required | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Required | `prompt` | `STRING` | Text |
| Required | `resume_audio` | `BOOLEAN` | Boolean |
| Required | `run_name` | `STRING` | Text |
| Required | `shot_prompts_json` | `STRING` | Text |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `audio_vae` | `VAE` | VAE |
| Output 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Output 2 | `preparation_report` | `STRING` | Text |

<a name="node-356"></a>

### H3 Video Outpaint · 区域引导模型 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintRegionalModelT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 区域引导模型 (EXP) · wiring diagram](../docs-cn/art/node-356.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Output 3 | `regional_model_report` | `STRING` | Text |

<a name="node-357"></a>

### H3 Video Outpaint · 区域提示/人物保护计划 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintGuidanceT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 区域提示/人物保护计划 (EXP) · wiring diagram](../docs-cn/art/node-357.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `person_boxes_json` | `STRING` | Text |
| Required | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Required | `regions_json` | `STRING` | Text |
| Output 1 | `guidance` | `T8_H3_OUTPAINT_GUIDANCE` | — |
| Output 2 | `guidance_report` | `STRING` | Text |

<a name="node-358"></a>

### H3 Video Outpaint · 恢复已确认候选 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintLoadSelectionT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 恢复已确认候选 (EXP) · wiring diagram](../docs-cn/art/node-358.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_name` | `STRING` | Text |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Required | `selection_id` | `STRING` | Text |
| Output 1 | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| Output 2 | `first_frame` | `IMAGE` | Image batch |
| Output 3 | `selection_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-359"></a>

### H3 Video Outpaint · 扩画范围预览 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintGeometryPreviewT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 扩画范围预览 (EXP) · wiring diagram](../docs-cn/art/node-359.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_index` | `INT` | Integer |
| Required | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Required | `preview_max_edge` | `INT` | 64 to 1536 |
| Output 1 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Output 2 | `geometry_preview` | `IMAGE` | Image batch |
| Output 3 | `preview_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-360"></a>

### H3 Video Outpaint · 接续所选候选 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintContinueCandidateT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 接续所选候选 (EXP) · wiring diagram](../docs-cn/art/node-360.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| Output 1 | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| Output 2 | `sampling_report` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-35.md) · [Next](ports-37.md)
