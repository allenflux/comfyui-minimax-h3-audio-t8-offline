# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 SLA Precision V2 Attention (Advanced EXP)](#node-171) | `MiniMaxH3SLAPrecisionV2T8Advanced` | 8 / 5 | `MODEL` · `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` · `STRING` |
| [MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP)](#node-172) | `MiniMaxH3SLAPrecisionV2AuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8)](#node-173) | `MiniMaxH3TSTModelEXPT8` | 5 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Turbo / SLA Profile Router (Advanced EXP)](#node-174) | `MiniMaxH3TurboSLAProfileRouterT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |
| [MiniMax H3 DLSS 视频插帧 2x (T8 EXP)](#node-175) | `MiniMaxH3DLSSFrameInterpolationEXPT8` | 4 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced)](#node-176) | `MiniMaxH3DLSSNRImageSuperResolutionT8Advanced` | 17 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced)](#node-177) | `MiniMaxH3DLSSNRRuntimeAuditT8Advanced` | 4 / 0 | `T8_DLSS_NR_RUNTIME` · `BOOLEAN` · `STRING` |
| [MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced)](#node-178) | `MiniMaxH3DLSSNRVideoFileT8Advanced` | 20 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced)](#node-179) | `MiniMaxH3DLSSNRVideoFramesT8Advanced` | 19 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 Skin Finish / H3肤质收尾 (Advanced)](#node-180) | `MiniMaxH3SkinFinishAdvancedT8` | 16 / 3 | `IMAGE` · `AUDIO` · `MASK` … |

<a name="node-171"></a>

### MiniMax H3 SLA Precision V2 Attention (Advanced EXP)

Workflow ID `MiniMaxH3SLAPrecisionV2T8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 SLA Precision V2 Attention (Advanced EXP) · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `block_size` | `COMBO` | Dropdown |
| Required | `dense_last_steps` | `INT` | 0 to 8 |
| Required | `min_seq_len` | `INT` | 0 to 1000000 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `protect_audio` | `BOOLEAN` | Boolean |
| Required | `schedule_policy` | `COMBO` | Dropdown |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `sparsity_ratio` | `FLOAT` | 0.6 to 0.95 |
| Optional | `dense_backend` | `COMBO` | Dropdown |
| Optional | `dense_steps` | `STRING` | Text |
| Optional | `disable_fp16_accum` | `BOOLEAN` | Boolean |
| Optional | `reference_protection` | `BOOLEAN` | Boolean |
| Optional | `stabilize_motion` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-172"></a>

### MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP)

Workflow ID `MiniMaxH3SLAPrecisionV2AuditT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP) · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `runtime` | `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` | — |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-173"></a>

### MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8)

Workflow ID `MiniMaxH3TSTModelEXPT8` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8) · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `max_workspace_mib` | `INT` | 1 to 32768 |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `tau` | `FLOAT` | 0.0 to 2.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `configuration_json` | `STRING` | Text |

<a name="node-174"></a>

### MiniMax H3 Turbo / SLA Profile Router (Advanced EXP)

Workflow ID `MiniMaxH3TurboSLAProfileRouterT8Advanced` · Menu `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 Turbo / SLA Profile Router (Advanced EXP) · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_policy` | `COMBO` | Dropdown |
| Required | `max_router_workspace_mib` | `INT` | 32 to 2048 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `sla_end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `sla_lora_name` | `COMBO` | Dropdown |
| Required | `sla_start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `turbo_lora_name` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-175"></a>

### MiniMax H3 DLSS 视频插帧 2x (T8 EXP)

Workflow ID `MiniMaxH3DLSSFrameInterpolationEXPT8` · Menu `T8/MiniMax H3/Post FX/DLSS-FI`

![MiniMax H3 DLSS 视频插帧 2x (T8 EXP) · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cut_frames` | `STRING` | Text |
| Required | `runtime_directory` | `STRING` | Text |
| Required | `source_video` | `VIDEO` | Video |
| Required | `timeout_seconds` | `INT` | 30 to 3600 |
| Output 1 | `interpolated_video` | `VIDEO` | Video |
| Output 2 | `source_video` | `VIDEO` | Video |
| Output 3 | `saved_path` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-176"></a>

### MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced)

Workflow ID `MiniMaxH3DLSSNRImageSuperResolutionT8Advanced` · Menu `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced) · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `nr_auto_mask` | `BOOLEAN` | Boolean |
| Required | `nr_color` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_detail` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_global_tone` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_intensity` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_structure` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_tone` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_preset` | `COMBO` | Dropdown |
| Required | `nr_skin` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_style` | `COMBO` | Dropdown |
| Required | `nr_ui_correction` | `BOOLEAN` | Boolean |
| Required | `quality_profile` | `COMBO` | Dropdown |
| Required | `scale` | `COMBO` | Dropdown |
| Required | `sr_preset` | `COMBO` | Dropdown |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-177"></a>

### MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced)

Workflow ID `MiniMaxH3DLSSNRRuntimeAuditT8Advanced` · Menu `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced) · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cuda_device_index` | `INT` | 0 to 31 |
| Required | `dxgi_adapter_index` | `INT` | 0 to 31 |
| Required | `probe_mode` | `COMBO` | Dropdown |
| Required | `runtime_version` | `COMBO` | Dropdown |
| Output 1 | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| Output 2 | `ready` | `BOOLEAN` | Boolean |
| Output 3 | `status` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-178"></a>

### MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced)

Workflow ID `MiniMaxH3DLSSNRVideoFileT8Advanced` · Menu `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced) · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `crf` | `FLOAT` | 0.0 to 51.0 |
| Required | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `motion_engine` | `COMBO` | Dropdown |
| Required | `nr_auto_mask` | `BOOLEAN` | Boolean |
| Required | `nr_color` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_detail` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_global_tone` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_intensity` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_structure` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_tone` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_preset` | `COMBO` | Dropdown |
| Required | `nr_skin` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_style` | `COMBO` | Dropdown |
| Required | `nr_ui_correction` | `BOOLEAN` | Boolean |
| Required | `quality_profile` | `COMBO` | Dropdown |
| Required | `scale` | `COMBO` | Dropdown |
| Required | `source_video` | `VIDEO` | Video |
| Required | `sr_preset` | `COMBO` | Dropdown |
| Output 1 | `candidate_video` | `VIDEO` | Video |
| Output 2 | `source_video` | `VIDEO` | Video |
| Output 3 | `saved_path` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-179"></a>

### MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced)

Workflow ID `MiniMaxH3DLSSNRVideoFramesT8Advanced` · Menu `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced) · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| Required | `fps` | `FLOAT` | 0.001 to 240.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `motion_engine` | `COMBO` | Dropdown |
| Required | `nr_auto_mask` | `BOOLEAN` | Boolean |
| Required | `nr_color` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_detail` | `FLOAT` | 0.0 to 1.0 |
| Required | `nr_global_tone` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_intensity` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_structure` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_local_tone` | `FLOAT` | 0.0 to 2.0 |
| Required | `nr_preset` | `COMBO` | Dropdown |
| Required | `nr_skin` | `FLOAT` | -1.0 to 2.0 |
| Required | `nr_style` | `COMBO` | Dropdown |
| Required | `nr_ui_correction` | `BOOLEAN` | Boolean |
| Required | `quality_profile` | `COMBO` | Dropdown |
| Required | `scale` | `COMBO` | Dropdown |
| Required | `sr_preset` | `COMBO` | Dropdown |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `candidate_frames` | `IMAGE` | Image batch |
| Output 2 | `source_frames` | `IMAGE` | Image batch |
| Output 3 | `audio` | `AUDIO` | Audio |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-180"></a>

### MiniMax H3 Skin Finish / H3肤质收尾 (Advanced)

Workflow ID `MiniMaxH3SkinFinishAdvancedT8` · Menu `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish / H3肤质收尾 (Advanced) · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `amount` | `FLOAT` | 0.0 to 1.0 |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `mask_feather_px` | `INT` | 0 to 64 |
| Required | `mask_source` | `COMBO` | Dropdown |
| Required | `maximum_mask_area` | `FLOAT` | 0.01 to 1.0 |
| Required | `minimum_mask_area` | `FLOAT` | 0.0 to 0.5 |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `protect_features` | `BOOLEAN` | Boolean |
| Required | `proxy_long_side` | `INT` | 128 to 1280 |
| Required | `shine_control` | `FLOAT` | 0.0 to 1.0 |
| Required | `temporal_mask_radius` | `INT` | 0 to 8 |
| Required | `texture_keep` | `FLOAT` | 0.0 to 1.0 |
| Required | `tone_adjust` | `FLOAT` | -1.0 to 1.0 |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| Optional | `skin_mask` | `MASK` | Mask |
| Output 1 | `candidate` | `IMAGE` | Image batch |
| Output 2 | `source` | `IMAGE` | Image batch |
| Output 3 | `selected` | `IMAGE` | Image batch |
| Output 4 | `audio` | `AUDIO` | Audio |
| Output 5 | `used_skin_mask` | `MASK` | Mask |
| Output 6 | `rejected_mask` | `MASK` | Mask |
| Output 7 | `difference` | `IMAGE` | Image batch |
| Output 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| Output 9 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
