# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3VDNRuntimeAuditT8Advanced` · Menu `T8/MiniMax H3/Performance/Advanced`

![MiniMax H3 OpenVDN Runtime Audit (Advanced/T8) · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_structural_base` | `BOOLEAN` | Boolean |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `stage` | `COMBO` | Dropdown |
| Required | `vdn_root` | `COMBO` | Dropdown |
| Required | `verify_hashes` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `ready` | `BOOLEAN` | Boolean |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-152"></a>

### MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8)

Workflow ID `MiniMaxH3VDNRefinePlanT8Advanced` · Menu `T8/MiniMax H3/Performance/Advanced`

![MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `first_pass_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `refine_steps` | `INT` | 1 to 49 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-153"></a>

### MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8)

Workflow ID `MiniMaxH3FastH34StepSetupT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `attention_profile` | `COMBO` | Dropdown |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `task_family` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-154"></a>

### MiniMax H3 HyperFlow 8-Step Plan (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowPlanT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow 8-Step Plan (EXP/T8) · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-155"></a>

### MiniMax H3 HyperFlow AV Sampler (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowSamplerT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow AV Sampler (EXP/T8) · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-156"></a>

### MiniMax H3 HyperFlow Continuous Split (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowSplitT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Continuous Split (EXP/T8) · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `model_high` | `MODEL` | Diffusion model |
| Required | `model_low` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `split_interval` | `INT` | 1 to 7 |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-157"></a>

### MiniMax H3 HyperFlow Head 4 Plan (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowHeadPlanT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Head 4 Plan (EXP/T8) · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-158"></a>

### MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowLatentParityT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8) · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `single_av_latent` | `LATENT` | Latent samples |
| Required | `split_av_latent` | `LATENT` | Latent samples |
| Output 1 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-159"></a>

### MiniMax H3 HyperFlow Loader (Two-Time EXP/T8)

Workflow ID `MiniMaxH3HyperFlowLoaderT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Loader (Two-Time EXP/T8) · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hyperflow_file` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-160"></a>

### MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowCoarseSamplerT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8) · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
