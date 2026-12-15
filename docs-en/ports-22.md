# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3AVSigmaTailSubdivisionT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 AV Sigma Tail Subdivision / 音画尾段细分 (Advanced) · wiring diagram](../docs-cn/art/node-211.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_turbo_schedule_ood` | `BOOLEAN` | Boolean |
| Required | `end_progress` | `FLOAT` | 0.0 to 1.0 |
| Required | `extra_substeps` | `INT` | 0 to 32 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `range_mode` | `COMBO` | Dropdown |
| Required | `sampling_route` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `spacing` | `COMBO` | Dropdown |
| Required | `start_progress` | `FLOAT` | 0.0 to 1.0 |
| Required | `tail_intervals` | `INT` | 1 to 1000 |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `actual_nfe` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-212"></a>

### MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced)

Workflow ID `MiniMaxH3AVTailDetailScheduleT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced) · wiring diagram](../docs-cn/art/node-212.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `extra_tail_steps` | `INT` | 0 to 8 |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `spacing` | `COMBO` | Dropdown |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `actual_nfe` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-213"></a>

### MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced)

Workflow ID `MiniMaxH3DetailMixerSamplerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced) · wiring diagram](../docs-cn/art/node-213.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `bias` | `FLOAT` | -0.5 to 0.0 |
| Required | `bias_domain` | `COMBO` | Dropdown |
| Required | `bias_end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `bias_start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `enable_model_time_bias` | `BOOLEAN` | Boolean |
| Required | `enable_restart` | `BOOLEAN` | Boolean |
| Required | `enable_stg` | `BOOLEAN` | Boolean |
| Required | `enable_tail` | `BOOLEAN` | Boolean |
| Required | `extra_tail_steps` | `INT` | 0 to 8 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `restart_seed` | `INT` | Integer |
| Required | `restart_steps` | `INT` | 0 to 8 |
| Required | `restart_video_sigma` | `FLOAT` | 0.0 to 0.5 |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `stg_double_blocks` | `STRING` | Text |
| Required | `stg_end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `stg_scale` | `FLOAT` | 0.0 to 5.0 |
| Required | `stg_start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tail_spacing` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `sampler` | `SAMPLER` | Sampler |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `actual_nfe` | `INT` | Integer |
| Output 5 | `planned_joint_av_forwards` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-214"></a>

### MiniMax H3 Dynamic Guidance / 动态引导 (Advanced)

Workflow ID `MiniMaxH3DynamicCFGGuiderT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Dynamic Guidance / 动态引导 (Advanced) · wiring diagram](../docs-cn/art/node-214.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_true_cfg_cost` | `BOOLEAN` | Boolean |
| Required | `accept_turbo_guidance_ood` | `BOOLEAN` | Boolean |
| Required | `curve` | `COMBO` | Dropdown |
| Required | `early_scale` | `FLOAT` | 0.8 to 1.2 |
| Required | `end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `late_scale` | `FLOAT` | 0.8 to 1.2 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_progress` | `FLOAT` | 0.0 to 0.99 |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `guider` | `GUIDER` | — |
| Output 2 | `runtime` | `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-215"></a>

### MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced)

Workflow ID `MiniMaxH3DynamicGuidanceAuditT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced) · wiring diagram](../docs-cn/art/node-215.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `runtime` | `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-216"></a>

### MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoBlockCacheComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP) · wiring diagram](../docs-cn/art/node-216.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-217"></a>

### MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoLongVideoComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP) · wiring diagram](../docs-cn/art/node-217.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `context_frames` | `INT` | Connected input |
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `segment_index` | `INT` | Connected input |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-218"></a>

### MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoPromptRelayComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP) · wiring diagram](../docs-cn/art/node-218.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampling_profile` | `COMBO` | Dropdown |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-219"></a>

### MiniMax H3 Enhance-A-Video + STG (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoSTGComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video + STG (Advanced EXP) · wiring diagram](../docs-cn/art/node-219.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `rescale` | `FLOAT` | 0.0 to 0.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 64.0 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `stg_double_blocks` | `STRING` | Text |
| Required | `stg_end_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `stg_scale` | `FLOAT` | 0.0 to 5.0 |
| Required | `stg_start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-220"></a>

### MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP)

Workflow ID `MiniMaxH3EnhanceAVideoSageComposerT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP) · wiring diagram](../docs-cn/art/node-220.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `end_video_progress` | `FLOAT` | 0.01 to 1.0 |
| Required | `g_hard_limit` | `FLOAT` | 1.0 to 3.0 |
| Required | `max_workspace_mib` | `INT` | 4 to 512 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sampling_profile` | `COMBO` | Dropdown |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_video_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `task_scope` | `COMBO` | Dropdown |
| Required | `tau` | `FLOAT` | -32.0 to 32.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_EAV_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)
