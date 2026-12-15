# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3HyperFlowPartialRefineSamplerT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Partial 4+4 Refine (EXP/T8) · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-162"></a>

### MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowTailPlanT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8) · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-163"></a>

### MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8)

Workflow ID `MiniMaxH3HyperFlowRefineSamplerT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8) · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `hyperflow_plan` | `T8_H3_HYPERFLOW_PLAN_V1` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-164"></a>

### MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP)

Workflow ID `MiniMaxH3LightX2VSLAKJSageComposerT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP) · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_policy` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `max_router_workspace_mib` | `INT` | 32 to 2048 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-165"></a>

### MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP)

Workflow ID `MiniMaxH3LightX2VSLAT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP) · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_policy` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `max_router_workspace_mib` | `INT` | 32 to 2048 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-166"></a>

### MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP)

Workflow ID `MiniMaxH3LightX2VSLAAuditT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP) · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-167"></a>

### MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP)

Workflow ID `MiniMaxH3PDD8StepSetupT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `base_variant` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `pdd_lora_name` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-168"></a>

### MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8)

Workflow ID `MiniMaxH3ProgressiveSetupEXPT8` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8) · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 2 to 1000 |
| Optional | `model_hires` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `model_hires` | `MODEL` | Diffusion model |
| Output 3 | `sampler` | `SAMPLER` | Sampler |
| Output 4 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-169"></a>

### MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8)

Workflow ID `MiniMaxH3ProgressiveSamplerEXPT8` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8) · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `low_evaluations` | `INT` | 1 to 999 |
| Required | `low_scale` | `FLOAT` | 0.25 to 0.99 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `reserve_vram_mib` | `INT` | 512 to 32768 |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `seed` | `INT` | Integer |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `task` | `COMBO` | Dropdown |
| Required | `upscaler_model` | `COMBO` | Dropdown |
| Optional | `eav_end_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Optional | `eav_g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Optional | `eav_max_workspace_mib` | `INT` | 4 to 512 |
| Optional | `eav_mode` | `COMBO` | Dropdown |
| Optional | `eav_start_video_progress` | `FLOAT` | 0.0 to 1.0 |
| Optional | `eav_tau` | `FLOAT` | -32.0 to 32.0 |
| Optional | `guide_resize` | `COMBO` | Dropdown |
| Optional | `model_hires` | `MODEL` | Diffusion model |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-170"></a>

### MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP)

Workflow ID `MiniMaxH3SLADynamicLoRABypassV2T8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP) · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
