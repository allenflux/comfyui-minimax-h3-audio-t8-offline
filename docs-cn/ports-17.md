# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 HyperFlow Partial 4+4 Refine (EXP/T8)](#node-161) | `MiniMaxH3HyperFlowPartialRefineSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8)](#node-162) | `MiniMaxH3HyperFlowTailPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8)](#node-163) | `MiniMaxH3HyperFlowRefineSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP)](#node-164) | `MiniMaxH3LightX2VSLAKJSageComposerT8Advanced` | 6 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |
| [MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP)](#node-165) | `MiniMaxH3LightX2VSLAT8Advanced` | 6 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |
| [MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP)](#node-166) | `MiniMaxH3LightX2VSLAAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP)](#node-167) | `MiniMaxH3PDD8StepSetupT8Advanced` | 5 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8)](#node-168) | `MiniMaxH3ProgressiveSetupEXPT8` | 4 / 1 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8)](#node-169) | `MiniMaxH3ProgressiveSamplerEXPT8` | 14 / 8 | `LATENT` · `STRING` |
| [MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP)](#node-170) | `MiniMaxH3SLADynamicLoRABypassV2T8Advanced` | 2 / 0 | `MODEL` · `STRING` |

<a name="node-161"></a>

### MiniMax H3 HyperFlow Partial 4+4 Refine (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowPartialRefineSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Partial 4+4 Refine (EXP/T8)"]
    A["av_latent · LATENT<br/>hyperflow_plan · T8_H3_HYPERFLOW_PLAN_V1<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-162"></a>

### MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowTailPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8)"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["hyperflow_plan · T8_H3_HYPERFLOW_PLAN_V1<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-163"></a>

### MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowRefineSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8)"]
    A["av_latent · LATENT<br/>hyperflow_plan · T8_H3_HYPERFLOW_PLAN_V1<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-164"></a>

### MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP)

工作流标识 `MiniMaxH3LightX2VSLAKJSageComposerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP)"]
    A["base_policy · COMBO<br/>lora_name · COMBO<br/>max_router_workspace_mib · INT<br/>mode · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_LIGHTX2V_SLA_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_policy` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `max_router_workspace_mib` | `INT` | 32 ～ 2048 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-165"></a>

### MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP)

工作流标识 `MiniMaxH3LightX2VSLAT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP)"]
    A["base_policy · COMBO<br/>lora_name · COMBO<br/>max_router_workspace_mib · INT<br/>mode · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>runtime · H3_T8_LIGHTX2V_SLA_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_policy` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `max_router_workspace_mib` | `INT` | 32 ～ 2048 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-166"></a>

### MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP)

工作流标识 `MiniMaxH3LightX2VSLAAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP)"]
    A["av_latent · LATENT<br/>runtime · H3_T8_LIGHTX2V_SLA_RUNTIME"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-167"></a>

### MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP)

工作流标识 `MiniMaxH3PDD8StepSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP)"]
    A["av_latent · LATENT<br/>base_variant · COMBO<br/>model · MODEL<br/>pdd_lora_name · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `base_variant` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `pdd_lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-168"></a>

### MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8)

工作流标识 `MiniMaxH3ProgressiveSetupEXPT8`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8)"]
    A["model · MODEL<br/>shift_audio · FLOAT<br/>shift_video · FLOAT<br/>steps · INT"] -->|必填| N
    B["model_hires · MODEL"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>model_hires · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 2 ～ 1000 |
| 可选 | `model_hires` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `model_hires` | `MODEL` | 扩散模型 |
| 输出 3 | `sampler` | `SAMPLER` | 采样器 |
| 输出 4 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-169"></a>

### MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8)

工作流标识 `MiniMaxH3ProgressiveSamplerEXPT8`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8)"]
    A["av_latent · LATENT<br/>cfg · FLOAT<br/>low_evaluations · INT<br/>low_scale · FLOAT<br/>另有 10 项"] -->|必填| N
    B["eav_end_video_progress · FLOAT<br/>eav_g_hard_limit · FLOAT<br/>eav_max_workspace_mib · INT<br/>eav_mode · COMBO<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["av_latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `low_evaluations` | `INT` | 1 ～ 999 |
| 必填 | `low_scale` | `FLOAT` | 0.25 ～ 0.99 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `reserve_vram_mib` | `INT` | 512 ～ 32768 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `task` | `COMBO` | 下拉选项 |
| 必填 | `upscaler_model` | `COMBO` | 下拉选项 |
| 可选 | `eav_end_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `eav_g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 可选 | `eav_max_workspace_mib` | `INT` | 4 ～ 512 |
| 可选 | `eav_mode` | `COMBO` | 下拉选项 |
| 可选 | `eav_start_video_progress` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `eav_tau` | `FLOAT` | -32.0 ～ 32.0 |
| 可选 | `guide_resize` | `COMBO` | 下拉选项 |
| 可选 | `model_hires` | `MODEL` | 扩散模型 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-170"></a>

### MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP)

工作流标识 `MiniMaxH3SLADynamicLoRABypassV2T8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP)"]
    A["lora_name · COMBO<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
