# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-31.md) · [Next](ports-33.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Reference Image Edit (EXP/T8)](#node-311) | `MiniMaxH3StillConditioningT8` | 12 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Still Decode (EXP/T8)](#node-312) | `MiniMaxH3StillDecodeT8` | 4 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Still Preflight (EXP/T8)](#node-313) | `MiniMaxH3StillPreflightT8` | 6 / 4 | `BOOLEAN` · `INT` · `STRING` |
| [曜石导演台 / Obsidian Director D1 (T8)](#node-314) | `MiniMaxH3DirectorProjectT8` | 2 / 0 | `STRING` · `INT` |
| [MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8)](#node-315) | `MiniMaxH3CreatorArtifactQuarantineT8Advanced` | 7 / 0 | `H3_T8_CREATOR_QUARANTINE_MANIFEST` · `STRING` · `INT` |
| [MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8)](#node-316) | `MiniMaxH3CreatorRetentionPlanT8Advanced` | 2 / 1 | `H3_T8_CREATOR_RETENTION_PLAN` · `STRING` |
| [MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8)](#node-317) | `MiniMaxH3CreatorResumePlanT8Advanced` | 1 / 1 | `H3_T8_CREATOR_RESUME_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8)](#node-318) | `MiniMaxH3CreatorRunReceiptT8Advanced` | 9 / 1 | `H3_T8_CREATOR_RUN_LEDGER` · `STRING` |
| [MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8)](#node-319) | `MiniMaxH3CreatorSegmentCacheT8Advanced` | 8 / 0 | `H3_T8_CREATOR_SEGMENT_CACHE_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8)](#node-320) | `MiniMaxH3CreatorShotOverrideT8Advanced` | 12 / 1 | `H3_T8_CREATOR_EDIT_PLAN` · `STRING` |

<a name="node-311"></a>

### MiniMax H3 Reference Image Edit (EXP/T8)

Workflow ID `MiniMaxH3StillConditioningT8` · Menu `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Reference Image Edit (EXP/T8) · wiring diagram](../docs-cn/art/node-311.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_target` | `COMBO` | Dropdown |
| Required | `canvas_mode` | `COMBO` | Dropdown |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `edit_image` | `IMAGE` | Image batch |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `prompt` | `STRING` | Text |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `target_mode` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `av_latent` | `LATENT` | Latent samples |
| Output 3 | `conditioned_prompt` | `STRING` | Text |
| Output 4 | `media_map_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-312"></a>

### MiniMax H3 Still Decode (EXP/T8)

Workflow ID `MiniMaxH3StillDecodeT8` · Menu `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Still Decode (EXP/T8) · wiring diagram](../docs-cn/art/node-312.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `frame_index` | `INT` | Integer |
| Required | `frame_selection` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `candidate_frames` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-313"></a>

### MiniMax H3 Still Preflight (EXP/T8)

Workflow ID `MiniMaxH3StillPreflightT8` · Menu `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Still Preflight (EXP/T8) · wiring diagram](../docs-cn/art/node-313.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_target` | `COMBO` | Dropdown |
| Required | `canvas_mode` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `reference_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `target_mode` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `edit_image` | `IMAGE` | Image batch |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `video_vae` | `VAE` | VAE |
| Output 1 | `ready` | `BOOLEAN` | Boolean |
| Output 2 | `warning_count` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-314"></a>

### 曜石导演台 / Obsidian Director D1 (T8)

Workflow ID `MiniMaxH3DirectorProjectT8` · Menu `T8/MiniMax H3/Studio`

![曜石导演台 / Obsidian Director D1 (T8) · wiring diagram](../docs-cn/art/node-314.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `project_json` | `STRING` | Text |
| Required | `shot_id` | `STRING` | Text |
| Output 1 | `compiled_prompt` | `STRING` | Text |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `length` | `INT` | Integer |
| Output 5 | `media_map_json` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-315"></a>

### MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8)

Workflow ID `MiniMaxH3CreatorArtifactQuarantineT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-315.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action` | `COMBO` | Dropdown |
| Required | `confirm_action` | `BOOLEAN` | Boolean |
| Required | `execution_epoch` | `INT` | Integer |
| Required | `execution_manifest_json` | `STRING` | Text |
| Required | `expected_plan_hash` | `STRING` | Text |
| Required | `hash_chunk_megabytes` | `INT` | 1 to 64 |
| Required | `retention_plan` | `H3_T8_CREATOR_RETENTION_PLAN` | — |
| Output 1 | `execution_manifest` | `H3_T8_CREATOR_QUARANTINE_MANIFEST` | — |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `manifest_json` | `STRING` | Text |
| Output 4 | `file_count` | `INT` | Integer |
| Output 5 | `total_bytes` | `INT` | Integer |
| Output 6 | `receipt_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-316"></a>

### MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorRetentionPlanT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8) · wiring diagram](../docs-cn/art/node-316.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `confirm_artifact_paths_reviewed` | `BOOLEAN` | Boolean |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Optional | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| Output 1 | `retention_plan` | `H3_T8_CREATOR_RETENTION_PLAN` | — |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `keep_manifest_json` | `STRING` | Text |
| Output 4 | `proposed_delete_manifest_json` | `STRING` | Text |
| Output 5 | `summary` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-317"></a>

### MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorResumePlanT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8) · wiring diagram](../docs-cn/art/node-317.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Optional | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| Output 1 | `resume_plan` | `H3_T8_CREATOR_RESUME_PLAN` | — |
| Output 2 | `action` | `STRING` | Text |
| Output 3 | `run_position` | `INT` | Integer |
| Output 4 | `variant_index` | `INT` | Integer |
| Output 5 | `attempt_number` | `INT` | Integer |
| Output 6 | `summary` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-318"></a>

### MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorRunReceiptT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8) · wiring diagram](../docs-cn/art/node-318.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `artifact_manifest_json` | `STRING` | Text |
| Required | `attempt_number` | `INT` | 1 to 100000 |
| Required | `cache_observation` | `COMBO` | Dropdown |
| Required | `notes` | `STRING` | Text |
| Required | `outcome` | `COMBO` | Dropdown |
| Required | `prompt_id` | `STRING` | Text |
| Required | `run_position` | `INT` | 0 to 100000 |
| Required | `variant_index` | `INT` | 0 to 63 |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Optional | `previous_ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| Output 1 | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| Output 2 | `event_json` | `STRING` | Text |
| Output 3 | `ledger_json` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-319"></a>

### MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8)

Workflow ID `MiniMaxH3CreatorSegmentCacheT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-319.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cache_index_json` | `STRING` | Text |
| Required | `effect_plan_json` | `STRING` | Text |
| Required | `lora_contract_json` | `STRING` | Text |
| Required | `maximum_cache_gib` | `FLOAT` | 0.1 to 2048.0 |
| Required | `maximum_entries` | `INT` | 1 to 100000 |
| Required | `model_contract_json` | `STRING` | Text |
| Required | `sampling_contract_json` | `STRING` | Text |
| Required | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| Output 1 | `cache_plan` | `H3_T8_CREATOR_SEGMENT_CACHE_PLAN` | — |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `hit_count` | `INT` | Integer |
| Output 4 | `invalid_count` | `INT` | Integer |
| Output 5 | `proposed_quarantine_count` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-320"></a>

### MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8)

Workflow ID `MiniMaxH3CreatorShotOverrideT8Advanced` · Menu `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8) · wiring diagram](../docs-cn/art/node-320.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `compiled_prompt_override` | `STRING` | Text |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `hold_frames` | `INT` | Integer |
| Required | `hold_policy` | `COMBO` | Dropdown |
| Required | `media_roles_json` | `STRING` | Text |
| Required | `retention_policy` | `COMBO` | Dropdown |
| Required | `seed_override` | `INT` | Integer |
| Required | `shot_index` | `INT` | 0 to 100000 |
| Required | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| Required | `use_seed_override` | `BOOLEAN` | Boolean |
| Required | `variant_count` | `INT` | 1 to 64 |
| Required | `variant_seed_stride` | `INT` | Integer |
| Optional | `previous_edits` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| Output 1 | `edit_plan` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| Output 2 | `edit_plan_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-31.md) · [Next](ports-33.md)
