# MiniMax H3 Audio T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3SLAPrecisionV2T8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 SLA Precision V2 Attention (Advanced EXP) · 接线图](art/node-171.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `block_size` | `COMBO` | 下拉选项 |
| 必填 | `dense_last_steps` | `INT` | 0 ～ 8 |
| 必填 | `min_seq_len` | `INT` | 0 ～ 1000000 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `protect_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `schedule_policy` | `COMBO` | 下拉选项 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `sparsity_ratio` | `FLOAT` | 0.6 ～ 0.95 |
| 可选 | `dense_backend` | `COMBO` | 下拉选项 |
| 可选 | `dense_steps` | `STRING` | 文本 |
| 可选 | `disable_fp16_accum` | `BOOLEAN` | 布尔值 |
| 可选 | `reference_protection` | `BOOLEAN` | 布尔值 |
| 可选 | `stabilize_motion` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-172"></a>

### MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP)

工作流标识 `MiniMaxH3SLAPrecisionV2AuditT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP) · 接线图](art/node-172.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `runtime` | `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` | — |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-173"></a>

### MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8)

工作流标识 `MiniMaxH3TSTModelEXPT8`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8) · 接线图](art/node-173.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `max_workspace_mib` | `INT` | 1 ～ 32768 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `tau` | `FLOAT` | 0.0 ～ 2.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `configuration_json` | `STRING` | 文本 |

<a name="node-174"></a>

### MiniMax H3 Turbo / SLA Profile Router (Advanced EXP)

工作流标识 `MiniMaxH3TurboSLAProfileRouterT8Advanced`　·　菜单 `T8/MiniMax H3/Performance/Experimental`

![MiniMax H3 Turbo / SLA Profile Router (Advanced EXP) · 接线图](art/node-174.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_policy` | `COMBO` | 下拉选项 |
| 必填 | `max_router_workspace_mib` | `INT` | 32 ～ 2048 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `sla_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sla_lora_name` | `COMBO` | 下拉选项 |
| 必填 | `sla_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `turbo_lora_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `runtime` | `H3_T8_LIGHTX2V_SLA_RUNTIME` | — |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-175"></a>

### MiniMax H3 DLSS 视频插帧 2x (T8 EXP)

工作流标识 `MiniMaxH3DLSSFrameInterpolationEXPT8`　·　菜单 `T8/MiniMax H3/Post FX/DLSS-FI`

![MiniMax H3 DLSS 视频插帧 2x (T8 EXP) · 接线图](art/node-175.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cut_frames` | `STRING` | 文本 |
| 必填 | `runtime_directory` | `STRING` | 文本 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `timeout_seconds` | `INT` | 30 ～ 3600 |
| 输出 1 | `interpolated_video` | `VIDEO` | 视频 |
| 输出 2 | `source_video` | `VIDEO` | 视频 |
| 输出 3 | `saved_path` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-176"></a>

### MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced)

工作流标识 `MiniMaxH3DLSSNRImageSuperResolutionT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced) · 接线图](art/node-176.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `nr_auto_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `nr_color` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_detail` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_global_tone` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_structure` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_tone` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_preset` | `COMBO` | 下拉选项 |
| 必填 | `nr_skin` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_style` | `COMBO` | 下拉选项 |
| 必填 | `nr_ui_correction` | `BOOLEAN` | 布尔值 |
| 必填 | `quality_profile` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `COMBO` | 下拉选项 |
| 必填 | `sr_preset` | `COMBO` | 下拉选项 |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-177"></a>

### MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced)

工作流标识 `MiniMaxH3DLSSNRRuntimeAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced) · 接线图](art/node-177.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cuda_device_index` | `INT` | 0 ～ 31 |
| 必填 | `dxgi_adapter_index` | `INT` | 0 ～ 31 |
| 必填 | `probe_mode` | `COMBO` | 下拉选项 |
| 必填 | `runtime_version` | `COMBO` | 下拉选项 |
| 输出 1 | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| 输出 2 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 3 | `status` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-178"></a>

### MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced)

工作流标识 `MiniMaxH3DLSSNRVideoFileT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced) · 接线图](art/node-178.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `crf` | `FLOAT` | 0.0 ～ 51.0 |
| 必填 | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `motion_engine` | `COMBO` | 下拉选项 |
| 必填 | `nr_auto_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `nr_color` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_detail` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_global_tone` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_structure` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_tone` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_preset` | `COMBO` | 下拉选项 |
| 必填 | `nr_skin` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_style` | `COMBO` | 下拉选项 |
| 必填 | `nr_ui_correction` | `BOOLEAN` | 布尔值 |
| 必填 | `quality_profile` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `COMBO` | 下拉选项 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `sr_preset` | `COMBO` | 下拉选项 |
| 输出 1 | `candidate_video` | `VIDEO` | 视频 |
| 输出 2 | `source_video` | `VIDEO` | 视频 |
| 输出 3 | `saved_path` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-179"></a>

### MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced)

工作流标识 `MiniMaxH3DLSSNRVideoFramesT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/DLSS-NR`

![MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced) · 接线图](art/node-179.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dlss_nr_runtime` | `T8_DLSS_NR_RUNTIME` | — |
| 必填 | `fps` | `FLOAT` | 0.001 ～ 240.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `motion_engine` | `COMBO` | 下拉选项 |
| 必填 | `nr_auto_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `nr_color` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_detail` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nr_global_tone` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_structure` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_local_tone` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `nr_preset` | `COMBO` | 下拉选项 |
| 必填 | `nr_skin` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `nr_style` | `COMBO` | 下拉选项 |
| 必填 | `nr_ui_correction` | `BOOLEAN` | 布尔值 |
| 必填 | `quality_profile` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `COMBO` | 下拉选项 |
| 必填 | `sr_preset` | `COMBO` | 下拉选项 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `candidate_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `source_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `audio` | `AUDIO` | 音频 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-180"></a>

### MiniMax H3 Skin Finish / H3肤质收尾 (Advanced)

工作流标识 `MiniMaxH3SkinFinishAdvancedT8`　·　菜单 `T8/MiniMax H3/Post FX/Experimental`

![MiniMax H3 Skin Finish / H3肤质收尾 (Advanced) · 接线图](art/node-180.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `amount` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `mask_feather_px` | `INT` | 0 ～ 64 |
| 必填 | `mask_source` | `COMBO` | 下拉选项 |
| 必填 | `maximum_mask_area` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `minimum_mask_area` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 必填 | `protect_features` | `BOOLEAN` | 布尔值 |
| 必填 | `proxy_long_side` | `INT` | 128 ～ 1280 |
| 必填 | `shine_control` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `temporal_mask_radius` | `INT` | 0 ～ 8 |
| 必填 | `texture_keep` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tone_adjust` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `face_plan` | `H3_T8_FACE_REFINE_PLAN` | — |
| 可选 | `skin_mask` | `MASK` | 遮罩 |
| 输出 1 | `candidate` | `IMAGE` | 图像批次 |
| 输出 2 | `source` | `IMAGE` | 图像批次 |
| 输出 3 | `selected` | `IMAGE` | 图像批次 |
| 输出 4 | `audio` | `AUDIO` | 音频 |
| 输出 5 | `used_skin_mask` | `MASK` | 遮罩 |
| 输出 6 | `rejected_mask` | `MASK` | 遮罩 |
| 输出 7 | `difference` | `IMAGE` | 图像批次 |
| 输出 8 | `skin_finish_state` | `H3_T8_SKIN_FINISH_STATE` | — |
| 输出 9 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
