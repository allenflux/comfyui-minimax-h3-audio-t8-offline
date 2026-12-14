# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 AV Sigma Tail Subdivision / 音画尾段细分 (Advanced)](#node-211) | `MiniMaxH3AVSigmaTailSubdivisionT8Advanced` | 13 / 0 | `SIGMAS` · `INT` · `STRING` |
| [MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced)](#node-212) | `MiniMaxH3AVTailDetailScheduleT8Advanced` | 6 / 0 | `SIGMAS` · `INT` · `STRING` |
| [MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced)](#node-213) | `MiniMaxH3DetailMixerSamplerT8Advanced` | 23 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Dynamic Guidance / 动态引导 (Advanced)](#node-214) | `MiniMaxH3DynamicCFGGuiderT8Advanced` | 14 / 1 | `GUIDER` · `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` · `STRING` |
| [MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced)](#node-215) | `MiniMaxH3DynamicGuidanceAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP)](#node-216) | `MiniMaxH3EnhanceAVideoBlockCacheComposerT8Advanced` | 8 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP)](#node-217) | `MiniMaxH3EnhanceAVideoLongVideoComposerT8Advanced` | 10 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP)](#node-218) | `MiniMaxH3EnhanceAVideoPromptRelayComposerT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + STG (Advanced EXP)](#node-219) | `MiniMaxH3EnhanceAVideoSTGComposerT8Advanced` | 14 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP)](#node-220) | `MiniMaxH3EnhanceAVideoSageComposerT8Advanced` | 10 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |

<a name="node-211"></a>

### MiniMax H3 AV Sigma Tail Subdivision / 音画尾段细分 (Advanced)

工作流标识 `MiniMaxH3AVSigmaTailSubdivisionT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 AV Sigma Tail Subdivision / 音画尾段细分 (Advanced)"]
    A["accept_turbo_schedule_ood · BOOLEAN<br/>end_progress · FLOAT<br/>extra_substeps · INT<br/>mode · COMBO<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS<br/>actual_nfe · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_turbo_schedule_ood` | `BOOLEAN` | 布尔值 |
| 必填 | `end_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `extra_substeps` | `INT` | 0 ～ 32 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `range_mode` | `COMBO` | 下拉选项 |
| 必填 | `sampling_route` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `spacing` | `COMBO` | 下拉选项 |
| 必填 | `start_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tail_intervals` | `INT` | 1 ～ 1000 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `actual_nfe` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-212"></a>

### MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced)

工作流标识 `MiniMaxH3AVTailDetailScheduleT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced)"]
    A["extra_tail_steps · INT<br/>profile · COMBO<br/>shift_audio · FLOAT<br/>shift_video · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS<br/>actual_nfe · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `extra_tail_steps` | `INT` | 0 ～ 8 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `spacing` | `COMBO` | 下拉选项 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `actual_nfe` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-213"></a>

### MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced)

工作流标识 `MiniMaxH3DetailMixerSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced)"]
    A["av_latent · LATENT<br/>bias · FLOAT<br/>bias_domain · COMBO<br/>bias_end_progress · FLOAT<br/>另有 19 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>actual_nfe · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `bias` | `FLOAT` | -0.5 ～ 0.0 |
| 必填 | `bias_domain` | `COMBO` | 下拉选项 |
| 必填 | `bias_end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `bias_start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `enable_model_time_bias` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_restart` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_stg` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_tail` | `BOOLEAN` | 布尔值 |
| 必填 | `extra_tail_steps` | `INT` | 0 ～ 8 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `restart_seed` | `INT` | 整数 |
| 必填 | `restart_steps` | `INT` | 0 ～ 8 |
| 必填 | `restart_video_sigma` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `stg_double_blocks` | `STRING` | 文本 |
| 必填 | `stg_end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `stg_scale` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `stg_start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tail_spacing` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `actual_nfe` | `INT` | 整数 |
| 输出 5 | `planned_joint_av_forwards` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-214"></a>

### MiniMax H3 Dynamic Guidance / 动态引导 (Advanced)

工作流标识 `MiniMaxH3DynamicCFGGuiderT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dynamic Guidance / 动态引导 (Advanced)"]
    A["accept_true_cfg_cost · BOOLEAN<br/>accept_turbo_guidance_ood · BOOLEAN<br/>curve · COMBO<br/>early_scale · FLOAT<br/>另有 10 项"] -->|必填| N
    B["negative · CONDITIONING"] -->|可选| N
    N -->|输出| Z["guider · GUIDER<br/>runtime · H3_T8_DYNAMIC_GUIDANCE_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_true_cfg_cost` | `BOOLEAN` | 布尔值 |
| 必填 | `accept_turbo_guidance_ood` | `BOOLEAN` | 布尔值 |
| 必填 | `curve` | `COMBO` | 下拉选项 |
| 必填 | `early_scale` | `FLOAT` | 0.8 ～ 1.2 |
| 必填 | `end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `late_scale` | `FLOAT` | 0.8 ～ 1.2 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `guider` | `GUIDER` | — |
| 输出 2 | `runtime` | `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-215"></a>

### MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced)

工作流标识 `MiniMaxH3DynamicGuidanceAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced)"]
    A["av_latent · LATENT<br/>runtime · H3_T8_DYNAMIC_GUIDANCE_RUNTIME"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `runtime` | `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-216"></a>

### MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoBlockCacheComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-217"></a>

### MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoLongVideoComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP)"]
    A["context_frames · INT<br/>end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `context_frames` | `INT` | 接线输入 |
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `segment_index` | `INT` | 接线输入 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-218"></a>

### MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoPromptRelayComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampling_profile` | `COMBO` | 下拉选项 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-219"></a>

### MiniMax H3 Enhance-A-Video + STG (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoSTGComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video + STG (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `rescale` | `FLOAT` | 0.0 ～ 0.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 64.0 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `stg_double_blocks` | `STRING` | 文本 |
| 必填 | `stg_end_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `stg_scale` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `stg_start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-220"></a>

### MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP)

工作流标识 `MiniMaxH3EnhanceAVideoSageComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP)"]
    A["end_video_progress · FLOAT<br/>g_hard_limit · FLOAT<br/>max_workspace_mib · INT<br/>mode · COMBO<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_EAV_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sampling_profile` | `COMBO` | 下拉选项 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `task_scope` | `COMBO` | 下拉选项 |
| 必填 | `tau` | `FLOAT` | -32.0 ～ 32.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)
