# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 TAEH3 Preview Capability / 快速预览能力 (Advanced EXP/T8)](#node-71) | `MiniMaxH3TAEH3PreviewCapabilityT8Advanced` | 0 / 0 | `BOOLEAN` · `STRING` |
| [H3 一采动态预览＋安全取消（TAEH3 EXP/T8）](#node-72) | `MiniMaxH3TAEH3SamplingPreviewEXPT8` | 11 / 0 | `MODEL` |
| [Tao / LTX · 串行生成与解码 (T8 EXP)](#node-73) | `MiniMaxH3PreparedVideoEXPT8` | 5 / 0 | `VIDEO` · `STRING` |
| [Tao / LTX · 读取已准备生成输入 (T8 EXP)](#node-74) | `MiniMaxH3PreparedGenerationBundleEXPT8` | 1 / 0 | `T8_PREPARED_GENERATION_BUNDLE` · `STRING` |
| [H3 → LTX 视频潜空间 / Learned Adapter (T8 EXP)](#node-75) | `MiniMaxH3LTXLatentAdapterEXPT8` | 10 / 0 | `LATENT` · `INT` · `FLOAT` … |
| [Latent Upscale by 32 / 32整除潜空间放大 (T8)](#node-76) | `MiniMaxH3LatentUpscaleBy32T8` | 5 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP)](#node-77) | `MiniMaxH3SubjectSafeRGBCompositeT8Advanced` | 11 / 2 | `IMAGE` · `MASK` · `AUDIO` … |
| [MiniMax H3 AV Latent Builder (T8 Advanced)](#node-78) | `MiniMaxH3AVLatentBuilderT8Advanced` | 2 / 0 | `LATENT` |
| [MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced)](#node-79) | `MiniMaxH3LearnedLatentUpscaleT8Advanced` | 11 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced)](#node-80) | `MiniMaxH3LearnedTwoPassParityPlanT8Advanced` | 4 / 0 | `SIGMAS` · `STRING` |

<a name="node-71"></a>

### MiniMax H3 TAEH3 Preview Capability / 快速预览能力 (Advanced EXP/T8)

Workflow ID `MiniMaxH3TAEH3PreviewCapabilityT8Advanced` · Menu `T8/MiniMax H3/Diagnostics/Experimental`

![MiniMax H3 TAEH3 Preview Capability / 快速预览能力 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `available` | `BOOLEAN` | Boolean |
| Output 2 | `active` | `BOOLEAN` | Boolean |
| Output 3 | `status` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-72"></a>

### H3 一采动态预览＋安全取消（TAEH3 EXP/T8）

Workflow ID `MiniMaxH3TAEH3SamplingPreviewEXPT8` · Menu `T8/MiniMax H3/Experimental`

![H3 一采动态预览＋安全取消（TAEH3 EXP/T8） · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint` | `COMBO` | Dropdown |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `fps` | `INT` | 1 to 24 |
| Required | `frames` | `INT` | 1 to 24 |
| Required | `jpeg_quality` | `INT` | 30 to 95 |
| Required | `latent_prefix` | `COMBO` | Dropdown |
| Required | `max_resolution` | `INT` | 64 to 512 |
| Required | `min_interval_ms` | `INT` | 0 to 60000 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `phase` | `COMBO` | Dropdown |
| Required | `update_every_steps` | `INT` | 1 to 1000 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-73"></a>

### Tao / LTX · 串行生成与解码 (T8 EXP)

Workflow ID `MiniMaxH3PreparedVideoEXPT8` · Menu `T8/MiniMax H3/Experimental Prepared Generation`

![Tao / LTX · 串行生成与解码 (T8 EXP) · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `chain_id` | `STRING` | Text |
| Required | `noise_seed` | `INT` | Integer |
| Required | `prepared_bundle` | `T8_PREPARED_GENERATION_BUNDLE` | — |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `serial_lease_path` | `STRING` | Text |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-74"></a>

### Tao / LTX · 读取已准备生成输入 (T8 EXP)

Workflow ID `MiniMaxH3PreparedGenerationBundleEXPT8` · Menu `T8/MiniMax H3/Experimental Prepared Generation`

![Tao / LTX · 读取已准备生成输入 (T8 EXP) · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prepared_bundle_path` | `STRING` | Text |
| Output 1 | `prepared_bundle` | `T8_PREPARED_GENERATION_BUNDLE` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-75"></a>

### H3 → LTX 视频潜空间 / Learned Adapter (T8 EXP)

Workflow ID `MiniMaxH3LTXLatentAdapterEXPT8` · Menu `T8/MiniMax H3/Latent`

![H3 → LTX 视频潜空间 / Learned Adapter (T8 EXP) · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `device` | `COMBO` | Dropdown |
| Required | `frame_policy` | `COMBO` | Dropdown |
| Required | `h3_latent` | `LATENT` | Latent samples |
| Required | `model_directory` | `STRING` | Text |
| Required | `normalization` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `reference_prefix_latents` | `INT` | Integer |
| Required | `source_directory` | `STRING` | Text |
| Required | `source_fps` | `FLOAT` | Float |
| Required | `source_frames` | `INT` | Integer |
| Output 1 | `ltx_video_latent` | `LATENT` | Latent samples |
| Output 2 | `original_h3_av` | `LATENT` | Latent samples |
| Output 3 | `output_frames` | `INT` | Integer |
| Output 4 | `output_fps` | `FLOAT` | Float |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-76"></a>

### Latent Upscale by 32 / 32整除潜空间放大 (T8)

Workflow ID `MiniMaxH3LatentUpscaleBy32T8` · Menu `T8/MiniMax H3/Latent`

![Latent Upscale by 32 / 32整除潜空间放大 (T8) · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `alignment_policy` | `COMBO` | Dropdown |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `pixels_per_latent` | `COMBO` | Dropdown |
| Required | `scale_by` | `FLOAT` | 1.0 to 8.0 |
| Required | `upscale_method` | `COMBO` | Dropdown |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-77"></a>

### MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP)

Workflow ID `MiniMaxH3SubjectSafeRGBCompositeT8Advanced` · Menu `T8/MiniMax H3/Latent Upscale/Experimental`

![MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP) · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate` | `BOOLEAN` | Boolean |
| Required | `base_frames` | `IMAGE` | Image batch |
| Required | `chunk_frames` | `INT` | 1 to 32 |
| Required | `mask_frame_policy` | `COMBO` | Dropdown |
| Required | `mask_mode` | `COMBO` | Dropdown |
| Required | `maximum_centroid_jump` | `FLOAT` | 0.0 to 1.0 |
| Required | `maximum_subject_area` | `FLOAT` | 0.0 to 1.0 |
| Required | `minimum_subject_area` | `FLOAT` | 0.0 to 1.0 |
| Required | `refined_frames` | `IMAGE` | Image batch |
| Required | `strictness` | `COMBO` | Dropdown |
| Required | `subject_alpha` | `MASK` | Mask |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `protect_mask` | `MASK` | Mask |
| Output 1 | `selected` | `IMAGE` | Image batch |
| Output 2 | `candidate` | `IMAGE` | Image batch |
| Output 3 | `source` | `IMAGE` | Image batch |
| Output 4 | `used_alpha` | `MASK` | Mask |
| Output 5 | `audio` | `AUDIO` | Audio |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-78"></a>

### MiniMax H3 AV Latent Builder (T8 Advanced)

Workflow ID `MiniMaxH3AVLatentBuilderT8Advanced` · Menu `T8/MiniMax H3/Latent/Advanced`

![MiniMax H3 AV Latent Builder (T8 Advanced) · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_latent` | `LATENT` | Latent samples |
| Required | `video_latent` | `LATENT` | Latent samples |
| Output 1 | `av_latent` | `LATENT` | Latent samples |

<a name="node-79"></a>

### MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced)

Workflow ID `MiniMaxH3LearnedLatentUpscaleT8Advanced` · Menu `T8/MiniMax H3/Latent/Experimental`

![MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced) · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `aspect_policy` | `COMBO` | Dropdown |
| Required | `av_latent` | `LATENT` | Latent samples |
| Required | `max_anisotropy` | `FLOAT` | 1.0 to 2.0 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `scale_by` | `FLOAT` | 1.0 to 4.0 |
| Required | `size_mode` | `COMBO` | Dropdown |
| Required | `target_height` | `INT` | 32 to 4096 |
| Required | `target_megapixels` | `FLOAT` | 0.01 to 8.0 |
| Required | `target_width` | `INT` | 32 to 4096 |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-80"></a>

### MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced)

Workflow ID `MiniMaxH3LearnedTwoPassParityPlanT8Advanced` · Menu `T8/MiniMax H3/Latent/Experimental`

![MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced) · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_steps` | `INT` | 2 to 1000 |
| Required | `coarse_steps` | `INT` | 1 to 999 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `refine_steps` | `INT` | 3 to 5 |
| Output 1 | `coarse_sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `refine_sigmas` | `SIGMAS` | Sigma schedule |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
