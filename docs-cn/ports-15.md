# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Low VRAM Attention / 低显存注意力 (Advanced EXP/T8)](#node-141) | `MiniMaxH3LowVRAMAttentionT8Advanced` | 2 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced)](#node-142) | `MiniMaxH3ActivationChunkT8Advanced` | 10 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced)](#node-143) | `MiniMaxH3TrajectoryCheckpointLoadT8Advanced` | 4 / 0 | `LATENT` · `SIGMAS` · `STRING` … |
| [MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced)](#node-144) | `MiniMaxH3TrajectoryCheckpointSaveT8Advanced` | 4 / 0 | `STRING` |
| [MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced)](#node-145) | `MiniMaxH3TrajectoryProbeT8Advanced` | 7 / 0 | `H3_T8_TRAJECTORY_PROBE` · `SIGMAS` · `STRING` … |
| [MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced)](#node-146) | `MiniMaxH3VRAMPolicyT8Advanced` | 10 / 0 | `H3_T8_VRAM_POLICY` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8)](#node-147) | `MiniMaxH3SafeAVSaveT8Advanced` | 4 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Forward Sync Optimization (T8 Advanced)](#node-148) | `MiniMaxH3ForwardSyncOptimizationT8Advanced` | 1 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 OpenVDN Execution Plan (Advanced/T8)](#node-149) | `MiniMaxH3VDNExecutionPlanT8Advanced` | 2 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 OpenVDN Model Composer (Advanced/T8)](#node-150) | `MiniMaxH3VDNModelComposerT8Advanced` | 5 / 0 | `MODEL` · `STRING` |

<a name="node-141"></a>

### MiniMax H3 Low VRAM Attention / 低显存注意力 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LowVRAMAttentionT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Low VRAM Attention / 低显存注意力 (Advanced EXP/T8)"]
    A["head_chunks · INT<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `head_chunks` | `INT` | 1 ～ 56 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-142"></a>

### MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced)

工作流标识 `MiniMaxH3ActivationChunkT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced)"]
    A["block_end · INT<br/>block_start · INT<br/>chunk_rows · INT<br/>expected_height · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `block_end` | `INT` | 0 ～ 49 |
| 必填 | `block_start` | `INT` | 0 ～ 49 |
| 必填 | `chunk_rows` | `INT` | 16 ～ 65536 |
| 必填 | `expected_height` | `INT` | 32 ～ 16384 |
| 必填 | `expected_length` | `INT` | 整数 |
| 必填 | `expected_single_image_references` | `INT` | 0 ～ 32 |
| 必填 | `expected_width` | `INT` | 32 ～ 16384 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `preserve_short_path` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-143"></a>

### MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced)

工作流标识 `MiniMaxH3TrajectoryCheckpointLoadT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced)"]
    A["checkpoint_path · STRING<br/>model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["checkpoint_latent · LATENT<br/>remaining_sigmas · SIGMAS<br/>report_json · STRING<br/>resume_noise · NOISE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_path` | `STRING` | 接线输入 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `checkpoint_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `remaining_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `report_json` | `STRING` | 文本 |
| 输出 4 | `resume_noise` | `NOISE` | — |

可作为工作流执行终点。

<a name="node-144"></a>

### MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced)

工作流标识 `MiniMaxH3TrajectoryCheckpointSaveT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced)"]
    A["checkpoint_name · STRING<br/>confirm_save · BOOLEAN<br/>latent · LATENT<br/>trajectory_contract · H3_T8_TRAJECTORY_PROBE"] -->|必填| N
    N -->|输出| Z["checkpoint_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_name` | `STRING` | 文本 |
| 必填 | `confirm_save` | `BOOLEAN` | 布尔值 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `trajectory_contract` | `H3_T8_TRAJECTORY_PROBE` | — |
| 输出 1 | `checkpoint_path` | `STRING` | 文本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-145"></a>

### MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced)

工作流标识 `MiniMaxH3TrajectoryProbeT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced)"]
    A["av_latent · LATENT<br/>maximum_checkpoint_mib · FLOAT<br/>model · MODEL<br/>noise_seed · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["trajectory_contract · H3_T8_TRAJECTORY_PROBE<br/>high_sigmas · SIGMAS<br/>low_sigmas · SIGMAS<br/>report_json · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `maximum_checkpoint_mib` | `FLOAT` | 1.0 ～ 65536.0 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `split_step` | `INT` | 1 ～ 9999 |
| 输出 1 | `trajectory_contract` | `H3_T8_TRAJECTORY_PROBE` | — |
| 输出 2 | `high_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `low_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |
| 输出 5 | `trajectory_model` | `MODEL` | 扩散模型 |

<a name="node-146"></a>

### MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced)

工作流标识 `MiniMaxH3VRAMPolicyT8Advanced`　·　菜单 `T8/MiniMax H3/Models/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced)"]
    A["block_when_commit_below_gate · BOOLEAN<br/>clean_before_load · BOOLEAN<br/>external_margin_gib · FLOAT<br/>fixed_total_reserved_gib · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["vram_policy · H3_T8_VRAM_POLICY<br/>current_gate_pass · BOOLEAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `block_when_commit_below_gate` | `BOOLEAN` | 布尔值 |
| 必填 | `clean_before_load` | `BOOLEAN` | 布尔值 |
| 必填 | `external_margin_gib` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `fixed_total_reserved_gib` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `maximum_reserved_gib` | `FLOAT` | 0.25 ～ 16.0 |
| 必填 | `minimum_commit_headroom_gib` | `FLOAT` | 0.0 ～ 512.0 |
| 必填 | `minimum_current_headroom_mib` | `FLOAT` | 0.0 ～ 16384.0 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `policy_epoch` | `INT` | 整数 |
| 必填 | `require_dynamic_vram` | `BOOLEAN` | 布尔值 |
| 输出 1 | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| 输出 2 | `current_gate_pass` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-147"></a>

### MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8)

工作流标识 `MiniMaxH3SafeAVSaveT8Advanced`　·　菜单 `T8/MiniMax H3/Output/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8)"]
    A["audio · AUDIO<br/>crf · INT<br/>filename_prefix · STRING<br/>images · IMAGE"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

<a name="node-148"></a>

### MiniMax H3 Forward Sync Optimization (T8 Advanced)

工作流标识 `MiniMaxH3ForwardSyncOptimizationT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Forward Sync Optimization (T8 Advanced)"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-149"></a>

### MiniMax H3 OpenVDN Execution Plan (Advanced/T8)

工作流标识 `MiniMaxH3VDNExecutionPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 OpenVDN Execution Plan (Advanced/T8)"]
    A["av_latent · LATENT<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-150"></a>

### MiniMax H3 OpenVDN Model Composer (Advanced/T8)

工作流标识 `MiniMaxH3VDNModelComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 OpenVDN Model Composer (Advanced/T8)"]
    A["allow_structural_base · BOOLEAN<br/>model · MODEL<br/>stage · COMBO<br/>vdn_root · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_structural_base` | `BOOLEAN` | 布尔值 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `stage` | `COMBO` | 下拉选项 |
| 必填 | `vdn_root` | `COMBO` | 下拉选项 |
| 必填 | `verify_hashes` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
