# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3LowVRAMAttentionT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Low VRAM Attention / 低显存注意力 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `head_chunks` | `INT` | 1 to 56 |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-142"></a>

### MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced)

Workflow ID `MiniMaxH3ActivationChunkT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced) · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `block_end` | `INT` | 0 to 49 |
| Required | `block_start` | `INT` | 0 to 49 |
| Required | `chunk_rows` | `INT` | 16 to 65536 |
| Required | `expected_height` | `INT` | 32 to 16384 |
| Required | `expected_length` | `INT` | Integer |
| Required | `expected_single_image_references` | `INT` | 0 to 32 |
| Required | `expected_width` | `INT` | 32 to 16384 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `preserve_short_path` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-143"></a>

### MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced)

Workflow ID `MiniMaxH3TrajectoryCheckpointLoadT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced) · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_path` | `STRING` | Connected input |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `checkpoint_latent` | `LATENT` | Latent samples |
| Output 2 | `remaining_sigmas` | `SIGMAS` | Sigma schedule |
| Output 3 | `report_json` | `STRING` | Text |
| Output 4 | `resume_noise` | `NOISE` | — |

This node can serve as a workflow output.

<a name="node-144"></a>

### MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced)

Workflow ID `MiniMaxH3TrajectoryCheckpointSaveT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced) · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_name` | `STRING` | Text |
| Required | `confirm_save` | `BOOLEAN` | Boolean |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `trajectory_contract` | `H3_T8_TRAJECTORY_PROBE` | — |
| Output 1 | `checkpoint_path` | `STRING` | Text |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-145"></a>

### MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced)

Workflow ID `MiniMaxH3TrajectoryProbeT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced) · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `maximum_checkpoint_mib` | `FLOAT` | 1.0 to 65536.0 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise_seed` | `INT` | Integer |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `split_step` | `INT` | 1 to 9999 |
| Output 1 | `trajectory_contract` | `H3_T8_TRAJECTORY_PROBE` | — |
| Output 2 | `high_sigmas` | `SIGMAS` | Sigma schedule |
| Output 3 | `low_sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |
| Output 5 | `trajectory_model` | `MODEL` | Diffusion model |

<a name="node-146"></a>

### MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced)

Workflow ID `MiniMaxH3VRAMPolicyT8Advanced` · Menu `T8/MiniMax H3/Models/Experimental`

![MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced) · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `block_when_commit_below_gate` | `BOOLEAN` | Boolean |
| Required | `clean_before_load` | `BOOLEAN` | Boolean |
| Required | `external_margin_gib` | `FLOAT` | 0.0 to 8.0 |
| Required | `fixed_total_reserved_gib` | `FLOAT` | 0.0 to 16.0 |
| Required | `maximum_reserved_gib` | `FLOAT` | 0.25 to 16.0 |
| Required | `minimum_commit_headroom_gib` | `FLOAT` | 0.0 to 512.0 |
| Required | `minimum_current_headroom_mib` | `FLOAT` | 0.0 to 16384.0 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `policy_epoch` | `INT` | Integer |
| Required | `require_dynamic_vram` | `BOOLEAN` | Boolean |
| Output 1 | `vram_policy` | `H3_T8_VRAM_POLICY` | — |
| Output 2 | `current_gate_pass` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-147"></a>

### MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8)

Workflow ID `MiniMaxH3SafeAVSaveT8Advanced` · Menu `T8/MiniMax H3/Output/Advanced`

![MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-148"></a>

### MiniMax H3 Forward Sync Optimization (T8 Advanced)

Workflow ID `MiniMaxH3ForwardSyncOptimizationT8Advanced` · Menu `T8/MiniMax H3/Performance/Advanced`

![MiniMax H3 Forward Sync Optimization (T8 Advanced) · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-149"></a>

### MiniMax H3 OpenVDN Execution Plan (Advanced/T8)

Workflow ID `MiniMaxH3VDNExecutionPlanT8Advanced` · Menu `T8/MiniMax H3/Performance/Advanced`

![MiniMax H3 OpenVDN Execution Plan (Advanced/T8) · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-150"></a>

### MiniMax H3 OpenVDN Model Composer (Advanced/T8)

Workflow ID `MiniMaxH3VDNModelComposerT8Advanced` · Menu `T8/MiniMax H3/Performance/Advanced`

![MiniMax H3 OpenVDN Model Composer (Advanced/T8) · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_structural_base` | `BOOLEAN` | Boolean |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `stage` | `COMBO` | Dropdown |
| Required | `vdn_root` | `COMBO` | Dropdown |
| Required | `verify_hashes` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
