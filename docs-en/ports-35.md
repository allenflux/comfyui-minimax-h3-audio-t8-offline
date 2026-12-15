# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-34.md) · [Next](ports-36.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3ClipProjCompatibilityAuditT8Advanced` · Menu `T8/MiniMax H3/System/Experimental`

![MiniMax H3 ClipProj Compatibility Audit / 小编码器投影审计 (Advanced/T8) · wiring diagram](../docs-cn/art/node-341.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `encoder_architecture` | `COMBO` | Dropdown |
| Required | `encoder_family` | `COMBO` | Dropdown |
| Required | `encoder_quantization` | `COMBO` | Dropdown |
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `has_reference_images` | `BOOLEAN` | Boolean |
| Required | `has_reference_videos` | `BOOLEAN` | Boolean |
| Required | `load_mode` | `COMBO` | Dropdown |
| Required | `projection_path` | `STRING` | Text |
| Output 1 | `clip` | `CLIP` | Text encoder |
| Output 2 | `compatible` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `plugin_version` | `STRING` | Text |
| Output 5 | `projection_input_dim` | `INT` | Integer |
| Output 6 | `projection_output_dim` | `INT` | Integer |
| Output 7 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-342"></a>

### MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8)

Workflow ID `MiniMaxH3SolAttnCompatibilityAuditT8Advanced` · Menu `T8/MiniMax H3/System/Experimental`

![MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8) · wiring diagram](../docs-cn/art/node-342.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_unreviewed_composition` | `BOOLEAN` | Boolean |
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `expected_dense_blocks` | `STRING` | Text |
| Required | `intended_route` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `compatible` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `plugin_version` | `STRING` | Text |
| Output 5 | `h3_sol_block_count` | `INT` | Integer |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-343"></a>

### MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkedTwoPassGlobalNoisePlanT8Advanced` · Menu `T8/MiniMax H3/Upscale/Advanced`

![MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-343.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_tile_size` | `INT` | 32 to 4096 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `overlap_blend` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `spatial_fade` | `INT` | 0 to 4096 |
| Required | `spatial_overlap` | `INT` | 0 to 4096 |
| Required | `spatial_strategy` | `COMBO` | Dropdown |
| Required | `target_height` | `INT` | 32 to 16384 |
| Required | `target_width` | `INT` | 32 to 16384 |
| Required | `temporal_chunk_frames` | `INT` | 17 to 3600 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 1700 |
| Required | `temporal_strategy` | `COMBO` | Dropdown |
| Required | `tile_height` | `INT` | 32 to 16384 |
| Required | `tile_width` | `INT` | 32 to 16384 |
| Output 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-344"></a>

### MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkedTwoPassPlanT8Advanced` · Menu `T8/MiniMax H3/Upscale/Advanced`

![MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-344.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_tile_size` | `INT` | 32 to 4096 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `overlap_blend` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `spatial_fade` | `INT` | 0 to 4096 |
| Required | `spatial_overlap` | `INT` | 0 to 4096 |
| Required | `spatial_strategy` | `COMBO` | Dropdown |
| Required | `target_height` | `INT` | 32 to 16384 |
| Required | `target_width` | `INT` | 32 to 16384 |
| Required | `temporal_chunk_frames` | `INT` | 17 to 3600 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 1700 |
| Required | `tile_height` | `INT` | 32 to 16384 |
| Required | `tile_width` | `INT` | 32 to 16384 |
| Optional | `aspect_policy` | `COMBO` | Dropdown |
| Optional | `max_anisotropy` | `FLOAT` | 1.0 to 2.0 |
| Optional | `parity_report_json` | `STRING` | Connected input |
| Optional | `sampling_contract` | `COMBO` | Dropdown |
| Optional | `scale_by` | `FLOAT` | 1.0 to 4.0 |
| Optional | `size_mode` | `COMBO` | Dropdown |
| Optional | `source_latent` | `LATENT` | Latent samples |
| Optional | `target_megapixels` | `FLOAT` | 0.01 to 8.0 |
| Output 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |

<a name="node-345"></a>

### MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkedTwoPassUpscaleT8Advanced` · Menu `T8/MiniMax H3/Upscale/Advanced`

![MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-345.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise` | `NOISE` | — |
| Required | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-346"></a>

### MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkedTwoPassLowSigmaPlanT8Advanced` · Menu `T8/MiniMax H3/Upscale/Advanced`

![MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-346.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_tile_size` | `INT` | 32 to 4096 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `overlap_blend` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `second_pass_audio_policy` | `COMBO` | Dropdown |
| Required | `spatial_fade` | `INT` | 0 to 4096 |
| Required | `spatial_overlap` | `INT` | 0 to 4096 |
| Required | `spatial_strategy` | `COMBO` | Dropdown |
| Required | `target_height` | `INT` | 32 to 16384 |
| Required | `target_width` | `INT` | 32 to 16384 |
| Required | `temporal_chunk_frames` | `INT` | 17 to 3600 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 1700 |
| Required | `temporal_strategy` | `COMBO` | Dropdown |
| Required | `tile_height` | `INT` | 32 to 16384 |
| Required | `tile_width` | `INT` | 32 to 16384 |
| Output 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-347"></a>

### MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8)

Workflow ID `MiniMaxH3ChunkedTwoPassMaskedLowSigmaPlanT8Advanced` · Menu `T8/MiniMax H3/Upscale/Advanced`

![MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-347.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `anchor_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_tile_size` | `INT` | 32 to 4096 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `overlap_blend` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `second_pass_audio_policy` | `COMBO` | Dropdown |
| Required | `spatial_fade` | `INT` | 0 to 4096 |
| Required | `spatial_overlap` | `INT` | 0 to 4096 |
| Required | `spatial_strategy` | `COMBO` | Dropdown |
| Required | `target_height` | `INT` | 32 to 16384 |
| Required | `target_width` | `INT` | 32 to 16384 |
| Required | `temporal_chunk_frames` | `INT` | 17 to 3600 |
| Required | `temporal_overlap_frames` | `INT` | 0 to 1700 |
| Required | `temporal_strategy` | `COMBO` | Dropdown |
| Required | `tile_height` | `INT` | 32 to 16384 |
| Required | `tile_width` | `INT` | 32 to 16384 |
| Required | `video_mask_policy` | `COMBO` | Dropdown |
| Output 1 | `plan` | `T8_H3_CHUNKED_TWO_PASS_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-348"></a>

### MiniMax H3 HyperVAE 2× 加载 (T8 EXP)

Workflow ID `MiniMaxH3HyperVAE2xLoaderEXPT8` · Menu `T8/MiniMax H3/VAE`

![MiniMax H3 HyperVAE 2× 加载 (T8 EXP) · wiring diagram](../docs-cn/art/node-348.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `absolute_path` | `STRING` | Text |
| Required | `vae_name` | `COMBO` | Dropdown |
| Output 1 | `video_vae` | `VAE` | VAE |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-349"></a>

### MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP)

Workflow ID `MiniMaxH3GlobalCoordinateTiledVAET8Advanced` · Menu `T8/MiniMax H3/VAE/Advanced`

![MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-349.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Output 1 | `video_vae` | `VAE` | VAE |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-350"></a>

### H3 Video Outpaint · Compose (EXP)

Workflow ID `MiniMaxH3VideoOutpaintComposeT8` · Menu `T8/MiniMax H3/Video Outpaint EXP`

![H3 Video Outpaint · Compose (EXP) · wiring diagram](../docs-cn/art/node-350.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_match` | `BOOLEAN` | Boolean |
| Required | `output_name` | `STRING` | Text |
| Required | `sampled` | `T8_H3_OUTPAINT_SAMPLED` | — |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `geometry_align` | `BOOLEAN` | Boolean |
| Optional | `source_mode` | `COMBO` | Dropdown |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `delivery_report` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-34.md) · [Next](ports-36.md)
