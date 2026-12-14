# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-32.md)　·　[下一页](ports-34.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Creator Synchronized A/B / 同步候选对比 (Advanced/T8)](#node-321) | `MiniMaxH3CreatorSynchronizedCompareT8Advanced` | 9 / 0 | `IMAGE` · `STRING` · `INT` |
| [MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8)](#node-322) | `MiniMaxH3CreatorWorkspaceT8Advanced` | 5 / 1 | `H3_T8_CREATOR_WORKSPACE` · `STRING` |
| [MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8)](#node-323) | `MiniMaxH3CreatorWorkspaceShotSelectT8Advanced` | 3 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` |
| [MiniMax H3 Creator × Long Video Background Start / 创作工作区后台绑定 (Advanced/T8)](#node-324) | `MiniMaxH3CreatorBackgroundStartT8Advanced` | 6 / 0 | `H3_T8_CREATOR_WORKSPACE` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Creator × Long Video Run Select / 按后台进度选择镜头 (Advanced/T8)](#node-325) | `MiniMaxH3CreatorBackgroundRunSelectT8Advanced` | 3 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` … |
| [MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced)](#node-326) | `MiniMaxH3ReelDeliveryComposeT8Advanced` | 5 / 0 | `STRING` |
| [MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced)](#node-327) | `MiniMaxH3ReelDeliveryPlanT8Advanced` | 5 / 1 | `H3_T8_REEL_DELIVERY_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 Repair Segment Select / 重做段选择 (Advanced)](#node-328) | `MiniMaxH3RepairSegmentSelectT8Advanced` | 2 / 0 | `STRING` · `INT` |
| [MiniMax H3 Selective Repair Accept / 修复接受 (Advanced)](#node-329) | `MiniMaxH3SelectiveRepairAcceptT8Advanced` | 3 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced)](#node-330) | `MiniMaxH3SelectiveRepairBindT8Advanced` | 3 / 0 | `H3_T8_REPAIR_EXECUTION` · `STRING` · `INT` … |

<a name="node-321"></a>

### MiniMax H3 Creator Synchronized A/B / 同步候选对比 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorSynchronizedCompareT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Creator Synchronized A/B / 同步候选对比 (Advanced/T8)"]
    A["frames_a · IMAGE<br/>frames_b · IMAGE<br/>label_a · STRING<br/>label_b · STRING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["comparison_frames · IMAGE<br/>winner · STRING<br/>selected_seed · INT<br/>review_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames_a` | `IMAGE` | 图像批次 |
| 必填 | `frames_b` | `IMAGE` | 图像批次 |
| 必填 | `label_a` | `STRING` | 文本 |
| 必填 | `label_b` | `STRING` | 文本 |
| 必填 | `require_equal_geometry` | `BOOLEAN` | 布尔值 |
| 必填 | `reviewer_notes` | `STRING` | 文本 |
| 必填 | `seed_a` | `INT` | 整数 |
| 必填 | `seed_b` | `INT` | 整数 |
| 必填 | `winner` | `COMBO` | 下拉选项 |
| 输出 1 | `comparison_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `winner` | `STRING` | 文本 |
| 输出 3 | `selected_seed` | `INT` | 整数 |
| 输出 4 | `review_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-322"></a>

### MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorWorkspaceT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8)"]
    A["include_disabled_shots · BOOLEAN<br/>run_from_index · INT<br/>run_to_index · INT<br/>timeline · H3_T8_STUDIO_TIMELINE<br/>另有 1 项"] -->|必填| N
    B["edit_plan · H3_T8_CREATOR_EDIT_PLAN"] -->|可选| N
    N -->|输出| Z["workspace · H3_T8_CREATOR_WORKSPACE<br/>run_summary · STRING<br/>sidecar_json · STRING<br/>workspace_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `include_disabled_shots` | `BOOLEAN` | 布尔值 |
| 必填 | `run_from_index` | `INT` | 0 ～ 100000 |
| 必填 | `run_to_index` | `INT` | -1 ～ 100000 |
| 必填 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 必填 | `workspace_notes` | `STRING` | 文本 |
| 可选 | `edit_plan` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| 输出 1 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 2 | `run_summary` | `STRING` | 文本 |
| 输出 3 | `sidecar_json` | `STRING` | 文本 |
| 输出 4 | `workspace_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-323"></a>

### MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorWorkspaceShotSelectT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8)"]
    A["run_position · INT<br/>variant_index · INT<br/>workspace · H3_T8_CREATOR_WORKSPACE"] -->|必填| N
    N -->|输出| Z["prompt_packet · H3_T8_PROMPT_PACKET<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>length · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `run_position` | `INT` | 0 ～ 100000 |
| 必填 | `variant_index` | `INT` | 0 ～ 63 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `length` | `INT` | 整数 |
| 输出 5 | `seed` | `INT` | 整数 |
| 输出 6 | `shot_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-324"></a>

### MiniMax H3 Creator × Long Video Background Start / 创作工作区后台绑定 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorBackgroundStartT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Creator   Long Video Background Start / 创作工作区后台绑定 (Advanced/T8)"]
    A["chain_id · STRING<br/>execution_mode · COMBO<br/>max_retries · INT<br/>release_policy · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["workspace · H3_T8_CREATOR_WORKSPACE<br/>chain_id · STRING<br/>auto_accept · BOOLEAN<br/>job_id · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `max_retries` | `INT` | 0 ～ 10 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `retry_delay_seconds` | `FLOAT` | 0.0 ～ 300.0 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 1 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 2 | `chain_id` | `STRING` | 文本 |
| 输出 3 | `auto_accept` | `BOOLEAN` | 布尔值 |
| 输出 4 | `job_id` | `STRING` | 文本 |
| 输出 5 | `background_state_json` | `STRING` | 文本 |

<a name="node-325"></a>

### MiniMax H3 Creator × Long Video Run Select / 按后台进度选择镜头 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorBackgroundRunSelectT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Creator   Long Video Run Select / 按后台进度选择镜头 (Advanced/T8)"]
    A["background_state_json · STRING<br/>variant_policy · COMBO<br/>workspace · H3_T8_CREATOR_WORKSPACE"] -->|必填| N
    N -->|输出| Z["prompt_packet · H3_T8_PROMPT_PACKET<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>length · INT<br/>另有 8 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `background_state_json` | `STRING` | 接线输入 |
| 必填 | `variant_policy` | `COMBO` | 下拉选项 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `length` | `INT` | 整数 |
| 输出 5 | `seed` | `INT` | 整数 |
| 输出 6 | `run_position` | `INT` | 整数 |
| 输出 7 | `variant_index` | `INT` | 整数 |
| 输出 8 | `attempt_number` | `INT` | 整数 |
| 输出 9 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 10 | `action` | `STRING` | 文本 |
| 输出 11 | `shot_json` | `STRING` | 文本 |
| 输出 12 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-326"></a>

### MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced)

工作流标识 `MiniMaxH3ReelDeliveryComposeT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced)"]
    A["confirm_compose · BOOLEAN<br/>crf · INT<br/>filename_prefix · STRING<br/>peak_policy · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["output_video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `confirm_compose` | `BOOLEAN` | 布尔值 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `peak_policy` | `COMBO` | 下拉选项 |
| 必填 | `reel_plan` | `H3_T8_REEL_DELIVERY_PLAN` | — |
| 输出 1 | `output_video_path` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-327"></a>

### MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced)

工作流标识 `MiniMaxH3ReelDeliveryPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced)"]
    A["maximum_transition_buffer_mib · FLOAT<br/>maximum_transition_seconds · FLOAT<br/>project_id · STRING<br/>reel_json · STRING<br/>另有 1 项"] -->|必填| N
    B["timeline · H3_T8_STUDIO_TIMELINE"] -->|可选| N
    N -->|输出| Z["reel_plan · H3_T8_REEL_DELIVERY_PLAN<br/>total_frames · INT<br/>total_duration_seconds · FLOAT<br/>plan_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `maximum_transition_buffer_mib` | `FLOAT` | 16.0 ～ 4096.0 |
| 必填 | `maximum_transition_seconds` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `project_id` | `STRING` | 文本 |
| 必填 | `reel_json` | `STRING` | 文本 |
| 必填 | `sample_rate` | `INT` | 32000 ～ 48000 |
| 可选 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 输出 1 | `reel_plan` | `H3_T8_REEL_DELIVERY_PLAN` | — |
| 输出 2 | `total_frames` | `INT` | 整数 |
| 输出 3 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `plan_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-328"></a>

### MiniMax H3 Repair Segment Select / 重做段选择 (Advanced)

工作流标识 `MiniMaxH3RepairSegmentSelectT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Repair Segment Select / 重做段选择 (Advanced)"]
    A["repair_index · INT<br/>repair_plan · H3_T8_REPAIR_PLAN"] -->|必填| N
    N -->|输出| Z["compiled_prompt · STRING<br/>negative_prompt · STRING<br/>length · INT<br/>seed · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `repair_index` | `INT` | 0 ～ 100000 |
| 必填 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| 输出 1 | `compiled_prompt` | `STRING` | 文本 |
| 输出 2 | `negative_prompt` | `STRING` | 文本 |
| 输出 3 | `length` | `INT` | 整数 |
| 输出 4 | `seed` | `INT` | 整数 |
| 输出 5 | `repair_mode` | `STRING` | 文本 |
| 输出 6 | `repair_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-329"></a>

### MiniMax H3 Selective Repair Accept / 修复接受 (Advanced)

工作流标识 `MiniMaxH3SelectiveRepairAcceptT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Selective Repair Accept / 修复接受 (Advanced)"]
    A["accept_repair · BOOLEAN<br/>replace_existing · BOOLEAN<br/>staged_repair · H3_T8_REPAIR_STAGED"] -->|必填| N
    N -->|输出| Z["repair_manifest_path · STRING<br/>accepted · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_repair` | `BOOLEAN` | 布尔值 |
| 必填 | `replace_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `staged_repair` | `H3_T8_REPAIR_STAGED` | — |
| 输出 1 | `repair_manifest_path` | `STRING` | 文本 |
| 输出 2 | `accepted` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-330"></a>

### MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced)

工作流标识 `MiniMaxH3SelectiveRepairBindT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced)"]
    A["chain_id · STRING<br/>repair_index · INT<br/>repair_plan · H3_T8_REPAIR_PLAN"] -->|必填| N
    N -->|输出| Z["repair_execution · H3_T8_REPAIR_EXECUTION<br/>compiled_prompt · STRING<br/>negative_prompt · STRING<br/>length · INT<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `repair_index` | `INT` | 0 ～ 100000 |
| 必填 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| 输出 1 | `repair_execution` | `H3_T8_REPAIR_EXECUTION` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `negative_prompt` | `STRING` | 文本 |
| 输出 4 | `length` | `INT` | 整数 |
| 输出 5 | `seed` | `INT` | 整数 |
| 输出 6 | `segment_index` | `INT` | 整数 |
| 输出 7 | `timeline_start_seconds` | `FLOAT` | 浮点数 |
| 输出 8 | `parent_candidate_id` | `STRING` | 文本 |
| 输出 9 | `base_manifest_revision` | `INT` | 整数 |
| 输出 10 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-32.md)　·　[下一页](ports-34.md)
