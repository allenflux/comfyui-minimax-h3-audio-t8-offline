# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)　·　[下一页](ports-28.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3RAFTMaskPropagationT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Optical Flow`

```mermaid
flowchart LR
    N["MiniMax H3 RAFT Mask Propagation / 光流遮罩传播 (Advanced)"]
    A["analysis_max_side · COMBO<br/>consistency_threshold · FLOAT<br/>extend_edges · BOOLEAN<br/>frames · IMAGE<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["propagated_masks · MASK<br/>confidence_masks · MASK<br/>preview · IMAGE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_max_side` | `COMBO` | 下拉选项 |
| 必填 | `consistency_threshold` | `FLOAT` | 0.1 ～ 20.0 |
| 必填 | `extend_edges` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `keyframe_indices` | `STRING` | 文本 |
| 必填 | `keyframe_masks` | `MASK` | 遮罩 |
| 必填 | `minimum_confidence` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `pair_batch_size` | `INT` | 1 ～ 8 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `propagated_masks` | `MASK` | 遮罩 |
| 输出 2 | `confidence_masks` | `MASK` | 遮罩 |
| 输出 3 | `preview` | `IMAGE` | 图像批次 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-262"></a>

### MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced)

工作流标识 `MiniMaxH3RAFTMotionAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental/Optical Flow`

```mermaid
flowchart LR
    N["MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced)"]
    A["analysis_max_side · COMBO<br/>consistency_check · BOOLEAN<br/>frames · IMAGE<br/>model_name · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["flow_preview · IMAGE<br/>report_json · STRING<br/>mean_motion_px · FLOAT<br/>p95_motion_px · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis_max_side` | `COMBO` | 下拉选项 |
| 必填 | `consistency_check` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `pair_batch_size` | `INT` | 1 ～ 8 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `scene_cut_threshold` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `flow_preview` | `IMAGE` | 图像批次 |
| 输出 2 | `report_json` | `STRING` | 文本 |
| 输出 3 | `mean_motion_px` | `FLOAT` | 浮点数 |
| 输出 4 | `p95_motion_px` | `FLOAT` | 浮点数 |
| 输出 5 | `scene_cut_count` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-263"></a>

### MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8)

工作流标识 `MiniMaxH3RavenGuardedLoaderT8Advanced`　·　菜单 `T8/MiniMax H3/RAVEN Streaming/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8)"]
    A["enforcement · COMBO<br/>lora_name · COMBO<br/>unet_name · COMBO<br/>weight_dtype · COMBO"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `unet_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-264"></a>

### MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8)

工作流标识 `MiniMaxH3RavenRequestAuditT8Advanced`　·　菜单 `T8/MiniMax H3/RAVEN Streaming/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8)"]
    A["allow_experimental_over_192 · BOOLEAN<br/>audio_shift · FLOAT<br/>enforcement · COMBO<br/>kv_cache_storage · COMBO<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>latent · LATENT<br/>compatible · BOOLEAN<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_experimental_over_192` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_shift` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `enforcement` | `COMBO` | 下拉选项 |
| 必填 | `kv_cache_storage` | `COMBO` | 下拉选项 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `sink` | `INT` | 0 ～ 64 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 必填 | `video_shift` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `window` | `INT` | 1 ～ 64 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `compatible` | `BOOLEAN` | 布尔值 |
| 输出 5 | `decision` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-265"></a>

### MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8)

工作流标识 `MiniMaxH3RavenStreamingProfileT8Advanced`　·　菜单 `T8/MiniMax H3/RAVEN Streaming/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8)"]
    A["manual_audio_shift · FLOAT<br/>manual_kv_cache_storage · COMBO<br/>manual_sink · INT<br/>manual_steps · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["steps · INT<br/>video_shift · FLOAT<br/>audio_shift · FLOAT<br/>sink · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `manual_audio_shift` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `manual_kv_cache_storage` | `COMBO` | 下拉选项 |
| 必填 | `manual_sink` | `INT` | 0 ～ 64 |
| 必填 | `manual_steps` | `INT` | 1 ～ 100 |
| 必填 | `manual_video_shift` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `manual_window` | `INT` | 1 ～ 64 |
| 必填 | `preset` | `COMBO` | 下拉选项 |
| 输出 1 | `steps` | `INT` | 整数 |
| 输出 2 | `video_shift` | `FLOAT` | 浮点数 |
| 输出 3 | `audio_shift` | `FLOAT` | 浮点数 |
| 输出 4 | `sink` | `INT` | 整数 |
| 输出 5 | `window` | `INT` | 整数 |
| 输出 6 | `kv_cache_storage` | `COMBO` | 下拉选项 |
| 输出 7 | `profile_json` | `STRING` | 文本 |

<a name="node-266"></a>

### MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced)

工作流标识 `MiniMaxH3LanPaintAVCompositeT8Advanced`　·　菜单 `T8/MiniMax H3/Repair/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced)"]
    A["audio_crossfade_seconds · FLOAT<br/>audio_intervals · STRING<br/>repaired_audio · AUDIO<br/>repaired_frames · IMAGE<br/>另有 3 项"] -->|必填| N
    B["video_mask · MASK"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_crossfade_seconds` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_intervals` | `STRING` | 文本 |
| 必填 | `repaired_audio` | `AUDIO` | 音频 |
| 必填 | `repaired_frames` | `IMAGE` | 图像批次 |
| 必填 | `source_audio` | `AUDIO` | 音频 |
| 必填 | `source_frames` | `IMAGE` | 图像批次 |
| 必填 | `video_blend_pixels` | `INT` | 1 ～ 101 |
| 可选 | `video_mask` | `MASK` | 遮罩 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-267"></a>

### MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced)

工作流标识 `MiniMaxH3LanPaintAVPrepareT8Advanced`　·　菜单 `T8/MiniMax H3/Repair/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced)"]
    A["audio_intervals · STRING<br/>audio_vae · VAE<br/>frame_policy · COMBO<br/>frames · IMAGE<br/>另有 3 项"] -->|必填| N
    B["video_mask · MASK"] -->|可选| N
    N -->|输出| Z["av_latent · LATENT<br/>source_frames · IMAGE<br/>source_audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_intervals` | `STRING` | 文本 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `frame_policy` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `require_lanpaint_sampler` | `BOOLEAN` | 布尔值 |
| 必填 | `source_audio` | `AUDIO` | 音频 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 可选 | `video_mask` | `MASK` | 遮罩 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `source_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `source_audio` | `AUDIO` | 音频 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-268"></a>

### MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced)

工作流标识 `MiniMaxH3SPEEDModalityStableNoiseT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced)"]
    A["seed · INT"] -->|必填| N
    N -->|输出| Z["noise · NOISE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `noise` | `NOISE` | — |

<a name="node-269"></a>

### MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced)

工作流标识 `MiniMaxH3SPEEDCalibrationWindowT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced)"]
    A["frames · IMAGE<br/>height · INT<br/>length · INT<br/>resize_mode · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>frame_count · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 必填 | `source_fps` | `FLOAT` | 0.01 ～ 1000.0 |
| 必填 | `start_seconds` | `FLOAT` | 0.0 ～ 86400.0 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `frame_count` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-270"></a>

### MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced)

工作流标识 `MiniMaxH3SPEEDModelVAEFingerprintT8Advanced`　·　菜单 `T8/MiniMax H3/SPEED/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced)"]
    A["checkpoint_name · COMBO<br/>video_vae_name · COMBO"] -->|必填| N
    N -->|输出| Z["checkpoint_fingerprint · STRING<br/>vae_fingerprint · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_name` | `COMBO` | 下拉选项 |
| 必填 | `video_vae_name` | `COMBO` | 下拉选项 |
| 输出 1 | `checkpoint_fingerprint` | `STRING` | 文本 |
| 输出 2 | `vae_fingerprint` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)　·　[下一页](ports-28.md)
