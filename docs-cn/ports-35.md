# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-34.md)　·　[下一页](ports-36.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 ClipProj Compatibility Audit / 小编码器投影审计 (Advanced/T8)](#node-341) | `MiniMaxH3ClipProjCompatibilityAuditT8Advanced` | 9 / 0 | `CLIP` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8)](#node-342) | `MiniMaxH3SolAttnCompatibilityAuditT8Advanced` | 5 / 0 | `MODEL` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8)](#node-343) | `MiniMaxH3ChunkedTwoPassGlobalNoisePlanT8Advanced` | 16 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |
| [MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8)](#node-344) | `MiniMaxH3ChunkedTwoPassPlanT8Advanced` | 15 / 8 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8)](#node-345) | `MiniMaxH3ChunkedTwoPassUpscaleT8Advanced` | 8 / 1 | `LATENT` · `STRING` |
| [MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8)](#node-346) | `MiniMaxH3ChunkedTwoPassLowSigmaPlanT8Advanced` | 17 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |
| [MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8)](#node-347) | `MiniMaxH3ChunkedTwoPassMaskedLowSigmaPlanT8Advanced` | 18 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |
| [MiniMax H3 HyperVAE 2× 加载 (T8 EXP)](#node-348) | `MiniMaxH3HyperVAE2xLoaderEXPT8` | 2 / 0 | `VAE` · `STRING` |
| [MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP)](#node-349) | `MiniMaxH3GlobalCoordinateTiledVAET8Advanced` | 2 / 0 | `VAE` · `STRING` |
| [H3 Video Outpaint · Compose (EXP)](#node-350) | `MiniMaxH3VideoOutpaintComposeT8` | 4 / 2 | `VIDEO` · `STRING` |

<a name="node-341"></a>

### MiniMax H3 ClipProj Compatibility Audit / 小编码器投影审计 (Advanced/T8)

工作流标识 `MiniMaxH3ClipProjCompatibilityAuditT8Advanced`　·　菜单 `T8/MiniMax H3/System/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 ClipProj Compatibility Audit / 小编码器投影审计 (Advanced/T8)"]
    A["clip · CLIP<br/>encoder_architecture · COMBO<br/>encoder_family · COMBO<br/>encoder_quantization · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["clip · CLIP<br/>compatible · BOOLEAN<br/>decision · STRING<br/>plugin_version · STRING<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `encoder_architecture` | `COMBO` | 下拉选项 |
| 必填 | `encoder_family` | `COMBO` | 下拉选项 |
| 必填 | `encoder_quantization` | `COMBO` | 下拉选项 |
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `has_reference_images` | `BOOLEAN` | 布尔值 |
| 必填 | `has_reference_videos` | `BOOLEAN` | 布尔值 |
| 必填 | `load_mode` | `COMBO` | 下拉选项 |
| 必填 | `projection_path` | `STRING` | 文本 |
| 输出 1 | `clip` | `CLIP` | 文本编码器 |
| 输出 2 | `compatible` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `plugin_version` | `STRING` | 文本 |
| 输出 5 | `projection_input_dim` | `INT` | 整数 |
| 输出 6 | `projection_output_dim` | `INT` | 整数 |
| 输出 7 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-342"></a>

### MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8)

工作流标识 `MiniMaxH3SolAttnCompatibilityAuditT8Advanced`　·　菜单 `T8/MiniMax H3/System/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8)"]
    A["allow_unreviewed_composition · BOOLEAN<br/>enforcement · COMBO<br/>expected_dense_blocks · STRING<br/>intended_route · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>compatible · BOOLEAN<br/>decision · STRING<br/>plugin_version · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_unreviewed_composition` | `BOOLEAN` | 布尔值 |
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `expected_dense_blocks` | `STRING` | 文本 |
| 必填 | `intended_route` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `compatible` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `plugin_version` | `STRING` | 文本 |
| 输出 5 | `h3_sol_block_count` | `INT` | 整数 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-343"></a>

### MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkedTwoPassGlobalNoisePlanT8Advanced`　·　菜单 `T8/MiniMax H3/Upscale/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8)"]
    A["anchor_strength · FLOAT<br/>minimum_tile_size · INT<br/>model_name · COMBO<br/>overlap_blend · COMBO<br/>另有 12 项"] -->|必填| N
    N -->|输出| Z["plan · T8_H3_CHUNKED_TWO_PASS_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_tile_size` | `INT` | 32 ～ 4096 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `overlap_blend` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `spatial_fade` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_overlap` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_strategy` | `COMBO` | 下拉选项 |
| 必填 | `target_height` | `INT` | 32 ～ 16384 |
| 必填 | `target_width` | `INT` | 32 ～ 16384 |
| 必填 | `temporal_chunk_frames` | `INT` | 17 ～ 3600 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 1700 |
| 必填 | `temporal_strategy` | `COMBO` | 下拉选项 |
| 必填 | `tile_height` | `INT` | 32 ～ 16384 |
| 必填 | `tile_width` | `INT` | 32 ～ 16384 |
| 输出 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-344"></a>

### MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkedTwoPassPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Upscale/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8)"]
    A["anchor_strength · FLOAT<br/>minimum_tile_size · INT<br/>model_name · COMBO<br/>overlap_blend · COMBO<br/>另有 11 项"] -->|必填| N
    B["aspect_policy · COMBO<br/>max_anisotropy · FLOAT<br/>parity_report_json · STRING<br/>sampling_contract · COMBO<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["plan · T8_H3_CHUNKED_TWO_PASS_PLAN<br/>report_json · STRING<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_tile_size` | `INT` | 32 ～ 4096 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `overlap_blend` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `spatial_fade` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_overlap` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_strategy` | `COMBO` | 下拉选项 |
| 必填 | `target_height` | `INT` | 32 ～ 16384 |
| 必填 | `target_width` | `INT` | 32 ～ 16384 |
| 必填 | `temporal_chunk_frames` | `INT` | 17 ～ 3600 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 1700 |
| 必填 | `tile_height` | `INT` | 32 ～ 16384 |
| 必填 | `tile_width` | `INT` | 32 ～ 16384 |
| 可选 | `aspect_policy` | `COMBO` | 下拉选项 |
| 可选 | `max_anisotropy` | `FLOAT` | 1.0 ～ 2.0 |
| 可选 | `parity_report_json` | `STRING` | 接线输入 |
| 可选 | `sampling_contract` | `COMBO` | 下拉选项 |
| 可选 | `scale_by` | `FLOAT` | 1.0 ～ 4.0 |
| 可选 | `size_mode` | `COMBO` | 下拉选项 |
| 可选 | `source_latent` | `LATENT` | 潜空间样本 |
| 可选 | `target_megapixels` | `FLOAT` | 0.01 ～ 8.0 |
| 输出 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

<a name="node-345"></a>

### MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkedTwoPassUpscaleT8Advanced`　·　菜单 `T8/MiniMax H3/Upscale/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8)"]
    A["cfg · FLOAT<br/>conditioning · CONDITIONING<br/>latent · LATENT<br/>model · MODEL<br/>另有 4 项"] -->|必填| N
    B["negative · CONDITIONING"] -->|可选| N
    N -->|输出| Z["latent · LATENT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise` | `NOISE` | — |
| 必填 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-346"></a>

### MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkedTwoPassLowSigmaPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Upscale/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8)"]
    A["anchor_strength · FLOAT<br/>minimum_tile_size · INT<br/>model_name · COMBO<br/>overlap_blend · COMBO<br/>另有 13 项"] -->|必填| N
    N -->|输出| Z["plan · T8_H3_CHUNKED_TWO_PASS_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_tile_size` | `INT` | 32 ～ 4096 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `overlap_blend` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `second_pass_audio_policy` | `COMBO` | 下拉选项 |
| 必填 | `spatial_fade` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_overlap` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_strategy` | `COMBO` | 下拉选项 |
| 必填 | `target_height` | `INT` | 32 ～ 16384 |
| 必填 | `target_width` | `INT` | 32 ～ 16384 |
| 必填 | `temporal_chunk_frames` | `INT` | 17 ～ 3600 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 1700 |
| 必填 | `temporal_strategy` | `COMBO` | 下拉选项 |
| 必填 | `tile_height` | `INT` | 32 ～ 16384 |
| 必填 | `tile_width` | `INT` | 32 ～ 16384 |
| 输出 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-347"></a>

### MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8)

工作流标识 `MiniMaxH3ChunkedTwoPassMaskedLowSigmaPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Upscale/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8)"]
    A["anchor_strength · FLOAT<br/>minimum_tile_size · INT<br/>model_name · COMBO<br/>overlap_blend · COMBO<br/>另有 14 项"] -->|必填| N
    N -->|输出| Z["plan · T8_H3_CHUNKED_TWO_PASS_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `anchor_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_tile_size` | `INT` | 32 ～ 4096 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `overlap_blend` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `second_pass_audio_policy` | `COMBO` | 下拉选项 |
| 必填 | `spatial_fade` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_overlap` | `INT` | 0 ～ 4096 |
| 必填 | `spatial_strategy` | `COMBO` | 下拉选项 |
| 必填 | `target_height` | `INT` | 32 ～ 16384 |
| 必填 | `target_width` | `INT` | 32 ～ 16384 |
| 必填 | `temporal_chunk_frames` | `INT` | 17 ～ 3600 |
| 必填 | `temporal_overlap_frames` | `INT` | 0 ～ 1700 |
| 必填 | `temporal_strategy` | `COMBO` | 下拉选项 |
| 必填 | `tile_height` | `INT` | 32 ～ 16384 |
| 必填 | `tile_width` | `INT` | 32 ～ 16384 |
| 必填 | `video_mask_policy` | `COMBO` | 下拉选项 |
| 输出 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-348"></a>

### MiniMax H3 HyperVAE 2× 加载 (T8 EXP)

工作流标识 `MiniMaxH3HyperVAE2xLoaderEXPT8`　·　菜单 `T8/MiniMax H3/VAE`

```mermaid
flowchart LR
    N["MiniMax H3 HyperVAE 2  加载 (T8 EXP)"]
    A["absolute_path · STRING<br/>vae_name · COMBO"] -->|必填| N
    N -->|输出| Z["video_vae · VAE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `absolute_path` | `STRING` | 文本 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 输出 1 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-349"></a>

### MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP)

工作流标识 `MiniMaxH3GlobalCoordinateTiledVAET8Advanced`　·　菜单 `T8/MiniMax H3/VAE/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP)"]
    A["mode · COMBO<br/>video_vae · VAE"] -->|必填| N
    N -->|输出| Z["video_vae · VAE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `video_vae` | `VAE` | 图像编解码器 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-350"></a>

### H3 Video Outpaint · Compose (EXP)

工作流标识 `MiniMaxH3VideoOutpaintComposeT8`　·　菜单 `T8/MiniMax H3/Video Outpaint EXP`

```mermaid
flowchart LR
    N["H3 Video Outpaint · Compose (EXP)"]
    A["color_match · BOOLEAN<br/>output_name · STRING<br/>sampled · T8_H3_OUTPAINT_SAMPLED<br/>video_vae · VAE"] -->|必填| N
    B["geometry_align · BOOLEAN<br/>source_mode · COMBO"] -->|可选| N
    N -->|输出| Z["video · VIDEO<br/>delivery_report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_match` | `BOOLEAN` | 布尔值 |
| 必填 | `output_name` | `STRING` | 文本 |
| 必填 | `sampled` | `T8_H3_OUTPAINT_SAMPLED` | — |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `geometry_align` | `BOOLEAN` | 布尔值 |
| 可选 | `source_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `delivery_report` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-34.md)　·　[下一页](ports-36.md)
