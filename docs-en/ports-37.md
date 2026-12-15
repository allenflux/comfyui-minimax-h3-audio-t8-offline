# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-36.md) · [Next](ports-38.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 Video Outpaint · 模型组合审计 (EXP)](#node-361) | `MiniMaxH3VideoOutpaintCompatibilityAuditT8` | 1 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [H3 Video Outpaint · 生成首帧候选 (EXP)](#node-362) | `MiniMaxH3VideoOutpaintCandidateT8` | 8 / 2 | `T8_H3_OUTPAINT_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 确认所连候选 (EXP)](#node-363) | `MiniMaxH3VideoOutpaintSelectCandidateT8` | 2 / 0 | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` · `STRING` |
| [H3 Video Outpaint · 读取已准备缓存 (EXP)](#node-364) | `MiniMaxH3VideoOutpaintLoadPreparedT8` | 2 / 0 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 读取已存候选 (EXP)](#node-365) | `MiniMaxH3VideoOutpaintLoadCandidateT8` | 3 / 0 | `T8_H3_OUTPAINT_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 读取已完成选择 (EXP)](#node-366) | `MiniMaxH3VideoOutpaintLoadCompletedSelectionT8` | 3 / 0 | `T8_H3_OUTPAINT_SELECTED_SAMPLED` · `IMAGE` · `STRING` |
| [MiniMax H3-World Action Timeline / 动作时间线 (T8)](#node-367) | `MiniMaxH3WorldActionTimelineT8Advanced` | 2 / 0 | `T8_H3_WORLD_ACTION_PLAN` · `STRING` |
| [MiniMax H3-World I2VA 832×480×124 (T8)](#node-368) | `MiniMaxH3WorldI2VAConditioningT8Advanced` | 6 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3-World Model Composer / 模型组合 (T8)](#node-369) | `MiniMaxH3WorldModelComposerT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3-World Safe Video Save / 安全视频保存 (T8)](#node-370) | `MiniMaxH3WorldSafeVideoSaveT8Advanced` | 4 / 0 | `VIDEO` · `STRING` |

<a name="node-361"></a>

### H3 Video Outpaint · 模型组合审计 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintCompatibilityAuditT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 模型组合审计 (EXP) · wiring diagram](../docs-cn/art/node-361.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `ready` | `BOOLEAN` | Boolean |
| Output 3 | `compatibility_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-362"></a>

### H3 Video Outpaint · 生成首帧候选 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintCandidateT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 生成首帧候选 (EXP) · wiring diagram](../docs-cn/art/node-362.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_name` | `STRING` | Text |
| Required | `color_match` | `BOOLEAN` | Boolean |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Required | `resume` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 100 |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `geometry_align` | `BOOLEAN` | Boolean |
| Optional | `source_mode` | `COMBO` | Dropdown |
| Output 1 | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| Output 2 | `first_frame` | `IMAGE` | Image batch |
| Output 3 | `candidate_report` | `STRING` | Text |
| Output 4 | `candidate_id` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-363"></a>

### H3 Video Outpaint · 确认所连候选 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintSelectCandidateT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 确认所连候选 (EXP) · wiring diagram](../docs-cn/art/node-363.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| Required | `confirm_selection` | `BOOLEAN` | Boolean |
| Output 1 | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| Output 2 | `selection_report` | `STRING` | Text |
| Output 3 | `selection_id` | `STRING` | Text |

<a name="node-364"></a>

### H3 Video Outpaint · 读取已准备缓存 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintLoadPreparedT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已准备缓存 (EXP) · wiring diagram](../docs-cn/art/node-364.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| Required | `run_name` | `STRING` | Text |
| Output 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Output 2 | `reload_report` | `STRING` | Text |

<a name="node-365"></a>

### H3 Video Outpaint · 读取已存候选 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintLoadCandidateT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已存候选 (EXP) · wiring diagram](../docs-cn/art/node-365.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_id` | `STRING` | Text |
| Required | `candidate_name` | `STRING` | Text |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Output 1 | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| Output 2 | `first_frame` | `IMAGE` | Image batch |
| Output 3 | `preview_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-366"></a>

### H3 Video Outpaint · 读取已完成选择 (EXP)

Workflow ID `MiniMaxH3VideoOutpaintLoadCompletedSelectionT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已完成选择 (EXP) · wiring diagram](../docs-cn/art/node-366.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_name` | `STRING` | Text |
| Required | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| Required | `selection_id` | `STRING` | Text |
| Output 1 | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| Output 2 | `first_frame` | `IMAGE` | Image batch |
| Output 3 | `completed_report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-367"></a>

### MiniMax H3-World Action Timeline / 动作时间线 (T8)

Workflow ID `MiniMaxH3WorldActionTimelineT8Advanced` · Menu `T8/MiniMax H3/World`

![MiniMax H3-World Action Timeline / 动作时间线 (T8) · wiring diagram](../docs-cn/art/node-367.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action_preset` | `COMBO` | Dropdown |
| Required | `custom_timeline_json` | `STRING` | Text |
| Output 1 | `action_plan` | `T8_H3_WORLD_ACTION_PLAN` | — |
| Output 2 | `action_script_json` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-368"></a>

### MiniMax H3-World I2VA 832×480×124 (T8)

Workflow ID `MiniMaxH3WorldI2VAConditioningT8Advanced` · Menu `T8/MiniMax H3/World`

![MiniMax H3-World I2VA 832×480×124 (T8) · wiring diagram](../docs-cn/art/node-368.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action_plan` | `T8_H3_WORLD_ACTION_PLAN` | — |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `first_frame` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `action_script_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-369"></a>

### MiniMax H3-World Model Composer / 模型组合 (T8)

Workflow ID `MiniMaxH3WorldModelComposerT8Advanced` · Menu `T8/MiniMax H3/World`

![MiniMax H3-World Model Composer / 模型组合 (T8) · wiring diagram](../docs-cn/art/node-369.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `compile_flex_attention` | `BOOLEAN` | Boolean |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength_model` | `FLOAT` | 0.0 to 2.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-370"></a>

### MiniMax H3-World Safe Video Save / 安全视频保存 (T8)

Workflow ID `MiniMaxH3WorldSafeVideoSaveT8Advanced` · Menu `T8/MiniMax H3/World`

![MiniMax H3-World Safe Video Save / 安全视频保存 (T8) · wiring diagram](../docs-cn/art/node-370.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-36.md) · [Next](ports-38.md)
