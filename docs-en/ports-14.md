# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 LoRA Compatibility Loader (Advanced/T8)](#node-131) | `MiniMaxH3LoRACompatibilityLoaderT8Advanced` | 3 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8)](#node-132) | `MiniMaxH3ResidencyStrategyT8Advanced` | 2 / 2 | `H3_T8_VRAM_POLICY` · `FLOAT` · `BOOLEAN` … |
| [MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8)](#node-133) | `MiniMaxH3ChunkFeedForwardT8Advanced` | 3 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Environment Audit / 环境兼容审计 (Advanced)](#node-134) | `MiniMaxH3EnvironmentAuditT8Advanced` | 14 / 2 | `BOOLEAN` · `STRING` |
| [MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced)](#node-135) | `MiniMaxH3ExternalBlockSwapBridgeT8Advanced` | 12 / 0 | `MINIMAX_H3_SWAP` · `STRING` |
| [MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced)](#node-136) | `MiniMaxH3HybridArtifactBuilderT8Advanced` | 1 / 0 | `H3_T8_HYBRID_ARTIFACT` · `STRING` |
| [MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced)](#node-137) | `MiniMaxH3HybridArtifactMaintenanceT8Advanced` | 5 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced)](#node-138) | `MiniMaxH3HybridCompatibilityAuditT8Advanced` | 5 / 1 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced)](#node-139) | `MiniMaxH3HybridModelLoaderT8Advanced` | 3 / 2 | `MODEL` · `STRING` |
| [MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced)](#node-140) | `MiniMaxH3HybridPairInspectorT8Advanced` | 4 / 1 | `H3_T8_HYBRID_PLAN` · `BOOLEAN` · `STRING` |

<a name="node-131"></a>

### MiniMax H3 LoRA Compatibility Loader (Advanced/T8)

Workflow ID `MiniMaxH3LoRACompatibilityLoaderT8Advanced` · Menu `T8/MiniMax H3/Model/Advanced`

![MiniMax H3 LoRA Compatibility Loader (Advanced/T8) · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength_model` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-132"></a>

### MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8)

Workflow ID `MiniMaxH3ResidencyStrategyT8Advanced` · Menu `T8/MiniMax H3/Models/Advanced`

![MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `policy_epoch` | `INT` | Integer |
| Required | `strategy` | `COMBO` | Dropdown |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| Output 2 | `recommended_reserve_gib` | `FLOAT` | Float |
| Output 3 | `current_gate_pass` | `BOOLEAN` | Boolean |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-133"></a>

### MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkFeedForwardT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chunks` | `INT` | 1 to 64 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seq_threshold` | `INT` | 256 to 262144 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-134"></a>

### MiniMax H3 Environment Audit / 环境兼容审计 (Advanced)

Workflow ID `MiniMaxH3EnvironmentAuditT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Environment Audit / 环境兼容审计 (Advanced) · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `attention_backend` | `COMBO` | Dropdown |
| Required | `cache_backend` | `COMBO` | Dropdown |
| Required | `decode_mode` | `COMBO` | Dropdown |
| Required | `dynamic_vram_mode` | `COMBO` | Dropdown |
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Integer |
| Required | `middle_keyframe_count` | `INT` | 0 to 32 |
| Required | `minimum_current_headroom_mib` | `FLOAT` | 0.0 to 65536.0 |
| Required | `model_family` | `COMBO` | Dropdown |
| Required | `model_precision` | `COMBO` | Dropdown |
| Required | `reference_media_count` | `INT` | 0 to 32 |
| Required | `width` | `INT` | 32 to 16384 |
| Required | `workload_profile` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `no_known_blocker` | `BOOLEAN` | Boolean |
| Output 2 | `status` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-135"></a>

### MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced)

Workflow ID `MiniMaxH3ExternalBlockSwapBridgeT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced) · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `auto_vram` | `BOOLEAN` | Boolean |
| Required | `block_to_swap` | `INT` | 0 to 50 |
| Required | `disk_workers` | `INT` | 1 to 16 |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `hot_blocks` | `INT` | 0 to 50 |
| Required | `offload_dit` | `BOOLEAN` | Boolean |
| Required | `pin_memory` | `BOOLEAN` | Boolean |
| Required | `prefetch` | `BOOLEAN` | Boolean |
| Required | `prefetch_count` | `INT` | 1 to 8 |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `require_external_runtime` | `BOOLEAN` | Boolean |
| Required | `vram_reserve_mb` | `FLOAT` | 0.0 to 131072.0 |
| Output 1 | `block_swap_args` | `MINIMAX_H3_SWAP` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-136"></a>

### MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced)

Workflow ID `MiniMaxH3HybridArtifactBuilderT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced) · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| Output 1 | `hybrid_artifact` | `H3_T8_HYBRID_ARTIFACT` | — |
| Output 2 | `artifact_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-137"></a>

### MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced)

Workflow ID `MiniMaxH3HybridArtifactMaintenanceT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced) · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `action` | `COMBO` | Dropdown |
| Required | `confirm_action` | `BOOLEAN` | Boolean |
| Required | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| Required | `operation_epoch` | `INT` | Integer |
| Required | `stale_after_minutes` | `FLOAT` | 1.0 to 10080.0 |
| Output 1 | `mutation_performed` | `BOOLEAN` | Boolean |
| Output 2 | `artifact_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-138"></a>

### MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced)

Workflow ID `MiniMaxH3HybridCompatibilityAuditT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced) · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `minimum_commit_headroom_gib` | `FLOAT` | 0.0 to 1024.0 |
| Required | `minimum_current_headroom_mib` | `FLOAT` | 0.0 to 65536.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `require_applied_vram_policy` | `BOOLEAN` | Boolean |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `compatible` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-139"></a>

### MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced)

Workflow ID `MiniMaxH3HybridModelLoaderT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced) · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `quality_base` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Optional | `hybrid_artifact` | `H3_T8_HYBRID_ARTIFACT` | — |
| Optional | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-140"></a>

### MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced)

Workflow ID `MiniMaxH3HybridPairInspectorT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced) · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `profile` | `COMBO` | Dropdown |
| Required | `quality_base` | `COMBO` | Dropdown |
| Required | `reference_overlay` | `COMBO` | Dropdown |
| Required | `verification` | `COMBO` | Dropdown |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Output 1 | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| Output 2 | `compatible` | `BOOLEAN` | Boolean |
| Output 3 | `report` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
