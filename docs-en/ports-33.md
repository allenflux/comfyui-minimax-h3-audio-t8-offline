# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-32.md) · [Next](ports-34.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3CreatorSynchronizedCompareT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Synchronized A/B / 同步候选对比 (Advanced/T8) · wiring diagram](../docs-cn/art/node-321.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames_a` | `IMAGE` | Image batch |
| Required | `frames_b` | `IMAGE` | Image batch |
| Required | `label_a` | `STRING` | Text |
| Required | `label_b` | `STRING` | Text |
| Required | `require_equal_geometry` | `BOOLEAN` | Boolean |
| Required | `reviewer_notes` | `STRING` | Text |
| Required | `seed_a` | `INT` | Integer |
| Required | `seed_b` | `INT` | Integer |
| Required | `winner` | `COMBO` | Dropdown |
| Output 1 | `comparison_frames` | `IMAGE` | Image batch |
| Output 2 | `winner` | `STRING` | Text |
| Output 3 | `selected_seed` | `INT` | Integer |
| Output 4 | `review_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-322"></a>

### MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorWorkspaceT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8) · wiring diagram](../docs-cn/art/node-322.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `include_disabled_shots` | `BOOLEAN` | Boolean |
| Required | `run_from_index` | `INT` | 0 to 100000 |
| Required | `run_to_index` | `INT` | -1 to 100000 |
| Required | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Required | `workspace_notes` | `STRING` | Text |
| Optional | `edit_plan` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| Output 1 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 2 | `run_summary` | `STRING` | Text |
| Output 3 | `sidecar_json` | `STRING` | Text |
| Output 4 | `workspace_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-323"></a>

### MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorWorkspaceShotSelectT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8) · wiring diagram](../docs-cn/art/node-323.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `run_position` | `INT` | 0 to 100000 |
| Required | `variant_index` | `INT` | 0 to 63 |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `length` | `INT` | Integer |
| Output 5 | `seed` | `INT` | Integer |
| Output 6 | `shot_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-324"></a>

### MiniMax H3 Creator × Long Video Background Start / 创作工作区后台绑定 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorBackgroundStartT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator × Long Video Background Start / 创作工作区后台绑定 (Advanced/T8) · wiring diagram](../docs-cn/art/node-324.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `max_retries` | `INT` | 0 to 10 |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `retry_delay_seconds` | `FLOAT` | 0.0 to 300.0 |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 1 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 2 | `chain_id` | `STRING` | Text |
| Output 3 | `auto_accept` | `BOOLEAN` | Boolean |
| Output 4 | `job_id` | `STRING` | Text |
| Output 5 | `background_state_json` | `STRING` | Text |

<a name="node-325"></a>

### MiniMax H3 Creator × Long Video Run Select / 按后台进度选择镜头 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorBackgroundRunSelectT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator × Long Video Run Select / 按后台进度选择镜头 (Advanced/T8) · wiring diagram](../docs-cn/art/node-325.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `background_state_json` | `STRING` | Connected input |
| Required | `variant_policy` | `COMBO` | Dropdown |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `length` | `INT` | Integer |
| Output 5 | `seed` | `INT` | Integer |
| Output 6 | `run_position` | `INT` | Integer |
| Output 7 | `variant_index` | `INT` | Integer |
| Output 8 | `attempt_number` | `INT` | Integer |
| Output 9 | `ready` | `BOOLEAN` | Boolean |
| Output 10 | `action` | `STRING` | Text |
| Output 11 | `shot_json` | `STRING` | Text |
| Output 12 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-326"></a>

### MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced)

Workflow ID `MiniMaxH3ReelDeliveryComposeT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced) · wiring diagram](../docs-cn/art/node-326.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `confirm_compose` | `BOOLEAN` | Boolean |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `peak_policy` | `COMBO` | Dropdown |
| Required | `reel_plan` | `H3_T8_REEL_DELIVERY_PLAN` | — |
| Output 1 | `output_video_path` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-327"></a>

### MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced)

Workflow ID `MiniMaxH3ReelDeliveryPlanT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced) · wiring diagram](../docs-cn/art/node-327.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `maximum_transition_buffer_mib` | `FLOAT` | 16.0 to 4096.0 |
| Required | `maximum_transition_seconds` | `FLOAT` | 0.0 to 2.0 |
| Required | `project_id` | `STRING` | Text |
| Required | `reel_json` | `STRING` | Text |
| Required | `sample_rate` | `INT` | 32000 to 48000 |
| Optional | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Output 1 | `reel_plan` | `H3_T8_REEL_DELIVERY_PLAN` | — |
| Output 2 | `total_frames` | `INT` | Integer |
| Output 3 | `total_duration_seconds` | `FLOAT` | Float |
| Output 4 | `plan_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-328"></a>

### MiniMax H3 Repair Segment Select / 重做段选择 (Advanced)

Workflow ID `MiniMaxH3RepairSegmentSelectT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Repair Segment Select / 重做段选择 (Advanced) · wiring diagram](../docs-cn/art/node-328.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `repair_index` | `INT` | 0 to 100000 |
| Required | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| Output 1 | `compiled_prompt` | `STRING` | Text |
| Output 2 | `negative_prompt` | `STRING` | Text |
| Output 3 | `length` | `INT` | Integer |
| Output 4 | `seed` | `INT` | Integer |
| Output 5 | `repair_mode` | `STRING` | Text |
| Output 6 | `repair_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-329"></a>

### MiniMax H3 Selective Repair Accept / 修复接受 (Advanced)

Workflow ID `MiniMaxH3SelectiveRepairAcceptT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Selective Repair Accept / 修复接受 (Advanced) · wiring diagram](../docs-cn/art/node-329.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_repair` | `BOOLEAN` | Boolean |
| Required | `replace_existing` | `BOOLEAN` | Boolean |
| Required | `staged_repair` | `H3_T8_REPAIR_STAGED` | — |
| Output 1 | `repair_manifest_path` | `STRING` | Text |
| Output 2 | `accepted` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-330"></a>

### MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced)

Workflow ID `MiniMaxH3SelectiveRepairBindT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced) · wiring diagram](../docs-cn/art/node-330.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `repair_index` | `INT` | 0 to 100000 |
| Required | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| Output 1 | `repair_execution` | `H3_T8_REPAIR_EXECUTION` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `length` | `INT` | Integer |
| Output 5 | `seed` | `INT` | Integer |
| Output 6 | `segment_index` | `INT` | Integer |
| Output 7 | `timeline_start_seconds` | `FLOAT` | Float |
| Output 8 | `parent_candidate_id` | `STRING` | Text |
| Output 9 | `base_manifest_revision` | `INT` | Integer |
| Output 10 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-32.md) · [Next](ports-34.md)
