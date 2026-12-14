# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Auto Accept &amp; Continue / 自动接受续跑 (EXP/T8)](#node-91) | `MiniMaxH3LongVideoAutoQueueT8` | 10 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)](#node-92) | `MiniMaxH3LongVideoBackgroundStartT8` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)](#node-93) | `MiniMaxH3LongVideoOrchestratorT8` | 13 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)](#node-94) | `MiniMaxH3LongVideoComposeAcceptedT8` | 6 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)](#node-95) | `MiniMaxH3NFEResumeSamplerT8Advanced` | 12 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)](#node-96) | `MiniMaxH3FreeNoiseLongVideoT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)](#node-97) | `MiniMaxH3HyperFlowSingle8LongVideoEXPT8` | 23 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)](#node-98) | `MiniMaxH3HyperFlowLongVideoEXPT8` | 27 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)](#node-99) | `MiniMaxH3LongVideoInNodeLoopEffectsT8Advanced` | 47 / 13 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)](#node-100) | `MiniMaxH3LongVideoInNodeLoopT8Advanced` | 38 / 11 | `VIDEO` · `STRING` · `INT` |

<a name="node-91"></a>

### MiniMax H3 Auto Accept &amp; Continue / 自动接受续跑 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoAutoQueueT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Auto Accept   Continue / 自动接受续跑 (EXP/T8)"]
    A["audio_seam_policy · COMBO<br/>auto_accept · BOOLEAN<br/>bridge_ms · FLOAT<br/>candidate_json_path · STRING<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>accepted · BOOLEAN<br/>manifest_path · STRING<br/>final_video_path · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `auto_accept` | `BOOLEAN` | 接线输入 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `candidate_json_path` | `STRING` | 接线输入 |
| 必填 | `compose_when_complete` | `BOOLEAN` | 布尔值 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `job_id` | `STRING` | 接线输入 |
| 必填 | `replace_policy` | `COMBO` | 下拉选项 |
| 必填 | `strict_chain_identity` | `BOOLEAN` | 布尔值 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `accepted` | `BOOLEAN` | 布尔值 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `final_video_path` | `STRING` | 文本 |
| 输出 5 | `background_state_json` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-92"></a>

### MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoBackgroundStartT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)"]
    A["chain_id · STRING<br/>execution_mode · COMBO<br/>max_retries · INT<br/>release_policy · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["chain_id · STRING<br/>auto_accept · BOOLEAN<br/>job_id · STRING<br/>background_state_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `max_retries` | `INT` | 0 ～ 10 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `retry_delay_seconds` | `FLOAT` | 0.0 ～ 300.0 |
| 输出 1 | `chain_id` | `STRING` | 文本 |
| 输出 2 | `auto_accept` | `BOOLEAN` | 布尔值 |
| 输出 3 | `job_id` | `STRING` | 文本 |
| 输出 4 | `background_state_json` | `STRING` | 文本 |

<a name="node-93"></a>

### MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoOrchestratorT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)"]
    A["base_seed · INT<br/>chain_id · STRING<br/>context_frames · COMBO<br/>global_prompt · STRING<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["chain_id · STRING<br/>segment_index · INT<br/>length · INT<br/>context_frames · INT<br/>另有 18 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 1 | `chain_id` | `STRING` | 文本 |
| 输出 2 | `segment_index` | `INT` | 整数 |
| 输出 3 | `length` | `INT` | 整数 |
| 输出 4 | `context_frames` | `INT` | 整数 |
| 输出 5 | `trim_start_seconds` | `FLOAT` | 浮点数 |
| 输出 6 | `final_duration_seconds` | `FLOAT` | 浮点数 |
| 输出 7 | `timeline_start_seconds` | `FLOAT` | 浮点数 |
| 输出 8 | `timeline_end_seconds` | `FLOAT` | 浮点数 |
| 输出 9 | `save_context` | `BOOLEAN` | 布尔值 |
| 输出 10 | `is_final_segment` | `BOOLEAN` | 布尔值 |
| 输出 11 | `prompt` | `STRING` | 文本 |
| 输出 12 | `seed` | `INT` | 整数 |
| 输出 13 | `has_next` | `BOOLEAN` | 布尔值 |
| 输出 14 | `progress` | `FLOAT` | 浮点数 |
| 输出 15 | `plan_json` | `STRING` | 文本 |
| 输出 16 | `report_json` | `STRING` | 文本 |
| 输出 17 | `steps` | `INT` | 整数 |
| 输出 18 | `shift_video` | `FLOAT` | 浮点数 |
| 输出 19 | `shift_audio` | `FLOAT` | 浮点数 |
| 输出 20 | `sampler_name` | `COMBO` | 下拉选项 |
| 输出 21 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 22 | `sampling_summary` | `STRING` | 文本 |

<a name="node-94"></a>

### MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)

工作流标识 `MiniMaxH3LongVideoComposeAcceptedT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)"]
    A["audio_seam_policy · COMBO<br/>bridge_ms · FLOAT<br/>chain_id · STRING<br/>crf · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `require_final_segment` | `BOOLEAN` | 布尔值 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-95"></a>

### MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)

工作流标识 `MiniMaxH3NFEResumeSamplerT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)"]
    A["allow_replace_existing · BOOLEAN<br/>av_latent · LATENT<br/>checkpoint_path · STRING<br/>confirm_checkpoint_write · BOOLEAN<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>sampler · SAMPLER<br/>sigmas · SIGMAS<br/>status · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_replace_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `av_latent` | `LATENT` | 潜空间样本 |
| 必填 | `checkpoint_path` | `STRING` | 文本 |
| 必填 | `confirm_checkpoint_write` | `BOOLEAN` | 布尔值 |
| 必填 | `hash_chunk_megabytes` | `INT` | 1 ～ 64 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_contract_id` | `STRING` | 文本 |
| 必填 | `run_contract_json` | `STRING` | 文本 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `sampler` | `SAMPLER` | 采样器 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `status` | `STRING` | 文本 |
| 输出 5 | `checkpoint_path` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

<a name="node-96"></a>

### MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)

工作流标识 `MiniMaxH3FreeNoiseLongVideoT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)"]
    A["base_seed · INT<br/>mode · COMBO<br/>model · MODEL<br/>reuse_ratio · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `reuse_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-97"></a>

### MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowSingle8LongVideoEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)"]
    A["audio_seam_policy · COMBO<br/>audio_vae · VAE<br/>base_seed · INT<br/>bit_depth · COMBO<br/>另有 19 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_segments · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `color_match` | `BOOLEAN` | 布尔值 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `hyperflow_file` | `COMBO` | 下拉选项 |
| 必填 | `minimum_free_vram_mib` | `INT` | 0 ～ 65536 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_segments` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-98"></a>

### MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)

工作流标识 `MiniMaxH3HyperFlowLongVideoEXPT8`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)"]
    A["audio_seam_policy · COMBO<br/>audio_vae · VAE<br/>base_seed · INT<br/>bit_depth · COMBO<br/>另有 23 项"] -->|必填| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_segments · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `color_match` | `BOOLEAN` | 布尔值 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `hyperflow_file` | `COMBO` | 下拉选项 |
| 必填 | `low_height` | `INT` | 32 ～ 16384 |
| 必填 | `low_width` | `INT` | 32 ～ 16384 |
| 必填 | `minimum_free_vram_mib` | `INT` | 0 ～ 65536 |
| 必填 | `model_pass1` | `MODEL` | 扩散模型 |
| 必填 | `model_pass2` | `MODEL` | 扩散模型 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `upscaler_model` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_segments` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-99"></a>

### MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoInNodeLoopEffectsT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_seam_policy · COMBO<br/>另有 43 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>last_frame · IMAGE<br/>另有 9 项"] -->|可选| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_segments · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `context_audio` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `eav_end_video_progress` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `eav_g_hard_limit` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `eav_max_workspace_mib` | `INT` | 4 ～ 512 |
| 必填 | `eav_mode` | `COMBO` | 下拉选项 |
| 必填 | `eav_start_video_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `eav_tau` | `FLOAT` | -32.0 ～ 32.0 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `first_frame_reuse` | `COMBO` | 下拉选项 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `minimum_free_vram_mib` | `INT` | 0 ～ 65536 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `persistent_identity_interval` | `INT` | 1 ～ 32 |
| 必填 | `persistent_identity_strategy` | `COMBO` | 下拉选项 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `prompt_relay_mode` | `COMBO` | 下拉选项 |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `long_video_sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| 可选 | `persistent_identity_image` | `IMAGE` | 图像批次 |
| 可选 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 可选 | `source_motion` | `H3_T8_DANCE_MOTION` | — |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_segments` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-100"></a>

### MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)

工作流标识 `MiniMaxH3LongVideoInNodeLoopT8Advanced`　·　菜单 `T8/MiniMax H3/Long Video/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_seam_policy · COMBO<br/>另有 34 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>last_frame · IMAGE<br/>另有 7 项"] -->|可选| N
    N -->|输出| Z["video · VIDEO<br/>video_path · STRING<br/>manifest_path · STRING<br/>completed_segments · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_source_as_reference` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_mode` | `COMBO` | 下拉选项 |
| 必填 | `audio_seam_policy` | `COMBO` | 下拉选项 |
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `base_seed` | `INT` | 整数 |
| 必填 | `bit_depth` | `COMBO` | 下拉选项 |
| 必填 | `bridge_ms` | `FLOAT` | 0.0 ～ 50.0 |
| 必填 | `chain_id` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `context_audio` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `COMBO` | 下拉选项 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `first_frame_reuse` | `COMBO` | 下拉选项 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `model_id` | `STRING` | 文本 |
| 必填 | `persistent_identity_interval` | `INT` | 1 ～ 32 |
| 必填 | `persistent_identity_strategy` | `COMBO` | 下拉选项 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `render_window_frames` | `INT` | 整数 |
| 必填 | `resume_existing` | `BOOLEAN` | 布尔值 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `seed_policy` | `COMBO` | 下拉选项 |
| 必填 | `segment_prompts_json` | `STRING` | 文本 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `total_duration_seconds` | `FLOAT` | 浮点数 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `long_video_sampling_plan` | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` | — |
| 可选 | `persistent_identity_image` | `IMAGE` | 图像批次 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `manifest_path` | `STRING` | 文本 |
| 输出 4 | `completed_segments` | `INT` | 整数 |
| 输出 5 | `status` | `STRING` | 文本 |
| 输出 6 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
