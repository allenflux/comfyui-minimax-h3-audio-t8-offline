# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 OpenVDN Runtime Audit (Advanced/T8)](#node-151) | `MiniMaxH3VDNRuntimeAuditT8Advanced` | 5 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8)](#node-152) | `MiniMaxH3VDNRefinePlanT8Advanced` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8)](#node-153) | `MiniMaxH3FastH34StepSetupT8Advanced` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow 8-Step Plan (EXP/T8)](#node-154) | `MiniMaxH3HyperFlowPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow AV Sampler (EXP/T8)](#node-155) | `MiniMaxH3HyperFlowSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow Continuous Split (EXP/T8)](#node-156) | `MiniMaxH3HyperFlowSplitT8Advanced` | 7 / 1 | `LATENT` · `STRING` |
| [MiniMax H3 HyperFlow Head 4 Plan (EXP/T8)](#node-157) | `MiniMaxH3HyperFlowHeadPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8)](#node-158) | `MiniMaxH3HyperFlowLatentParityT8Advanced` | 2 / 0 | `STRING` |
| [MiniMax H3 HyperFlow Loader (Two-Time EXP/T8)](#node-159) | `MiniMaxH3HyperFlowLoaderT8Advanced` | 2 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8)](#node-160) | `MiniMaxH3HyperFlowCoarseSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |

<a name="node-151"></a>

### MiniMax H3 OpenVDN Runtime Audit (Advanced/T8)

工作流标识 `MiniMaxH3VDNRuntimeAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 OpenVDN Runtime Audit (Advanced/T8)"]
    A["allow_structural_base · BOOLEAN<br/>model · MODEL<br/>stage · COMBO<br/>vdn_root · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>ready · BOOLEAN<br/>report_json · STRING"]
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
| 输出 2 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-152"></a>

### MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8)

工作流标识 `MiniMaxH3VDNRefinePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8)"]
    A["av_latent · LATENT<br/>first_pass_latent · LATENT<br/>model · MODEL<br/>refine_steps · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `first_pass_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `refine_steps` | `INT` | 1 ～ 49 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-153"></a>

### MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8)

工作流标识 `MiniMaxH3FastH34StepSetupT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8)"]
    A["attention_profile · COMBO<br/>av_latent · LATENT<br/>model · MODEL<br/>task_family · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `attention_profile` | `COMBO` | 下拉选项 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `task_family` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-154"></a>

### MiniMax H3 HyperFlow 8-Step Plan (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow 8-Step Plan (EXP/T8)"]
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

<a name="node-155"></a>

### MiniMax H3 HyperFlow AV Sampler (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow AV Sampler (EXP/T8)"]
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

<a name="node-156"></a>

### MiniMax H3 HyperFlow Continuous Split (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowSplitT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Continuous Split (EXP/T8)"]
    A["av_latent · LATENT<br/>cfg · FLOAT<br/>model_high · MODEL<br/>model_low · MODEL<br/>另有 3 项"] -->|必填| N
    B["negative · CONDITIONING"] -->|可选| N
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
| 必填 | `model_high` | `MODEL` | 扩散模型 |
| 必填 | `model_low` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `split_interval` | `INT` | 1 ～ 7 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-157"></a>

### MiniMax H3 HyperFlow Head 4 Plan (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowHeadPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Head 4 Plan (EXP/T8)"]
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

<a name="node-158"></a>

### MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowLatentParityT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8)"]
    A["single_av_latent · LATENT<br/>split_av_latent · LATENT"] -->|必填| N
    N -->|输出| Z["report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `single_av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `split_av_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-159"></a>

### MiniMax H3 HyperFlow Loader (Two-Time EXP/T8)

工作流标识 `MiniMaxH3HyperFlowLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Loader (Two-Time EXP/T8)"]
    A["hyperflow_file · COMBO<br/>model · MODEL"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hyperflow_file` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-160"></a>

### MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowCoarseSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8)"]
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
