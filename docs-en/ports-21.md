# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 FlashVSR Plan / 质量与显存计划 (T8 Advanced EXP)](#node-201) | `MiniMaxH3FlashVSRExecutionPlanT8Advanced` | 9 / 0 | `H3_T8_FLASHVSR_PLAN` · `STRING` |
| [MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP)](#node-202) | `MiniMaxH3FlashVSRRestoreT8Advanced` | 7 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced)](#node-203) | `MiniMaxH3RealBasicVSRRestoreT8Advanced` | 9 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [Official Topaz · 环境检查 (T8 EXP)](#node-204) | `MiniMaxH3TopazEnvironmentEXPT8` | 3 / 0 | `T8_OFFICIAL_TOPAZ_RUNTIME` · `STRING` |
| [Official Topaz · 视频插帧 (T8 EXP)](#node-205) | `MiniMaxH3TopazFrameInterpolationEXPT8` | 6 / 5 | `VIDEO` · `STRING` |
| [Official Topaz · 视频高清增强 (T8 EXP)](#node-206) | `MiniMaxH3TopazVideoEXPT8` | 6 / 21 | `VIDEO` · `STRING` |
| [MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8)](#node-207) | `MiniMaxH3PromptBudgetCompilerT8Advanced` | 10 / 1 | `STRING` · `BOOLEAN` · `INT` |
| [MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8)](#node-208) | `MiniMaxH3PromptProviderRouterT8Advanced` | 20 / 2 | `STRING` |
| [MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8)](#node-209) | `MiniMaxH3PromptSemanticContractAuditT8Advanced` | 7 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced)](#node-210) | `MiniMaxH3AVSigmaSameNFERedistributionT8Advanced` | 9 / 0 | `SIGMAS` · `INT` · `STRING` |

<a name="node-201"></a>

### MiniMax H3 FlashVSR Plan / 质量与显存计划 (T8 Advanced EXP)

Workflow ID `MiniMaxH3FlashVSRExecutionPlanT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

![MiniMax H3 FlashVSR Plan / 质量与显存计划 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_attention_budget` | `FLOAT` | 1.5 to 2.0 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `kv_retention` | `FLOAT` | 1.0 to 3.0 |
| Required | `local_radius` | `INT` | 9 to 11 |
| Required | `memory_policy` | `COMBO` | Dropdown |
| Required | `quality_profile` | `COMBO` | Dropdown |
| Required | `spatial_strategy` | `COMBO` | Dropdown |
| Required | `tile_overlap` | `INT` | 0 to 128 |
| Required | `tile_size` | `INT` | 128 to 1024 |
| Output 1 | `plan` | `H3_T8_FLASHVSR_PLAN` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-202"></a>

### MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP)

Workflow ID `MiniMaxH3FlashVSRRestoreT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

![MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP) · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color_fix` | `BOOLEAN` | Boolean |
| Required | `flashvsr_model` | `H3_T8_FLASHVSR_MODEL` | — |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `plan` | `H3_T8_FLASHVSR_PLAN` | — |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `scale` | `INT` | 2 to 4 |
| Required | `seed` | `INT` | Integer |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `restored_frames` | `IMAGE` | Image batch |
| Output 2 | `source_frames` | `IMAGE` | Image batch |
| Output 3 | `audio` | `AUDIO` | Audio |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-203"></a>

### MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced)

Workflow ID `MiniMaxH3RealBasicVSRRestoreT8Advanced` · Menu `T8/MiniMax H3/Post FX/Experimental/Temporal Restoration`

![MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced) · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `checkpoint_branch` | `COMBO` | Dropdown |
| Required | `chunk_frames` | `INT` | 2 to 32 |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `output_mode` | `COMBO` | Dropdown |
| Required | `overlap_frames` | `INT` | 0 to 16 |
| Required | `precision` | `COMBO` | Dropdown |
| Required | `release_policy` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `restored_frames` | `IMAGE` | Image batch |
| Output 2 | `source_frames` | `IMAGE` | Image batch |
| Output 3 | `audio` | `AUDIO` | Audio |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-204"></a>

### Official Topaz · 环境检查 (T8 EXP)

Workflow ID `MiniMaxH3TopazEnvironmentEXPT8` · Menu `T8/MiniMax H3/Post FX/Topaz`

![Official Topaz · 环境检查 (T8 EXP) · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `install_directory` | `STRING` | Text |
| Required | `model_data_directory` | `STRING` | Text |
| Required | `model_definitions_directory` | `STRING` | Text |
| Output 1 | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| Output 2 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-205"></a>

### Official Topaz · 视频插帧 (T8 EXP)

Workflow ID `MiniMaxH3TopazFrameInterpolationEXPT8` · Menu `T8/MiniMax H3/Post FX/Topaz`

![Official Topaz · 视频插帧 (T8 EXP) · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `duplicate_threshold` | `FLOAT` | -0.01 to 0.2 |
| Required | `model_id` | `COMBO` | Dropdown |
| Required | `multiplier` | `COMBO` | Dropdown |
| Required | `source_video` | `VIDEO` | Video |
| Required | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| Required | `vram_fraction` | `FLOAT` | 0.1 to 1.0 |
| Optional | `custom_model_id` | `STRING` | Text |
| Optional | `engine_instances` | `INT` | 0 to 3 |
| Optional | `gpu_device_index` | `INT` | 0 to 15 |
| Optional | `output_directory` | `STRING` | Text |
| Optional | `output_profile` | `COMBO` | Dropdown |
| Output 1 | `interpolated_video` | `VIDEO` | Video |
| Output 2 | `source_video` | `VIDEO` | Video |
| Output 3 | `saved_path` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-206"></a>

### Official Topaz · 视频高清增强 (T8 EXP)

Workflow ID `MiniMaxH3TopazVideoEXPT8` · Menu `T8/MiniMax H3/Post FX/Topaz`

![Official Topaz · 视频高清增强 (T8 EXP) · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_id` | `COMBO` | Dropdown |
| Required | `parameters_json` | `STRING` | Text |
| Required | `scale` | `COMBO` | Dropdown |
| Required | `source_video` | `VIDEO` | Video |
| Required | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| Required | `vram_fraction` | `FLOAT` | 0.1 to 1.0 |
| Optional | `add_noise` | `FLOAT` | 0.0 to 0.1 |
| Optional | `auto_estimate_frames` | `INT` | 1 to 100 |
| Optional | `compression` | `FLOAT` | -1.0 to 1.0 |
| Optional | `custom_model_id` | `STRING` | Text |
| Optional | `details` | `FLOAT` | -1.0 to 1.0 |
| Optional | `engine_instances` | `INT` | 0 to 3 |
| Optional | `gpu_device_index` | `INT` | 0 to 15 |
| Optional | `grain` | `FLOAT` | 0.0 to 1.0 |
| Optional | `grain_size` | `FLOAT` | 0.0 to 5.0 |
| Optional | `halo` | `FLOAT` | -1.0 to 1.0 |
| Optional | `input_blend` | `FLOAT` | 0.0 to 1.0 |
| Optional | `keep_color` | `BOOLEAN` | Boolean |
| Optional | `noise` | `FLOAT` | -1.0 to 1.0 |
| Optional | `output_directory` | `STRING` | Text |
| Optional | `output_profile` | `COMBO` | Dropdown |
| Optional | `parameter_mode` | `COMBO` | Dropdown |
| Optional | `preblur` | `FLOAT` | -1.0 to 1.0 |
| Optional | `sharpen` | `FLOAT` | -1.0 to 1.0 |
| Optional | `size_mode` | `COMBO` | Dropdown |
| Optional | `target_height` | `INT` | 0 to 8192 |
| Optional | `target_width` | `INT` | 0 to 8192 |
| Output 1 | `enhanced_video` | `VIDEO` | Video |
| Output 2 | `source_video` | `VIDEO` | Video |
| Output 3 | `saved_path` | `STRING` | Text |
| Output 4 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-207"></a>

### MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8)

Workflow ID `MiniMaxH3PromptBudgetCompilerT8Advanced` · Menu `T8/MiniMax H3/Prompt/Advanced`

![MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8) · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_shared_audio` | `BOOLEAN` | Boolean |
| Required | `append_role_bindings` | `BOOLEAN` | Boolean |
| Required | `audio_count` | `INT` | 0 to 99 |
| Required | `character_limit` | `INT` | 1 to 1000000 |
| Required | `media_assignments_json` | `STRING` | Text |
| Required | `picture_count` | `INT` | 0 to 99 |
| Required | `prompt` | `STRING` | Text |
| Required | `require_exact_token_count` | `BOOLEAN` | Boolean |
| Required | `token_limit` | `INT` | 0 to 1000000 |
| Required | `video_count` | `INT` | 0 to 99 |
| Optional | `clip` | `CLIP` | Text encoder |
| Output 1 | `compiled_prompt` | `STRING` | Text |
| Output 2 | `pass_audit` | `BOOLEAN` | Boolean |
| Output 3 | `decision` | `STRING` | Text |
| Output 4 | `character_count` | `INT` | Integer |
| Output 5 | `estimated_token_count` | `INT` | Integer |
| Output 6 | `exact_token_count` | `INT` | Integer |
| Output 7 | `media_map_json` | `STRING` | Text |
| Output 8 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-208"></a>

### MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8)

Workflow ID `MiniMaxH3PromptProviderRouterT8Advanced` · Menu `T8/MiniMax H3/Prompt/Advanced`

![MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8) · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `allow_remote_endpoint` | `BOOLEAN` | Boolean |
| Required | `api_key_env` | `STRING` | Text |
| Required | `confirm_provider_request` | `BOOLEAN` | Boolean |
| Required | `contract_repair_attempts` | `INT` | 0 to 2 |
| Required | `duration` | `INT` | Integer |
| Required | `endpoint` | `STRING` | Text |
| Required | `jpeg_quality` | `INT` | 30 to 95 |
| Required | `max_new_tokens` | `INT` | 1 to 32768 |
| Required | `maximum_image_edge` | `INT` | 128 to 2048 |
| Required | `maximum_response_bytes` | `INT` | 4096 to 4194304 |
| Required | `ollama_keep_alive` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `provider_mode` | `COMBO` | Dropdown |
| Required | `provider_model` | `STRING` | Text |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `strict_output_contract` | `BOOLEAN` | Boolean |
| Required | `task` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `timeout_seconds` | `FLOAT` | 1.0 to 600.0 |
| Required | `top_p` | `FLOAT` | 0.01 to 1.0 |
| Optional | `first_frame` | `IMAGE` | Image batch |
| Optional | `last_frame` | `IMAGE` | Image batch |
| Output 1 | `enhanced_prompt` | `STRING` | Text |
| Output 2 | `integrated_multimodal_description` | `STRING` | Text |
| Output 3 | `overall_soundscape` | `STRING` | Text |
| Output 4 | `non_diegetic_music` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-209"></a>

### MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8)

Workflow ID `MiniMaxH3PromptSemanticContractAuditT8Advanced` · Menu `T8/MiniMax H3/Prompt/Advanced`

![MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8) · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_candidate_after_review` | `BOOLEAN` | Boolean |
| Required | `allow_new_media_tags` | `BOOLEAN` | Boolean |
| Required | `candidate_prompt` | `STRING` | Text |
| Required | `original_prompt` | `STRING` | Text |
| Required | `preserve_exact_dialogue` | `BOOLEAN` | Boolean |
| Required | `preserve_source_media_tags` | `BOOLEAN` | Boolean |
| Required | `semantic_contract_json` | `STRING` | Text |
| Output 1 | `safe_prompt` | `STRING` | Text |
| Output 2 | `candidate_prompt` | `STRING` | Text |
| Output 3 | `mechanical_pass` | `BOOLEAN` | Boolean |
| Output 4 | `decision` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-210"></a>

### MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced)

Workflow ID `MiniMaxH3AVSigmaSameNFERedistributionT8Advanced` · Menu `T8/MiniMax H3/Quality/Experimental`

![MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced) · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accept_turbo_schedule_ood` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `sampling_route` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_progress` | `FLOAT` | 0.0 to 0.99 |
| Required | `tail_power` | `FLOAT` | 0.2 to 5.0 |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `actual_nfe` | `INT` | Integer |
| Output 3 | `report_json` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)
