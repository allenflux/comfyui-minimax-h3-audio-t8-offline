# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-36.md)　·　[下一页](ports-38.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3VideoOutpaintCompatibilityAuditT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 模型组合审计 (EXP) · 接线图](art/node-361.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 3 | `compatibility_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-362"></a>

### H3 Video Outpaint · 生成首帧候选 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintCandidateT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 生成首帧候选 (EXP) · 接线图](art/node-362.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_name` | `STRING` | 文本 |
| 必填 | `color_match` | `BOOLEAN` | 布尔值 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 必填 | `resume` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `geometry_align` | `BOOLEAN` | 布尔值 |
| 可选 | `source_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| 输出 2 | `first_frame` | `IMAGE` | 图像批次 |
| 输出 3 | `candidate_report` | `STRING` | 文本 |
| 输出 4 | `candidate_id` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-363"></a>

### H3 Video Outpaint · 确认所连候选 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintSelectCandidateT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 确认所连候选 (EXP) · 接线图](art/node-363.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| 必填 | `confirm_selection` | `BOOLEAN` | 布尔值 |
| 输出 1 | `selected` | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` | — |
| 输出 2 | `selection_report` | `STRING` | 文本 |
| 输出 3 | `selection_id` | `STRING` | 文本 |

<a name="node-364"></a>

### H3 Video Outpaint · 读取已准备缓存 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintLoadPreparedT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已准备缓存 (EXP) · 接线图](art/node-364.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `plan` | `T8_H3_OUTPAINT_PLAN` | — |
| 必填 | `run_name` | `STRING` | 文本 |
| 输出 1 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 输出 2 | `reload_report` | `STRING` | 文本 |

<a name="node-365"></a>

### H3 Video Outpaint · 读取已存候选 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintLoadCandidateT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已存候选 (EXP) · 接线图](art/node-365.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_id` | `STRING` | 文本 |
| 必填 | `candidate_name` | `STRING` | 文本 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 输出 1 | `candidate` | `T8_H3_OUTPAINT_CANDIDATE` | — |
| 输出 2 | `first_frame` | `IMAGE` | 图像批次 |
| 输出 3 | `preview_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-366"></a>

### H3 Video Outpaint · 读取已完成选择 (EXP)

工作流标识 `MiniMaxH3VideoOutpaintLoadCompletedSelectionT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · 读取已完成选择 (EXP) · 接线图](art/node-366.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `candidate_name` | `STRING` | 文本 |
| 必填 | `prepared` | `T8_H3_OUTPAINT_PREPARED` | — |
| 必填 | `selection_id` | `STRING` | 文本 |
| 输出 1 | `sampled` | `T8_H3_OUTPAINT_SELECTED_SAMPLED` | — |
| 输出 2 | `first_frame` | `IMAGE` | 图像批次 |
| 输出 3 | `completed_report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-367"></a>

### MiniMax H3-World Action Timeline / 动作时间线 (T8)

工作流标识 `MiniMaxH3WorldActionTimelineT8Advanced`　·　菜单 `T8/MiniMax H3/World`

![MiniMax H3-World Action Timeline / 动作时间线 (T8) · 接线图](art/node-367.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action_preset` | `COMBO` | 下拉选项 |
| 必填 | `custom_timeline_json` | `STRING` | 文本 |
| 输出 1 | `action_plan` | `T8_H3_WORLD_ACTION_PLAN` | — |
| 输出 2 | `action_script_json` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-368"></a>

### MiniMax H3-World I2VA 832×480×124 (T8)

工作流标识 `MiniMaxH3WorldI2VAConditioningT8Advanced`　·　菜单 `T8/MiniMax H3/World`

![MiniMax H3-World I2VA 832×480×124 (T8) · 接线图](art/node-368.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action_plan` | `T8_H3_WORLD_ACTION_PLAN` | — |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `first_frame` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `action_script_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-369"></a>

### MiniMax H3-World Model Composer / 模型组合 (T8)

工作流标识 `MiniMaxH3WorldModelComposerT8Advanced`　·　菜单 `T8/MiniMax H3/World`

![MiniMax H3-World Model Composer / 模型组合 (T8) · 接线图](art/node-369.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `compile_flex_attention` | `BOOLEAN` | 布尔值 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength_model` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-370"></a>

### MiniMax H3-World Safe Video Save / 安全视频保存 (T8)

工作流标识 `MiniMaxH3WorldSafeVideoSaveT8Advanced`　·　菜单 `T8/MiniMax H3/World`

![MiniMax H3-World Safe Video Save / 安全视频保存 (T8) · 接线图](art/node-370.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-36.md)　·　[下一页](ports-38.md)
