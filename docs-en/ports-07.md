# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Qwen Reference Prefix Cache / 参考前缀缓存 (Advanced)](#node-61) | `MiniMaxH3QwenReferencePrefixCacheT8Advanced` | 5 / 0 | `CLIP` · `H3_T8_QWEN_PREFIX_CACHE` · `STRING` |
| [MiniMax H3 Visual Reference Strength (EXP/T8)](#node-62) | `MiniMaxH3VisualReferenceStrengthEXPT8` | 2 / 0 | `CONDITIONING` · `STRING` |
| [MiniMax H3 Fun ControlNet Apply (T8 Advanced)](#node-63) | `MiniMaxH3FunControlApplyT8Advanced` | 13 / 0 | `MODEL` · `CONDITIONING` · `STRING` |
| [MiniMax H3 Fun ControlNet Loader (T8 Advanced)](#node-64) | `MiniMaxH3FunControlLoaderT8Advanced` | 1 / 0 | `H3_T8_FUN_CONTROL` · `STRING` |
| [MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced)](#node-65) | `MiniMaxH3TrajectoryControlPlanT8Advanced` | 7 / 0 | `H3_T8_TRAJECTORY_CONTROL_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced)](#node-66) | `MiniMaxH3TrajectoryControlRenderT8Advanced` | 5 / 2 | `IMAGE` · `MASK` · `STRING` |
| [T8 节点来源／运行版本诊断](#node-67) | `MiniMaxH3NodeSourceDiagnosticT8` | 1 / 0 | `STRING` |
| [T8 音频来源／缓存说明（只读）](#node-68) | `MiniMaxH3AudioSourceExplanationT8` | 1 / 0 | `STRING` |
| [MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8)](#node-69) | `MiniMaxH3GenericLoopCapabilityT8Advanced` | 0 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8)](#node-70) | `MiniMaxH3OfficialRiskDiagnosticT8Advanced` | 10 / 0 | `STRING` · `INT` |

<a name="node-61"></a>

### MiniMax H3 Qwen Reference Prefix Cache / 参考前缀缓存 (Advanced)

Workflow ID `MiniMaxH3QwenReferencePrefixCacheT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Qwen Reference Prefix Cache / 参考前缀缓存 (Advanced) · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cache_epoch` | `INT` | Integer |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `max_entries` | `INT` | 1 to 16 |
| Required | `maximum_cache_mib` | `FLOAT` | 64.0 to 65536.0 |
| Required | `mode` | `COMBO` | Dropdown |
| Output 1 | `clip` | `CLIP` | Text encoder |
| Output 2 | `cache_handle` | `H3_T8_QWEN_PREFIX_CACHE` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-62"></a>

### MiniMax H3 Visual Reference Strength (EXP/T8)

Workflow ID `MiniMaxH3VisualReferenceStrengthEXPT8` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Visual Reference Strength (EXP/T8) · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `reference_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `report` | `STRING` | Text |

<a name="node-63"></a>

### MiniMax H3 Fun ControlNet Apply (T8 Advanced)

Workflow ID `MiniMaxH3FunControlApplyT8Advanced` · Menu `T8/MiniMax H3/Control/Advanced`

![MiniMax H3 Fun ControlNet Apply (T8 Advanced) · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `control_kind` | `COMBO` | Dropdown |
| Required | `control_net` | `H3_T8_FUN_CONTROL` | — |
| Required | `control_video` | `IMAGE` | Image batch |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `fit_mode` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Integer |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | 0.0 to 2.0 |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-64"></a>

### MiniMax H3 Fun ControlNet Loader (T8 Advanced)

Workflow ID `MiniMaxH3FunControlLoaderT8Advanced` · Menu `T8/MiniMax H3/Control/Advanced`

![MiniMax H3 Fun ControlNet Loader (T8 Advanced) · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `control_net_name` | `COMBO` | Dropdown |
| Output 1 | `control_net` | `H3_T8_FUN_CONTROL` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-65"></a>

### MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced)

Workflow ID `MiniMaxH3TrajectoryControlPlanT8Advanced` · Menu `T8/MiniMax H3/Control/Experimental/Trajectory`

![MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced) · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_policy` | `COMBO` | Dropdown |
| Required | `easing` | `COMBO` | Dropdown |
| Required | `fps` | `FLOAT` | 1.0 to 240.0 |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `keyframes_json` | `STRING` | Text |
| Required | `length` | `INT` | Integer |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `trajectory_plan` | `H3_T8_TRAJECTORY_CONTROL_PLAN` | — |
| Output 2 | `path_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `object_count` | `INT` | Integer |

<a name="node-66"></a>

### MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced)

Workflow ID `MiniMaxH3TrajectoryControlRenderT8Advanced` · Menu `T8/MiniMax H3/Control/Experimental/Trajectory`

![MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced) · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `feather` | `FLOAT` | 0.0 to 0.2 |
| Required | `line_width` | `INT` | 1 to 128 |
| Required | `render_mode` | `COMBO` | Dropdown |
| Required | `trajectory_plan` | `H3_T8_TRAJECTORY_CONTROL_PLAN` | — |
| Optional | `reference_images` | `IMAGE` | Image batch |
| Optional | `reference_masks` | `MASK` | Mask |
| Output 1 | `control_video` | `IMAGE` | Image batch |
| Output 2 | `trajectory_masks` | `MASK` | Mask |
| Output 3 | `preview` | `IMAGE` | Image batch |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-67"></a>

### T8 节点来源／运行版本诊断

Workflow ID `MiniMaxH3NodeSourceDiagnosticT8` · Menu `T8/MiniMax H3/Diagnostics`

![T8 节点来源／运行版本诊断 · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `node_id` | `STRING` | Text |
| Output 1 | `说明` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-68"></a>

### T8 音频来源／缓存说明（只读）

Workflow ID `MiniMaxH3AudioSourceExplanationT8` · Menu `T8/MiniMax H3/Diagnostics`

![T8 音频来源／缓存说明（只读） · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `report_json` | `STRING` | Text |
| Output 1 | `说明` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-69"></a>

### MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8)

Workflow ID `MiniMaxH3GenericLoopCapabilityT8Advanced` · Menu `T8/MiniMax H3/Diagnostics/Experimental`

![MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `available` | `BOOLEAN` | Boolean |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-70"></a>

### MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8)

Workflow ID `MiniMaxH3OfficialRiskDiagnosticT8Advanced` · Menu `T8/MiniMax H3/Diagnostics/Experimental`

![MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `attention_backend` | `COMBO` | Dropdown |
| Required | `audio_report_json` | `STRING` | Text |
| Required | `frame_report_json` | `STRING` | Text |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `isolated_voice_reference_count` | `INT` | 0 to 64 |
| Required | `length` | `INT` | Integer |
| Required | `reference_media_count` | `INT` | 0 to 128 |
| Required | `runtime_report_json` | `STRING` | Text |
| Required | `speaker_count` | `INT` | 0 to 64 |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `status` | `STRING` | Text |
| Output 2 | `risk_count` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
