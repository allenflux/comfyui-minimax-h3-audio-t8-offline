# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-31.md)　·　[下一页](ports-33.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3StillConditioningT8`　·　菜单 `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Reference Image Edit (EXP/T8) · 接线图](art/node-311.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_target` | `COMBO` | 下拉选项 |
| 必填 | `canvas_mode` | `COMBO` | 下拉选项 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `edit_image` | `IMAGE` | 图像批次 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `target_mode` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 3 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 4 | `media_map_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-312"></a>

### MiniMax H3 Still Decode (EXP/T8)

工作流标识 `MiniMaxH3StillDecodeT8`　·　菜单 `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Still Decode (EXP/T8) · 接线图](art/node-312.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `frame_index` | `INT` | 整数 |
| 必填 | `frame_selection` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `candidate_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-313"></a>

### MiniMax H3 Still Preflight (EXP/T8)

工作流标识 `MiniMaxH3StillPreflightT8`　·　菜单 `T8/MiniMax H3/Still/Experimental`

![MiniMax H3 Still Preflight (EXP/T8) · 接线图](art/node-313.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_target` | `COMBO` | 下拉选项 |
| 必填 | `canvas_mode` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `reference_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `target_mode` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `edit_image` | `IMAGE` | 图像批次 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 2 | `warning_count` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-314"></a>

### 曜石导演台 / Obsidian Director D1 (T8)

工作流标识 `MiniMaxH3DirectorProjectT8`　·　菜单 `T8/MiniMax H3/Studio`

![曜石导演台 / Obsidian Director D1 (T8) · 接线图](art/node-314.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `project_json` | `STRING` | 文本 |
| 必填 | `shot_id` | `STRING` | 文本 |
| 输出 1 | `compiled_prompt` | `STRING` | 文本 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `length` | `INT` | 整数 |
| 输出 5 | `media_map_json` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-315"></a>

### MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8)

工作流标识 `MiniMaxH3CreatorArtifactQuarantineT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8) · 接线图](art/node-315.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `confirm_action` | `BOOLEAN` | 布尔值 |
| 必填 | `execution_epoch` | `INT` | 整数 |
| 必填 | `execution_manifest_json` | `STRING` | 文本 |
| 必填 | `expected_plan_hash` | `STRING` | 文本 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `retention_plan` | `H3_T8_CREATOR_RETENTION_PLAN` | — |
| 输出 1 | `execution_manifest` | `H3_T8_CREATOR_QUARANTINE_MANIFEST` | — |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `manifest_json` | `STRING` | 文本 |
| 输出 4 | `file_count` | `INT` | 整数 |
| 输出 5 | `total_bytes` | `INT` | 整数 |
| 输出 6 | `receipt_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-316"></a>

### MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorRetentionPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8) · 接线图](art/node-316.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `confirm_artifact_paths_reviewed` | `BOOLEAN` | 布尔值 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 可选 | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| 输出 1 | `retention_plan` | `H3_T8_CREATOR_RETENTION_PLAN` | — |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `keep_manifest_json` | `STRING` | 文本 |
| 输出 4 | `proposed_delete_manifest_json` | `STRING` | 文本 |
| 输出 5 | `summary` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-317"></a>

### MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorResumePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8) · 接线图](art/node-317.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 可选 | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| 输出 1 | `resume_plan` | `H3_T8_CREATOR_RESUME_PLAN` | — |
| 输出 2 | `action` | `STRING` | 文本 |
| 输出 3 | `run_position` | `INT` | 整数 |
| 输出 4 | `variant_index` | `INT` | 整数 |
| 输出 5 | `attempt_number` | `INT` | 整数 |
| 输出 6 | `summary` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-318"></a>

### MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorRunReceiptT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8) · 接线图](art/node-318.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `artifact_manifest_json` | `STRING` | 文本 |
| 必填 | `attempt_number` | `INT` | 1 ～ 100000 |
| 必填 | `cache_observation` | `COMBO` | 下拉选项 |
| 必填 | `notes` | `STRING` | 文本 |
| 必填 | `outcome` | `COMBO` | 下拉选项 |
| 必填 | `prompt_id` | `STRING` | 文本 |
| 必填 | `run_position` | `INT` | 0 ～ 100000 |
| 必填 | `variant_index` | `INT` | 0 ～ 63 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 可选 | `previous_ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| 输出 1 | `ledger` | `H3_T8_CREATOR_RUN_LEDGER` | — |
| 输出 2 | `event_json` | `STRING` | 文本 |
| 输出 3 | `ledger_json` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-319"></a>

### MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8)

工作流标识 `MiniMaxH3CreatorSegmentCacheT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8) · 接线图](art/node-319.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cache_index_json` | `STRING` | 文本 |
| 必填 | `effect_plan_json` | `STRING` | 文本 |
| 必填 | `lora_contract_json` | `STRING` | 文本 |
| 必填 | `maximum_cache_gib` | `FLOAT` | 0.1 ～ 2048.0 |
| 必填 | `maximum_entries` | `INT` | 1 ～ 100000 |
| 必填 | `model_contract_json` | `STRING` | 文本 |
| 必填 | `sampling_contract_json` | `STRING` | 文本 |
| 必填 | `workspace` | `H3_T8_CREATOR_WORKSPACE` | — |
| 输出 1 | `cache_plan` | `H3_T8_CREATOR_SEGMENT_CACHE_PLAN` | — |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `hit_count` | `INT` | 整数 |
| 输出 4 | `invalid_count` | `INT` | 整数 |
| 输出 5 | `proposed_quarantine_count` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-320"></a>

### MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8)

工作流标识 `MiniMaxH3CreatorShotOverrideT8Advanced`　·　菜单 `T8/MiniMax H3/Studio/Experimental`

![MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8) · 接线图](art/node-320.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `compiled_prompt_override` | `STRING` | 文本 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `hold_frames` | `INT` | 整数 |
| 必填 | `hold_policy` | `COMBO` | 下拉选项 |
| 必填 | `media_roles_json` | `STRING` | 文本 |
| 必填 | `retention_policy` | `COMBO` | 下拉选项 |
| 必填 | `seed_override` | `INT` | 整数 |
| 必填 | `shot_index` | `INT` | 0 ～ 100000 |
| 必填 | `timeline` | `H3_T8_STUDIO_TIMELINE` | — |
| 必填 | `use_seed_override` | `BOOLEAN` | 布尔值 |
| 必填 | `variant_count` | `INT` | 1 ～ 64 |
| 必填 | `variant_seed_stride` | `INT` | 整数 |
| 可选 | `previous_edits` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| 输出 1 | `edit_plan` | `H3_T8_CREATOR_EDIT_PLAN` | — |
| 输出 2 | `edit_plan_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-31.md)　·　[下一页](ports-33.md)
