# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3TAEH3PreviewCapabilityT8Advanced`　·　菜单 `T8/MiniMax H3/Diagnostics/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 TAEH3 Preview Capability / 快速预览能力 (Advanced EXP/T8)"]
    N -->|输出| Z["available · BOOLEAN<br/>active · BOOLEAN<br/>status · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `available` | `BOOLEAN` | 布尔值 |
| 输出 2 | `active` | `BOOLEAN` | 布尔值 |
| 输出 3 | `status` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-72"></a>

### H3 一采动态预览＋安全取消（TAEH3 EXP/T8）

工作流标识 `MiniMaxH3TAEH3SamplingPreviewEXPT8`　·　菜单 `T8/MiniMax H3/Experimental`

```mermaid
flowchart LR
    N["H3 一采动态预览 安全取消 TAEH3 EXP/T8"]
    A["checkpoint · COMBO<br/>enabled · BOOLEAN<br/>fps · INT<br/>frames · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `fps` | `INT` | 1 ～ 24 |
| 必填 | `frames` | `INT` | 1 ～ 24 |
| 必填 | `jpeg_quality` | `INT` | 30 ～ 95 |
| 必填 | `latent_prefix` | `COMBO` | 下拉选项 |
| 必填 | `max_resolution` | `INT` | 64 ～ 512 |
| 必填 | `min_interval_ms` | `INT` | 0 ～ 60000 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `phase` | `COMBO` | 下拉选项 |
| 必填 | `update_every_steps` | `INT` | 1 ～ 1000 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-73"></a>

### Tao / LTX · 串行生成与解码 (T8 EXP)

工作流标识 `MiniMaxH3PreparedVideoEXPT8`　·　菜单 `T8/MiniMax H3/Experimental Prepared Generation`

```mermaid
flowchart LR
    N["Tao / LTX · 串行生成与解码 (T8 EXP)"]
    A["chain_id · STRING<br/>noise_seed · INT<br/>prepared_bundle · T8_PREPARED_GENERATION_BUNDLE<br/>resume_existing · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `prepared_bundle` | `T8_PREPARED_GENERATION_BUNDLE` | — |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `serial_lease_path` | `STRING` | 文本 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `saved_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-74"></a>

### Tao / LTX · 读取已准备生成输入 (T8 EXP)

工作流标识 `MiniMaxH3PreparedGenerationBundleEXPT8`　·　菜单 `T8/MiniMax H3/Experimental Prepared Generation`

```mermaid
flowchart LR
    N["Tao / LTX · 读取已准备生成输入 (T8 EXP)"]
    A["prepared_bundle_path · STRING"] -->|必填| N
    N -->|输出| Z["prepared_bundle · T8_PREPARED_GENERATION_BUNDLE<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prepared_bundle_path` | `STRING` | 文本 |
| 输出 1 | `prepared_bundle` | `T8_PREPARED_GENERATION_BUNDLE` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-75"></a>

### H3 → LTX 视频潜空间 / Learned Adapter (T8 EXP)

工作流标识 `MiniMaxH3LTXLatentAdapterEXPT8`　·　菜单 `T8/MiniMax H3/Latent`

```mermaid
flowchart LR
    N["H3   LTX 视频潜空间 / Learned Adapter (T8 EXP)"]
    A["device · COMBO<br/>frame_policy · COMBO<br/>h3_latent · LATENT<br/>model_directory · STRING<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["ltx_video_latent · LATENT<br/>original_h3_av · LATENT<br/>output_frames · INT<br/>output_fps · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `frame_policy` | `COMBO` | 下拉选项 |
| 必填 | `h3_latent` | `LATENT` | 潜空间样本 |
| 必填 | `model_directory` | `STRING` | 文本 |
| 必填 | `normalization` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `reference_prefix_latents` | `INT` | 整数 |
| 必填 | `source_directory` | `STRING` | 文本 |
| 必填 | `source_fps` | `FLOAT` | 浮点数 |
| 必填 | `source_frames` | `INT` | 整数 |
| 输出 1 | `ltx_video_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `original_h3_av` | `LATENT` | 潜空间样本 |
| 输出 3 | `output_frames` | `INT` | 整数 |
| 输出 4 | `output_fps` | `FLOAT` | 浮点数 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-76"></a>

### Latent Upscale by 32 / 32整除潜空间放大 (T8)

工作流标识 `MiniMaxH3LatentUpscaleBy32T8`　·　菜单 `T8/MiniMax H3/Latent`

```mermaid
flowchart LR
    N["Latent Upscale by 32 / 32整除潜空间放大 (T8)"]
    A["alignment_policy · COMBO<br/>latent · LATENT<br/>pixels_per_latent · COMBO<br/>scale_by · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["latent · LATENT<br/>width · INT<br/>height · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `alignment_policy` | `COMBO` | 下拉选项 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `pixels_per_latent` | `COMBO` | 下拉选项 |
| 必填 | `scale_by` | `FLOAT` | 1.0 ～ 8.0 |
| 必填 | `upscale_method` | `COMBO` | 下拉选项 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-77"></a>

### MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP)

工作流标识 `MiniMaxH3SubjectSafeRGBCompositeT8Advanced`　·　菜单 `T8/MiniMax H3/Latent Upscale/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP)"]
    A["accept_candidate · BOOLEAN<br/>base_frames · IMAGE<br/>chunk_frames · INT<br/>mask_frame_policy · COMBO<br/>另有 7 项"] -->|必填| N
    B["audio · AUDIO<br/>protect_mask · MASK"] -->|可选| N
    N -->|输出| Z["selected · IMAGE<br/>candidate · IMAGE<br/>source · IMAGE<br/>used_alpha · MASK<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate` | `BOOLEAN` | 布尔值 |
| 必填 | `base_frames` | `IMAGE` | 图像批次 |
| 必填 | `chunk_frames` | `INT` | 1 ～ 32 |
| 必填 | `mask_frame_policy` | `COMBO` | 下拉选项 |
| 必填 | `mask_mode` | `COMBO` | 下拉选项 |
| 必填 | `maximum_centroid_jump` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `maximum_subject_area` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `minimum_subject_area` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `refined_frames` | `IMAGE` | 图像批次 |
| 必填 | `strictness` | `COMBO` | 下拉选项 |
| 必填 | `subject_alpha` | `MASK` | 遮罩 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `protect_mask` | `MASK` | 遮罩 |
| 输出 1 | `selected` | `IMAGE` | 图像批次 |
| 输出 2 | `candidate` | `IMAGE` | 图像批次 |
| 输出 3 | `source` | `IMAGE` | 图像批次 |
| 输出 4 | `used_alpha` | `MASK` | 遮罩 |
| 输出 5 | `audio` | `AUDIO` | 音频 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-78"></a>

### MiniMax H3 AV Latent Builder (T8 Advanced)

工作流标识 `MiniMaxH3AVLatentBuilderT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 AV Latent Builder (T8 Advanced)"]
    A["audio_latent · LATENT<br/>video_latent · LATENT"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_latent` | `LATENT` | 潜空间样本 |
| 必填 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |

<a name="node-79"></a>

### MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced)

工作流标识 `MiniMaxH3LearnedLatentUpscaleT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced)"]
    A["aspect_policy · COMBO<br/>av_latent · LATENT<br/>max_anisotropy · FLOAT<br/>model_name · COMBO<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["av_latent · LATENT<br/>width · INT<br/>height · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `aspect_policy` | `COMBO` | 下拉选项 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `max_anisotropy` | `FLOAT` | 1.0 ～ 2.0 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `scale_by` | `FLOAT` | 1.0 ～ 4.0 |
| 必填 | `size_mode` | `COMBO` | 下拉选项 |
| 必填 | `target_height` | `INT` | 32 ～ 4096 |
| 必填 | `target_megapixels` | `FLOAT` | 0.01 ～ 8.0 |
| 必填 | `target_width` | `INT` | 32 ～ 4096 |
| 输出 1 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-80"></a>

### MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced)

工作流标识 `MiniMaxH3LearnedTwoPassParityPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Latent/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced)"]
    A["base_steps · INT<br/>coarse_steps · INT<br/>model · MODEL<br/>refine_steps · INT"] -->|必填| N
    N -->|输出| Z["coarse_sigmas · SIGMAS<br/>refine_sigmas · SIGMAS<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_steps` | `INT` | 2 ～ 1000 |
| 必填 | `coarse_steps` | `INT` | 1 ～ 999 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `refine_steps` | `INT` | 3 ～ 5 |
| 输出 1 | `coarse_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `refine_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
