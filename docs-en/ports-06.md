# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MiniMaxH3PromptPacketRelayPlanT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Packet → Relay Plan / 编译提示词转时间线 (Advanced) · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_gaps` | `BOOLEAN` | Boolean |
| Required | `allow_overlaps` | `BOOLEAN` | Boolean |
| Required | `epsilon` | `FLOAT` | 1e-06 to 0.999999 |
| Required | `events_json` | `STRING` | Text |
| Required | `math_profile` | `COMBO` | Dropdown |
| Required | `prompt_packet` | `H3_T8_PROMPT_PACKET` | — |
| Required | `timing_mode` | `COMBO` | Dropdown |
| Optional | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `length` | `INT` | Integer |
| Output 4 | `timeline_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-52"></a>

### MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced)

Workflow ID `MiniMaxH3PromptRelayConditioningT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced) · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_source_as_reference` | `BOOLEAN` | Boolean |
| Required | `audio_denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `audio_vae` | `VAE` | VAE |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `execution_mode` | `COMBO` | Dropdown |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `prompt_primary_audio_ordinal` | `INT` | 0 to 9 |
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `ref_image_size` | `COMBO` | Dropdown |
| Required | `reference_video_policy` | `COMBO` | Dropdown |
| Required | `strict_prompt_tags` | `BOOLEAN` | Boolean |
| Required | `task_type` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `width` | `INT` | 32 to 16384 |
| Optional | `drive_audio` | `AUDIO` | Audio |
| Optional | `final_audio` | `AUDIO` | Audio |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Optional | `ref_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_images` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_video_audios` | `COMFY_AUTOGROW_V3` | — |
| Optional | `ref_videos` | `COMFY_AUTOGROW_V3` | — |
| Optional | `semantic_bridge` | `T8_SEMANTIC_BRIDGE` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `av_latent` | `LATENT` | Latent samples |
| Output 4 | `mux_audio` | `AUDIO` | Audio |
| Output 5 | `conditioned_prompt` | `STRING` | Text |
| Output 6 | `media_map_json` | `STRING` | Text |
| Output 7 | `report_json` | `STRING` | Text |

<a name="node-53"></a>

### MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced)

Workflow ID `MiniMaxH3PromptRelayEventT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced) · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `end` | `FLOAT` | 0.0 to 100000.0 |
| Required | `prompt` | `STRING` | Text |
| Required | `start` | `FLOAT` | 0.0 to 100000.0 |
| Optional | `previous_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 1 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 2 | `preview_json` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-54"></a>

### MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced)

Workflow ID `MiniMaxH3PromptRelayPlanT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced) · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_gaps` | `BOOLEAN` | Boolean |
| Required | `allow_overlaps` | `BOOLEAN` | Boolean |
| Required | `epsilon` | `FLOAT` | 1e-06 to 0.999999 |
| Required | `global_prompt` | `STRING` | Text |
| Required | `length` | `INT` | Integer |
| Required | `local_prompts` | `STRING` | Text |
| Required | `math_profile` | `COMBO` | Dropdown |
| Required | `time_ranges` | `STRING` | Text |
| Required | `timing_mode` | `COMBO` | Dropdown |
| Optional | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `compiled_prompt` | `STRING` | Text |
| Output 3 | `length` | `INT` | Integer |
| Output 4 | `timeline_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-55"></a>

### MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced)

Workflow ID `MiniMaxH3PromptRelayPreviewT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced) · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `ready` | `BOOLEAN` | Boolean |
| Output 3 | `event_count` | `INT` | Integer |
| Output 4 | `timeline_text` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-56"></a>

### MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced)

Workflow ID `MiniMaxH3PromptRelayQueryRouteT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced) · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `query_route` | `COMBO` | Dropdown |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-57"></a>

### MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced)

Workflow ID `MiniMaxH3PromptRelayResourceEstimateT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced) · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `additional_text_rows` | `INT` | 0 to 1000000 |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `keyframe_stills` | `INT` | 0 to 16 |
| Required | `manual_extra_packed_rows` | `INT` | 0 to 10000000 |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Required | `query_chunk_rows` | `INT` | 32 to 2048 |
| Required | `reference_images_match` | `INT` | 0 to 16 |
| Required | `reference_video_audio_seconds_each` | `FLOAT` | 0.0 to 900.0 |
| Required | `reference_video_count` | `INT` | 0 to 3 |
| Required | `reference_video_frames_each` | `INT` | Integer |
| Required | `reference_video_has_audio` | `BOOLEAN` | Boolean |
| Required | `standalone_reference_audio_count` | `INT` | 0 to 3 |
| Required | `standalone_reference_audio_seconds_each` | `FLOAT` | 0.0 to 900.0 |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `prompt_relay_plan` | `H3_T8_PROMPT_RELAY_PLAN` | — |
| Output 2 | `estimated_seq_len` | `INT` | Integer |
| Output 3 | `peak_explicit_bias_mib` | `FLOAT` | Float |
| Output 4 | `summary_text` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-58"></a>

### MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced)

Workflow ID `MiniMaxH3PromptRewriter8BT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced) · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `adapter_path` | `STRING` | Text |
| Required | `allow_hub_download` | `BOOLEAN` | Boolean |
| Required | `base_model_path` | `STRING` | Text |
| Required | `decoding` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | Dropdown |
| Required | `duration` | `INT` | Integer |
| Required | `free_comfy_models_before_load` | `BOOLEAN` | Boolean |
| Required | `load_policy` | `COMBO` | Dropdown |
| Required | `max_image_pixels` | `INT` | 1024 to 16777216 |
| Required | `max_new_tokens` | `INT` | 128 to 8192 |
| Required | `min_image_pixels` | `INT` | 1024 to 4194304 |
| Required | `prompt` | `STRING` | Text |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `task` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.01 to 2.0 |
| Required | `top_p` | `FLOAT` | 0.01 to 1.0 |
| Required | `unload_after_generate` | `BOOLEAN` | Boolean |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Output 1 | `enhanced_prompt` | `STRING` | Text |
| Output 2 | `integrated_multimodal_description` | `STRING` | Text |
| Output 3 | `overall_soundscape` | `STRING` | Text |
| Output 4 | `non_diegetic_music` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-59"></a>

### MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced)

Workflow ID `MiniMaxH3PromptRewriterUnloadT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced) · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `unload_now` | `BOOLEAN` | Boolean |
| Output 1 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-60"></a>

### MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced)

Workflow ID `MiniMaxH3QwenPrefixCacheStatsT8Advanced` · Menu `T8/MiniMax H3/Conditioning/Experimental`

![MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced) · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cache_handle` | `H3_T8_QWEN_PREFIX_CACHE` | — |
| Optional | `after_report` | `STRING` | Connected input |
| Output 1 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
