# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-33.md) · [Next](ports-35.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3SelectiveRepairComposeT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Selective Repair Compose / 修复合成 (Advanced) · wiring diagram](../docs-cn/art/node-331.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_seam_policy` | `COMBO` | Dropdown |
| Required | `bridge_ms` | `FLOAT` | 0.0 to 50.0 |
| Required | `chain_id` | `STRING` | Text |
| Required | `compose_mode` | `COMBO` | Dropdown |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `repair_manifest_path` | `STRING` | Connected input |
| Required | `require_final_segment` | `BOOLEAN` | Boolean |
| Output 1 | `output_video_path` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-332"></a>

### MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced)

Workflow ID `MiniMaxH3SelectiveRepairStageT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced) · wiring diagram](../docs-cn/art/node-332.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `candidate_json_path` | `STRING` | Connected input |
| Required | `repair_execution` | `H3_T8_REPAIR_EXECUTION` | — |
| Output 1 | `staged_repair` | `H3_T8_REPAIR_STAGED` | — |
| Output 2 | `candidate_video_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-333"></a>

### MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced)

Workflow ID `MiniMaxH3SelectiveSegmentRepairT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced) · wiring diagram](../docs-cn/art/node-333.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `context_after_frames` | `INT` | Integer |
| Required | `context_before_frames` | `INT` | Integer |
| Required | `manual_indices` | `STRING` | Text |
| Required | `prompt_addendum` | `STRING` | Text |
| Required | `quality_report_json` | `STRING` | Text |
| Required | `repair_mode` | `COMBO` | Dropdown |
| Required | `seed_stride` | `INT` | Integer |
| Required | `selection_policy` | `COMBO` | Dropdown |
| Required | `thresholds_json` | `STRING` | Text |
| Required | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Output 1 | `repair_plan` | `H3_T8_REPAIR_PLAN` | — |
| Output 2 | `repair_plan_json` | `STRING` | Text |

<a name="node-334"></a>

### MiniMax H3 Sound Canvas / 声音画布 (Advanced)

Workflow ID `MiniMaxH3SoundCanvasT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Sound Canvas / 声音画布 (Advanced) · wiring diagram](../docs-cn/art/node-334.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_dialogue_overlap` | `BOOLEAN` | Boolean |
| Required | `events_json` | `STRING` | Text |
| Required | `no_unrequested_speech` | `BOOLEAN` | Boolean |
| Required | `total_duration_seconds` | `FLOAT` | Float |
| Output 1 | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| Output 2 | `h3_audio_prompt` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-335"></a>

### MiniMax H3 Studio Shot Select / 镜头选择 (Advanced)

Workflow ID `MiniMaxH3StudioShotSelectT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Studio Shot Select / 镜头选择 (Advanced) · wiring diagram](../docs-cn/art/node-335.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shot_index` | `INT` | 0 to 100000 |
| Required | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Output 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `length` | `INT` | Integer |
| Output 5 | `seed` | `INT` | Integer |
| Output 6 | `shot_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-336"></a>

### MiniMax H3 Studio Timeline / 创作时间轴 (Advanced)

Workflow ID `MiniMaxH3StudioTimelineT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Studio Timeline / 创作时间轴 (Advanced) · wiring diagram](../docs-cn/art/node-336.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_seed` | `INT` | Integer |
| Required | `default_aspect_ratio` | `STRING` | Text |
| Required | `default_backend` | `COMBO` | Dropdown |
| Required | `default_duration_seconds` | `FLOAT` | Float |
| Required | `project_id` | `STRING` | Text |
| Required | `seed_policy` | `COMBO` | Dropdown |
| Required | `shots_json` | `STRING` | Text |
| Required | `split_long_shots` | `BOOLEAN` | Boolean |
| Required | `strict_exact_dialogue` | `BOOLEAN` | Boolean |
| Optional | `cast` | `H3_T8_UNIFIED_CAST` | — |
| Optional | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| Output 1 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Output 2 | `timeline_json` | `STRING` | Text |

<a name="node-337"></a>

### MiniMax H3 Unified Cast / 统一角色表 (Advanced)

Workflow ID `MiniMaxH3UnifiedCastT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Unified Cast / 统一角色表 (Advanced) · wiring diagram](../docs-cn/art/node-337.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cast_json` | `STRING` | Text |
| Required | `strict_identity` | `BOOLEAN` | Boolean |
| Output 1 | `cast` | `H3_T8_UNIFIED_CAST` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-338"></a>

### T8 Context IR Prompt Compiler / IR提示词编译 (Advanced)

Workflow ID `MiniMaxH3ContextIRPromptCompilerT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![T8 Context IR Prompt Compiler / IR提示词编译 (Advanced) · wiring diagram](../docs-cn/art/node-338.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `aspect_ratio` | `STRING` | Text |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `context_ir` | `H3_T8_CONTEXT_IR` | — |
| Required | `duration_seconds` | `FLOAT` | Float |
| Required | `prompt` | `STRING` | Text |
| Required | `strict_exact_dialogue` | `BOOLEAN` | Boolean |
| Optional | `cast` | `H3_T8_UNIFIED_CAST` | — |
| Optional | `cast_ids` | `STRING` | Text |
| Optional | `dialogue` | `STRING` | Text |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| Output 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `audio_prompt` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-339"></a>

### T8 Context IR Provider / 参考语义理解 (Advanced)

Workflow ID `MiniMaxH3ContextIRProviderT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![T8 Context IR Provider / 参考语义理解 (Advanced) · wiring diagram](../docs-cn/art/node-339.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key_env` | `STRING` | Text |
| Required | `confirm_external_upload` | `BOOLEAN` | Boolean |
| Required | `creative_brief` | `STRING` | Text |
| Required | `endpoint` | `STRING` | Text |
| Required | `jpeg_quality` | `INT` | 30 to 95 |
| Required | `local_context_ir_json` | `STRING` | Text |
| Required | `maximum_image_edge` | `INT` | 128 to 2048 |
| Required | `maximum_response_bytes` | `INT` | 4096 to 4194304 |
| Required | `maximum_visual_frames` | `INT` | 1 to 32 |
| Required | `provider_mode` | `COMBO` | Dropdown |
| Required | `provider_model` | `STRING` | Text |
| Required | `timeout_seconds` | `FLOAT` | 1.0 to 600.0 |
| Optional | `audio_transcript` | `STRING` | Text |
| Optional | `exact_dialogue` | `STRING` | Text |
| Optional | `reference_images` | `IMAGE` | Image batch |
| Output 1 | `context_ir` | `H3_T8_CONTEXT_IR` | — |
| Output 2 | `context_ir_json` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-340"></a>

### T8 Video Prompt Compiler / 多后端提示词编译 (Advanced)

Workflow ID `MiniMaxH3PromptCompilerT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![T8 Video Prompt Compiler / 多后端提示词编译 (Advanced) · wiring diagram](../docs-cn/art/node-340.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `aspect_ratio` | `STRING` | Text |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `duration_seconds` | `FLOAT` | Float |
| Required | `prompt` | `STRING` | Text |
| Required | `strict_exact_dialogue` | `BOOLEAN` | Boolean |
| Optional | `cast` | `H3_T8_UNIFIED_CAST` | — |
| Optional | `cast_ids` | `STRING` | Text |
| Optional | `creative_brief_json` | `STRING` | Text |
| Optional | `dialogue` | `STRING` | Text |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `sound_canvas` | `H3_T8_SOUND_CANVAS` | — |
| Output 1 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `negative_prompt` | `STRING` | Text |
| Output 4 | `audio_prompt` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-33.md) · [Next](ports-35.md)
