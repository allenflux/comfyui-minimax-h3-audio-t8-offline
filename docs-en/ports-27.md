# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-26.md) · [Next](ports-28.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 RAFT Mask Propagation / 光流遮罩传播 (Advanced)](#node-261) | `MiniMaxH3RAFTMaskPropagationT8Advanced` | 13 / 0 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced)](#node-262) | `MiniMaxH3RAFTMotionAuditT8Advanced` | 9 / 0 | `IMAGE` · `STRING` · `FLOAT` … |
| [MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8)](#node-263) | `MiniMaxH3RavenGuardedLoaderT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8)](#node-264) | `MiniMaxH3RavenRequestAuditT8Advanced` | 11 / 0 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8)](#node-265) | `MiniMaxH3RavenStreamingProfileT8Advanced` | 7 / 0 | `INT` · `FLOAT` · `COMBO` … |
| [MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced)](#node-266) | `MiniMaxH3LanPaintAVCompositeT8Advanced` | 7 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced)](#node-267) | `MiniMaxH3LanPaintAVPrepareT8Advanced` | 7 / 1 | `LATENT` · `IMAGE` · `AUDIO` … |
| [MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced)](#node-268) | `MiniMaxH3SPEEDModalityStableNoiseT8Advanced` | 1 / 0 | `NOISE` |
| [MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced)](#node-269) | `MiniMaxH3SPEEDCalibrationWindowT8Advanced` | 7 / 0 | `IMAGE` · `INT` · `STRING` |
| [MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced)](#node-270) | `MiniMaxH3SPEEDModelVAEFingerprintT8Advanced` | 2 / 0 | `STRING` |

<a name="node-261"></a>

### MiniMax H3 RAFT Mask Propagation / 光流遮罩传播 (Advanced)

Workflow ID `MiniMaxH3RAFTMaskPropagationT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Optical Flow`

![MiniMax H3 RAFT Mask Propagation / 光流遮罩传播 (Advanced) · wiring diagram](../docs-cn/art/node-261.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_max_side` | `COMBO` | Dropdown |
| Required | `consistency_threshold` | `FLOAT` | 0.1 to 20.0 |
| Required | `extend_edges` | `BOOLEAN` | Boolean |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `keyframe_indices` | `STRING` | Text |
| Required | `keyframe_masks` | `MASK` | Mask |
| Required | `minimum_confidence` | `FLOAT` | 0.0 to 1.0 |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `model_type` | `COMBO` | Dropdown |
| Required | `pair_batch_size` | `INT` | 1 to 8 |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `propagated_masks` | `MASK` | Mask |
| Output 2 | `confidence_masks` | `MASK` | Mask |
| Output 3 | `preview` | `IMAGE` | Image batch |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-262"></a>

### MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced)

Workflow ID `MiniMaxH3RAFTMotionAuditT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental/Optical Flow`

![MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced) · wiring diagram](../docs-cn/art/node-262.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_max_side` | `COMBO` | Dropdown |
| Required | `consistency_check` | `BOOLEAN` | Boolean |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `model_type` | `COMBO` | Dropdown |
| Required | `pair_batch_size` | `INT` | 1 to 8 |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `scene_cut_threshold` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `flow_preview` | `IMAGE` | Image batch |
| Output 2 | `report_json` | `STRING` | Text |
| Output 3 | `mean_motion_px` | `FLOAT` | Float |
| Output 4 | `p95_motion_px` | `FLOAT` | Float |
| Output 5 | `scene_cut_count` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-263"></a>

### MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8)

Workflow ID `MiniMaxH3RavenGuardedLoaderT8Advanced` · Menu `T8/MiniMax H3/RAVEN Streaming/Experimental`

![MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-263.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `unet_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-264"></a>

### MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8)

Workflow ID `MiniMaxH3RavenRequestAuditT8Advanced` · Menu `T8/MiniMax H3/RAVEN Streaming/Experimental`

![MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-264.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_experimental_over_192` | `BOOLEAN` | Boolean |
| Required | `audio_shift` | `FLOAT` | 0.01 to 100.0 |
| Required | `enforcement` | `COMBO` | Dropdown |
| Required | `kv_cache_storage` | `COMBO` | Dropdown |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `sink` | `INT` | 0 to 64 |
| Required | `steps` | `INT` | 1 to 100 |
| Required | `video_shift` | `FLOAT` | 0.01 to 100.0 |
| Required | `window` | `INT` | 1 to 64 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |
| Output 4 | `compatible` | `BOOLEAN` | Boolean |
| Output 5 | `decision` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

<a name="node-265"></a>

### MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8)

Workflow ID `MiniMaxH3RavenStreamingProfileT8Advanced` · Menu `T8/MiniMax H3/RAVEN Streaming/Experimental`

![MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-265.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `manual_audio_shift` | `FLOAT` | 0.01 to 100.0 |
| Required | `manual_kv_cache_storage` | `COMBO` | Dropdown |
| Required | `manual_sink` | `INT` | 0 to 64 |
| Required | `manual_steps` | `INT` | 1 to 100 |
| Required | `manual_video_shift` | `FLOAT` | 0.01 to 100.0 |
| Required | `manual_window` | `INT` | 1 to 64 |
| Required | `preset` | `COMBO` | Dropdown |
| Output 1 | `steps` | `INT` | Integer |
| Output 2 | `video_shift` | `FLOAT` | Float |
| Output 3 | `audio_shift` | `FLOAT` | Float |
| Output 4 | `sink` | `INT` | Integer |
| Output 5 | `window` | `INT` | Integer |
| Output 6 | `kv_cache_storage` | `COMBO` | Dropdown |
| Output 7 | `profile_json` | `STRING` | Text |

<a name="node-266"></a>

### MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced)

Workflow ID `MiniMaxH3LanPaintAVCompositeT8Advanced` · Menu `T8/MiniMax H3/Repair/Experimental`

![MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced) · wiring diagram](../docs-cn/art/node-266.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_crossfade_seconds` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_intervals` | `STRING` | Text |
| Required | `repaired_audio` | `AUDIO` | Audio |
| Required | `repaired_frames` | `IMAGE` | Image batch |
| Required | `source_audio` | `AUDIO` | Audio |
| Required | `source_frames` | `IMAGE` | Image batch |
| Required | `video_blend_pixels` | `INT` | 1 to 101 |
| Optional | `video_mask` | `MASK` | Mask |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-267"></a>

### MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced)

Workflow ID `MiniMaxH3LanPaintAVPrepareT8Advanced` · Menu `T8/MiniMax H3/Repair/Experimental`

![MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced) · wiring diagram](../docs-cn/art/node-267.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_intervals` | `STRING` | Text |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `frame_policy` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `require_lanpaint_sampler` | `BOOLEAN` | Boolean |
| Required | `source_audio` | `AUDIO` | Audio |
| Required | `video_vae` | `VAE` | VAE |
| Optional | `video_mask` | `MASK` | Mask |
| Output 1 | `av_latent` | `LATENT` | Latent samples |
| Output 2 | `source_frames` | `IMAGE` | Image batch |
| Output 3 | `source_audio` | `AUDIO` | Audio |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-268"></a>

### MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced)

Workflow ID `MiniMaxH3SPEEDModalityStableNoiseT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced) · wiring diagram](../docs-cn/art/node-268.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `noise` | `NOISE` | — |

<a name="node-269"></a>

### MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced)

Workflow ID `MiniMaxH3SPEEDCalibrationWindowT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced) · wiring diagram](../docs-cn/art/node-269.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `length` | `INT` | Integer |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Required | `source_fps` | `FLOAT` | 0.01 to 1000.0 |
| Required | `start_seconds` | `FLOAT` | 0.0 to 86400.0 |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `frame_count` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-270"></a>

### MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced)

Workflow ID `MiniMaxH3SPEEDModelVAEFingerprintT8Advanced` · Menu `T8/MiniMax H3/SPEED/Experimental`

![MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced) · wiring diagram](../docs-cn/art/node-270.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_name` | `COMBO` | Dropdown |
| Required | `video_vae_name` | `COMBO` | Dropdown |
| Output 1 | `checkpoint_fingerprint` | `STRING` | Text |
| Output 2 | `vae_fingerprint` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-26.md) · [Next](ports-28.md)
