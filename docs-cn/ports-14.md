# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3LoRACompatibilityLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/Model/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 LoRA Compatibility Loader (Advanced/T8)"]
    A["lora_name · COMBO<br/>model · MODEL<br/>strength_model · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength_model` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-132"></a>

### MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8)

工作流标识 `MiniMaxH3ResidencyStrategyT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8)"]
    A["policy_epoch · INT<br/>strategy · COMBO"] -->|必填| N
    B["clip · CLIP<br/>model · MODEL"] -->|可选| N
    N -->|输出| Z["vram_policy · H3_T8_VRAM_POLICY<br/>recommended_reserve_gib · FLOAT<br/>current_gate_pass · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `policy_epoch` | `INT` | 整数 |
| 必填 | `strategy` | `COMBO` | 下拉选项 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| 输出 2 | `recommended_reserve_gib` | `FLOAT` | 浮点数 |
| 输出 3 | `current_gate_pass` | `BOOLEAN` | 布尔值 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-133"></a>

### MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkFeedForwardT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8)"]
    A["chunks · INT<br/>model · MODEL<br/>seq_threshold · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chunks` | `INT` | 1 ～ 64 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seq_threshold` | `INT` | 256 ～ 262144 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-134"></a>

### MiniMax H3 Environment Audit / 环境兼容审计 (Advanced)

工作流标识 `MiniMaxH3EnvironmentAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Environment Audit / 环境兼容审计 (Advanced)"]
    A["attention_backend · COMBO<br/>cache_backend · COMBO<br/>decode_mode · COMBO<br/>dynamic_vram_mode · COMBO<br/>另有 10 项"] -->|必填| N
    B["model · MODEL<br/>positive · CONDITIONING"] -->|可选| N
    N -->|输出| Z["no_known_blocker · BOOLEAN<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `attention_backend` | `COMBO` | 下拉选项 |
| 必填 | `cache_backend` | `COMBO` | 下拉选项 |
| 必填 | `decode_mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic_vram_mode` | `COMBO` | 下拉选项 |
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `middle_keyframe_count` | `INT` | 0 ～ 32 |
| 必填 | `minimum_current_headroom_mib` | `FLOAT` | 0.0 ～ 65536.0 |
| 必填 | `model_family` | `COMBO` | 下拉选项 |
| 必填 | `model_precision` | `COMBO` | 下拉选项 |
| 必填 | `reference_media_count` | `INT` | 0 ～ 32 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 必填 | `workload_profile` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `no_known_blocker` | `BOOLEAN` | 布尔值 |
| 输出 2 | `status` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-135"></a>

### MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced)

工作流标识 `MiniMaxH3ExternalBlockSwapBridgeT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced)"]
    A["auto_vram · BOOLEAN<br/>block_to_swap · INT<br/>disk_workers · INT<br/>dtype · COMBO<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["block_swap_args · MINIMAX_H3_SWAP<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `auto_vram` | `BOOLEAN` | 布尔值 |
| 必填 | `block_to_swap` | `INT` | 0 ～ 50 |
| 必填 | `disk_workers` | `INT` | 1 ～ 16 |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `hot_blocks` | `INT` | 0 ～ 50 |
| 必填 | `offload_dit` | `BOOLEAN` | 布尔值 |
| 必填 | `pin_memory` | `BOOLEAN` | 布尔值 |
| 必填 | `prefetch` | `BOOLEAN` | 布尔值 |
| 必填 | `prefetch_count` | `INT` | 1 ～ 8 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `require_external_runtime` | `BOOLEAN` | 布尔值 |
| 必填 | `vram_reserve_mb` | `FLOAT` | 0.0 ～ 131072.0 |
| 输出 1 | `block_swap_args` | `MINIMAX_H3_SWAP` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-136"></a>

### MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced)

工作流标识 `MiniMaxH3HybridArtifactBuilderT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced)"]
    A["hybrid_plan · H3_T8_HYBRID_PLAN"] -->|必填| N
    N -->|输出| Z["hybrid_artifact · H3_T8_HYBRID_ARTIFACT<br/>artifact_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| 输出 1 | `hybrid_artifact` | `H3_T8_HYBRID_ARTIFACT` | — |
| 输出 2 | `artifact_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-137"></a>

### MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced)

工作流标识 `MiniMaxH3HybridArtifactMaintenanceT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced)"]
    A["action · COMBO<br/>confirm_action · BOOLEAN<br/>hybrid_plan · H3_T8_HYBRID_PLAN<br/>operation_epoch · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["mutation_performed · BOOLEAN<br/>artifact_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `action` | `COMBO` | 下拉选项 |
| 必填 | `confirm_action` | `BOOLEAN` | 布尔值 |
| 必填 | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| 必填 | `operation_epoch` | `INT` | 整数 |
| 必填 | `stale_after_minutes` | `FLOAT` | 1.0 ～ 10080.0 |
| 输出 1 | `mutation_performed` | `BOOLEAN` | 布尔值 |
| 输出 2 | `artifact_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-138"></a>

### MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced)

工作流标识 `MiniMaxH3HybridCompatibilityAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced)"]
    A["enforcement · COMBO<br/>minimum_commit_headroom_gib · FLOAT<br/>minimum_current_headroom_mib · FLOAT<br/>model · MODEL<br/>另有 1 项"] -->|必填| N
    B["positive · CONDITIONING"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>compatible · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `minimum_commit_headroom_gib` | `FLOAT` | 0.0 ～ 1024.0 |
| 必填 | `minimum_current_headroom_mib` | `FLOAT` | 0.0 ～ 65536.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `require_applied_vram_policy` | `BOOLEAN` | 布尔值 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `compatible` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-139"></a>

### MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced)

工作流标识 `MiniMaxH3HybridModelLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced)"]
    A["mode · COMBO<br/>quality_base · COMBO<br/>weight_dtype · COMBO"] -->|必填| N
    B["hybrid_artifact · H3_T8_HYBRID_ARTIFACT<br/>vram_policy · H3_T8_VRAM_POLICY"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `quality_base` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 可选 | `hybrid_artifact` | `H3_T8_HYBRID_ARTIFACT` | — |
| 可选 | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-140"></a>

### MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced)

工作流标识 `MiniMaxH3HybridPairInspectorT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced)"]
    A["profile · COMBO<br/>quality_base · COMBO<br/>reference_overlay · COMBO<br/>verification · COMBO"] -->|必填| N
    B["positive · CONDITIONING"] -->|可选| N
    N -->|输出| Z["hybrid_plan · H3_T8_HYBRID_PLAN<br/>compatible · BOOLEAN<br/>report · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `quality_base` | `COMBO` | 下拉选项 |
| 必填 | `reference_overlay` | `COMBO` | 下拉选项 |
| 必填 | `verification` | `COMBO` | 下拉选项 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 1 | `hybrid_plan` | `H3_T8_HYBRID_PLAN` | — |
| 输出 2 | `compatible` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
