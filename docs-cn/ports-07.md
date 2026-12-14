# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3QwenReferencePrefixCacheT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Qwen Reference Prefix Cache / 参考前缀缓存 (Advanced)"]
    A["cache_epoch · INT<br/>clip · CLIP<br/>max_entries · INT<br/>maximum_cache_mib · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["clip · CLIP<br/>cache_handle · H3_T8_QWEN_PREFIX_CACHE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cache_epoch` | `INT` | 整数 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `max_entries` | `INT` | 1 ～ 16 |
| 必填 | `maximum_cache_mib` | `FLOAT` | 64.0 ～ 65536.0 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 输出 1 | `clip` | `CLIP` | 文本编码器 |
| 输出 2 | `cache_handle` | `H3_T8_QWEN_PREFIX_CACHE` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-62"></a>

### MiniMax H3 Visual Reference Strength (EXP/T8)

工作流标识 `MiniMaxH3VisualReferenceStrengthEXPT8`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Visual Reference Strength (EXP/T8)"]
    A["positive · CONDITIONING<br/>reference_strength · FLOAT"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `reference_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `report` | `STRING` | 文本 |

<a name="node-63"></a>

### MiniMax H3 Fun ControlNet Apply (T8 Advanced)

工作流标识 `MiniMaxH3FunControlApplyT8Advanced`　·　菜单 `T8/MiniMax H3/Control/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Fun ControlNet Apply (T8 Advanced)"]
    A["control_kind · COMBO<br/>control_net · H3_T8_FUN_CONTROL<br/>control_video · IMAGE<br/>end_percent · FLOAT<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `control_kind` | `COMBO` | 下拉选项 |
| 必填 | `control_net` | `H3_T8_FUN_CONTROL` | — |
| 必填 | `control_video` | `IMAGE` | 图像批次 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fit_mode` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-64"></a>

### MiniMax H3 Fun ControlNet Loader (T8 Advanced)

工作流标识 `MiniMaxH3FunControlLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/Control/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Fun ControlNet Loader (T8 Advanced)"]
    A["control_net_name · COMBO"] -->|必填| N
    N -->|输出| Z["control_net · H3_T8_FUN_CONTROL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `control_net_name` | `COMBO` | 下拉选项 |
| 输出 1 | `control_net` | `H3_T8_FUN_CONTROL` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-65"></a>

### MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced)

工作流标识 `MiniMaxH3TrajectoryControlPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Control/Experimental/Trajectory`

```mermaid
flowchart LR
    N["MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced)"]
    A["clip_policy · COMBO<br/>easing · COMBO<br/>fps · FLOAT<br/>height · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["trajectory_plan · H3_T8_TRAJECTORY_CONTROL_PLAN<br/>path_preview · IMAGE<br/>report_json · STRING<br/>object_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_policy` | `COMBO` | 下拉选项 |
| 必填 | `easing` | `COMBO` | 下拉选项 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 240.0 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `keyframes_json` | `STRING` | 文本 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `trajectory_plan` | `H3_T8_TRAJECTORY_CONTROL_PLAN` | — |
| 输出 2 | `path_preview` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `object_count` | `INT` | 整数 |

<a name="node-66"></a>

### MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced)

工作流标识 `MiniMaxH3TrajectoryControlRenderT8Advanced`　·　菜单 `T8/MiniMax H3/Control/Experimental/Trajectory`

```mermaid
flowchart LR
    N["MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced)"]
    A["background_level · FLOAT<br/>feather · FLOAT<br/>line_width · INT<br/>render_mode · COMBO<br/>另有 1 项"] -->|必填| N
    B["reference_images · IMAGE<br/>reference_masks · MASK"] -->|可选| N
    N -->|输出| Z["control_video · IMAGE<br/>trajectory_masks · MASK<br/>preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `feather` | `FLOAT` | 0.0 ～ 0.2 |
| 必填 | `line_width` | `INT` | 1 ～ 128 |
| 必填 | `render_mode` | `COMBO` | 下拉选项 |
| 必填 | `trajectory_plan` | `H3_T8_TRAJECTORY_CONTROL_PLAN` | — |
| 可选 | `reference_images` | `IMAGE` | 图像批次 |
| 可选 | `reference_masks` | `MASK` | 遮罩 |
| 输出 1 | `control_video` | `IMAGE` | 图像批次 |
| 输出 2 | `trajectory_masks` | `MASK` | 遮罩 |
| 输出 3 | `preview` | `IMAGE` | 图像批次 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-67"></a>

### T8 节点来源／运行版本诊断

工作流标识 `MiniMaxH3NodeSourceDiagnosticT8`　·　菜单 `T8/MiniMax H3/Diagnostics`

```mermaid
flowchart LR
    N["T8 节点来源 运行版本诊断"]
    A["node_id · STRING"] -->|必填| N
    N -->|输出| Z["说明 · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `node_id` | `STRING` | 文本 |
| 输出 1 | `说明` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-68"></a>

### T8 音频来源／缓存说明（只读）

工作流标识 `MiniMaxH3AudioSourceExplanationT8`　·　菜单 `T8/MiniMax H3/Diagnostics`

```mermaid
flowchart LR
    N["T8 音频来源 缓存说明 只读"]
    A["report_json · STRING"] -->|必填| N
    N -->|输出| Z["说明 · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `report_json` | `STRING` | 文本 |
| 输出 1 | `说明` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-69"></a>

### MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8)

工作流标识 `MiniMaxH3GenericLoopCapabilityT8Advanced`　·　菜单 `T8/MiniMax H3/Diagnostics/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8)"]
    N -->|输出| Z["available · BOOLEAN<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `available` | `BOOLEAN` | 布尔值 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-70"></a>

### MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8)

工作流标识 `MiniMaxH3OfficialRiskDiagnosticT8Advanced`　·　菜单 `T8/MiniMax H3/Diagnostics/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8)"]
    A["attention_backend · COMBO<br/>audio_report_json · STRING<br/>frame_report_json · STRING<br/>height · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["status · STRING<br/>risk_count · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `attention_backend` | `COMBO` | 下拉选项 |
| 必填 | `audio_report_json` | `STRING` | 文本 |
| 必填 | `frame_report_json` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `isolated_voice_reference_count` | `INT` | 0 ～ 64 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `reference_media_count` | `INT` | 0 ～ 128 |
| 必填 | `runtime_report_json` | `STRING` | 文本 |
| 必填 | `speaker_count` | `INT` | 0 ～ 64 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `status` | `STRING` | 文本 |
| 输出 2 | `risk_count` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
