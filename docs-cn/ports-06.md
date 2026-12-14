# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [MiniMax H3 Prompt Packet → Relay Plan / 编译提示词转时间线 (Advanced)](#node-51) | `MiniMaxH3PromptPacketRelayPlanT8Advanced` | 7 / 1 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced)](#node-52) | `MiniMaxH3PromptRelayConditioningT8Advanced` | 17 / 9 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced)](#node-53) | `MiniMaxH3PromptRelayEventT8Advanced` | 4 / 1 | `H3_T8_PROMPT_RELAY_EVENTS` · `STRING` |
| [MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced)](#node-54) | `MiniMaxH3PromptRelayPlanT8Advanced` | 9 / 1 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced)](#node-55) | `MiniMaxH3PromptRelayPreviewT8Advanced` | 1 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `BOOLEAN` · `INT` … |
| [MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced)](#node-56) | `MiniMaxH3PromptRelayQueryRouteT8Advanced` | 2 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced)](#node-57) | `MiniMaxH3PromptRelayResourceEstimateT8Advanced` | 15 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced)](#node-58) | `MiniMaxH3PromptRewriter8BT8Advanced` | 18 / 2 | `STRING` |
| [MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced)](#node-59) | `MiniMaxH3PromptRewriterUnloadT8Advanced` | 1 / 0 | `STRING` |
| [MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced)](#node-60) | `MiniMaxH3QwenPrefixCacheStatsT8Advanced` | 1 / 1 | `STRING` |

<a name="node-51"></a>

### MiniMax H3 Prompt Packet → Relay Plan / 编译提示词转时间线 (Advanced)

工作流标识 `MiniMaxH3PromptPacketRelayPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Packet   Relay Plan / 编译提示词转时间线 (Advanced)"]
    A["allow_gaps · BOOLEAN<br/>allow_overlaps · BOOLEAN<br/>epsilon · FLOAT<br/>events_json · STRING<br/>另有 3 项"] -->|必填| N
    B["prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS"] -->|可选| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>compiled_prompt · STRING<br/>length · INT<br/>timeline_json · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_gaps` | `BOOLEAN` | 布尔值 |
| 必填 | `allow_overlaps` | `BOOLEAN` | 布尔值 |
| 必填 | `epsilon` | `FLOAT` | 1e-06 ～ 0.999999 |
| 必填 | `events_json` | `STRING` | 文本 |
| 必填 | `math_profile` | `COMBO` | 下拉选项 |
| 必填 | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| 必填 | `timing_mode` | `COMBO` | 下拉选项 |
| 可选 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `length` | `INT` | 整数 |
| 输出 4 | `timeline_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-52"></a>

### MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced)

工作流标识 `MiniMaxH3PromptRelayConditioningT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced)"]
    A["add_source_as_reference · BOOLEAN<br/>audio_denoise_strength · FLOAT<br/>audio_mode · COMBO<br/>audio_vae · VAE<br/>另有 13 项"] -->|必填| N
    B["drive_audio · AUDIO<br/>final_audio · AUDIO<br/>first_frame · IMAGE<br/>last_frame · IMAGE<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>av_latent · LATENT<br/>mux_audio · AUDIO<br/>另有 3 项"]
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
| 必填 | `audio_vae` | `VAE` | 图像编解码器 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `execution_mode` | `COMBO` | 下拉选项 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `prompt_primary_audio_ordinal` | `INT` | 0 ～ 9 |
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `ref_image_size` | `COMBO` | 下拉选项 |
| 必填 | `reference_video_policy` | `COMBO` | 下拉选项 |
| 必填 | `strict_prompt_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `task_type` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 可选 | `drive_audio` | `AUDIO` | 音频 |
| 可选 | `final_audio` | `AUDIO` | 音频 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 可选 | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `av_latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `mux_audio` | `AUDIO` | 音频 |
| 输出 5 | `conditioned_prompt` | `STRING` | 文本 |
| 输出 6 | `media_map_json` | `STRING` | 文本 |
| 输出 7 | `report_json` | `STRING` | 文本 |

<a name="node-53"></a>

### MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced)

工作流标识 `MiniMaxH3PromptRelayEventT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced)"]
    A["enabled · BOOLEAN<br/>end · FLOAT<br/>prompt · STRING<br/>start · FLOAT"] -->|必填| N
    B["previous_events · H3_T8_PROMPT_RELAY_EVENTS"] -->|可选| N
    N -->|输出| Z["prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS<br/>preview_json · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `end` | `FLOAT` | 0.0 ～ 100000.0 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `start` | `FLOAT` | 0.0 ～ 100000.0 |
| 可选 | `previous_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 1 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 2 | `preview_json` | `STRING` | 文本 |
| 输出 3 | `report_json` | `STRING` | 文本 |

<a name="node-54"></a>

### MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced)

工作流标识 `MiniMaxH3PromptRelayPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced)"]
    A["allow_gaps · BOOLEAN<br/>allow_overlaps · BOOLEAN<br/>epsilon · FLOAT<br/>global_prompt · STRING<br/>另有 5 项"] -->|必填| N
    B["prompt_relay_events · H3_T8_PROMPT_RELAY_EVENTS"] -->|可选| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>compiled_prompt · STRING<br/>length · INT<br/>timeline_json · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_gaps` | `BOOLEAN` | 布尔值 |
| 必填 | `allow_overlaps` | `BOOLEAN` | 布尔值 |
| 必填 | `epsilon` | `FLOAT` | 1e-06 ～ 0.999999 |
| 必填 | `global_prompt` | `STRING` | 文本 |
| 必填 | `length` | `INT` | 整数 |
| 必填 | `local_prompts` | `STRING` | 文本 |
| 必填 | `math_profile` | `COMBO` | 下拉选项 |
| 必填 | `time_ranges` | `STRING` | 文本 |
| 必填 | `timing_mode` | `COMBO` | 下拉选项 |
| 可选 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `compiled_prompt` | `STRING` | 文本 |
| 输出 3 | `length` | `INT` | 整数 |
| 输出 4 | `timeline_json` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-55"></a>

### MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced)

工作流标识 `MiniMaxH3PromptRelayPreviewT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced)"]
    A["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN"] -->|必填| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>ready · BOOLEAN<br/>event_count · INT<br/>timeline_text · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `ready` | `BOOLEAN` | 布尔值 |
| 输出 3 | `event_count` | `INT` | 整数 |
| 输出 4 | `timeline_text` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-56"></a>

### MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced)

工作流标识 `MiniMaxH3PromptRelayQueryRouteT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced)"]
    A["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>query_route · COMBO"] -->|必填| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `query_route` | `COMBO` | 下拉选项 |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-57"></a>

### MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced)

工作流标识 `MiniMaxH3PromptRelayResourceEstimateT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced)"]
    A["additional_text_rows · INT<br/>height · INT<br/>keyframe_stills · INT<br/>manual_extra_packed_rows · INT<br/>另有 11 项"] -->|必填| N
    N -->|输出| Z["prompt_relay_plan · H3_T8_PROMPT_RELAY_PLAN<br/>estimated_seq_len · INT<br/>peak_explicit_bias_mib · FLOAT<br/>summary_text · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `additional_text_rows` | `INT` | 0 ～ 1000000 |
| 必填 | `height` | `INT` | 32 ～ 16384 |
| 必填 | `keyframe_stills` | `INT` | 0 ～ 16 |
| 必填 | `manual_extra_packed_rows` | `INT` | 0 ～ 10000000 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 必填 | `query_chunk_rows` | `INT` | 32 ～ 2048 |
| 必填 | `reference_images_match` | `INT` | 0 ～ 16 |
| 必填 | `reference_video_audio_seconds_each` | `FLOAT` | 0.0 ～ 900.0 |
| 必填 | `reference_video_count` | `INT` | 0 ～ 3 |
| 必填 | `reference_video_frames_each` | `INT` | 整数 |
| 必填 | `reference_video_has_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `standalone_reference_audio_count` | `INT` | 0 ～ 3 |
| 必填 | `standalone_reference_audio_seconds_each` | `FLOAT` | 0.0 ～ 900.0 |
| 必填 | `width` | `INT` | 32 ～ 16384 |
| 输出 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| 输出 2 | `estimated_seq_len` | `INT` | 整数 |
| 输出 3 | `peak_explicit_bias_mib` | `FLOAT` | 浮点数 |
| 输出 4 | `summary_text` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-58"></a>

### MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced)

工作流标识 `MiniMaxH3PromptRewriter8BT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced)"]
    A["adapter_path · STRING<br/>allow_hub_download · BOOLEAN<br/>base_model_path · STRING<br/>decoding · COMBO<br/>另有 14 项"] -->|必填| N
    B["first_frame · IMAGE<br/>last_frame · IMAGE"] -->|可选| N
    N -->|输出| Z["enhanced_prompt · STRING<br/>integrated_multimodal_description · STRING<br/>overall_soundscape · STRING<br/>non_diegetic_music · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `adapter_path` | `STRING` | 文本 |
| 必填 | `allow_hub_download` | `BOOLEAN` | 布尔值 |
| 必填 | `base_model_path` | `STRING` | 文本 |
| 必填 | `decoding` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `INT` | 整数 |
| 必填 | `free_comfy_models_before_load` | `BOOLEAN` | 布尔值 |
| 必填 | `load_policy` | `COMBO` | 下拉选项 |
| 必填 | `max_image_pixels` | `INT` | 1024 ～ 16777216 |
| 必填 | `max_new_tokens` | `INT` | 128 ～ 8192 |
| 必填 | `min_image_pixels` | `INT` | 1024 ～ 4194304 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `task` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.01 ～ 2.0 |
| 必填 | `top_p` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `unload_after_generate` | `BOOLEAN` | 布尔值 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 输出 1 | `enhanced_prompt` | `STRING` | 文本 |
| 输出 2 | `integrated_multimodal_description` | `STRING` | 文本 |
| 输出 3 | `overall_soundscape` | `STRING` | 文本 |
| 输出 4 | `non_diegetic_music` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-59"></a>

### MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced)

工作流标识 `MiniMaxH3PromptRewriterUnloadT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced)"]
    A["unload_now · BOOLEAN"] -->|必填| N
    N -->|输出| Z["report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `unload_now` | `BOOLEAN` | 布尔值 |
| 输出 1 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-60"></a>

### MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced)

工作流标识 `MiniMaxH3QwenPrefixCacheStatsT8Advanced`　·　菜单 `T8/MiniMax H3/Conditioning/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced)"]
    A["cache_handle · H3_T8_QWEN_PREFIX_CACHE"] -->|必填| N
    B["after_report · STRING"] -->|可选| N
    N -->|输出| Z["report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cache_handle` | `H3_T8_QWEN_PREFIX_CACHE` | — |
| 可选 | `after_report` | `STRING` | 接线输入 |
| 输出 1 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
