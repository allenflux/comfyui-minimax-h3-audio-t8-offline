# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MiniMaxH3FlashVSRExecutionPlanT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

```mermaid
flowchart LR
    N["MiniMax H3 FlashVSR Plan / 质量与显存计划 (T8 Advanced EXP)"]
    A["base_attention_budget · FLOAT<br/>frames · IMAGE<br/>kv_retention · FLOAT<br/>local_radius · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["plan · H3_T8_FLASHVSR_PLAN<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_attention_budget` | `FLOAT` | 1.5 ～ 2.0 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `kv_retention` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `local_radius` | `INT` | 9 ～ 11 |
| 必填 | `memory_policy` | `COMBO` | 下拉选项 |
| 必填 | `quality_profile` | `COMBO` | 下拉选项 |
| 必填 | `spatial_strategy` | `COMBO` | 下拉选项 |
| 必填 | `tile_overlap` | `INT` | 0 ～ 128 |
| 必填 | `tile_size` | `INT` | 128 ～ 1024 |
| 输出 1 | `plan` | `H3_T8_FLASHVSR_PLAN` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

<a name="node-202"></a>

### MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP)

工作流标识 `MiniMaxH3FlashVSRRestoreT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental/FlashVSR`

```mermaid
flowchart LR
    N["MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP)"]
    A["color_fix · BOOLEAN<br/>flashvsr_model · H3_T8_FLASHVSR_MODEL<br/>frames · IMAGE<br/>plan · H3_T8_FLASHVSR_PLAN<br/>另有 3 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["restored_frames · IMAGE<br/>source_frames · IMAGE<br/>audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color_fix` | `BOOLEAN` | 布尔值 |
| 必填 | `flashvsr_model` | `H3_T8_FLASHVSR_MODEL` | — |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `plan` | `H3_T8_FLASHVSR_PLAN` | — |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `INT` | 2 ～ 4 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `restored_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `source_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `audio` | `AUDIO` | 音频 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-203"></a>

### MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced)

工作流标识 `MiniMaxH3RealBasicVSRRestoreT8Advanced`　·　菜单 `T8/MiniMax H3/Post FX/Experimental/Temporal Restoration`

```mermaid
flowchart LR
    N["MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced)"]
    A["checkpoint_branch · COMBO<br/>chunk_frames · INT<br/>frames · IMAGE<br/>model_name · COMBO<br/>另有 5 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["restored_frames · IMAGE<br/>source_frames · IMAGE<br/>audio · AUDIO<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `checkpoint_branch` | `COMBO` | 下拉选项 |
| 必填 | `chunk_frames` | `INT` | 2 ～ 32 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `output_mode` | `COMBO` | 下拉选项 |
| 必填 | `overlap_frames` | `INT` | 0 ～ 16 |
| 必填 | `precision` | `COMBO` | 下拉选项 |
| 必填 | `release_policy` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `restored_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `source_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `audio` | `AUDIO` | 音频 |
| 输出 4 | `report_json` | `STRING` | 文本 |

<a name="node-204"></a>

### Official Topaz · 环境检查 (T8 EXP)

工作流标识 `MiniMaxH3TopazEnvironmentEXPT8`　·　菜单 `T8/MiniMax H3/Post FX/Topaz`

```mermaid
flowchart LR
    N["Official Topaz · 环境检查 (T8 EXP)"]
    A["install_directory · STRING<br/>model_data_directory · STRING<br/>model_definitions_directory · STRING"] -->|必填| N
    N -->|输出| Z["topaz_runtime · T8_OFFICIAL_TOPAZ_RUNTIME<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `install_directory` | `STRING` | 文本 |
| 必填 | `model_data_directory` | `STRING` | 文本 |
| 必填 | `model_definitions_directory` | `STRING` | 文本 |
| 输出 1 | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| 输出 2 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-205"></a>

### Official Topaz · 视频插帧 (T8 EXP)

工作流标识 `MiniMaxH3TopazFrameInterpolationEXPT8`　·　菜单 `T8/MiniMax H3/Post FX/Topaz`

```mermaid
flowchart LR
    N["Official Topaz · 视频插帧 (T8 EXP)"]
    A["duplicate_threshold · FLOAT<br/>model_id · COMBO<br/>multiplier · COMBO<br/>source_video · VIDEO<br/>另有 2 项"] -->|必填| N
    B["custom_model_id · STRING<br/>engine_instances · INT<br/>gpu_device_index · INT<br/>output_directory · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["interpolated_video · VIDEO<br/>source_video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `duplicate_threshold` | `FLOAT` | -0.01 ～ 0.2 |
| 必填 | `model_id` | `COMBO` | 下拉选项 |
| 必填 | `multiplier` | `COMBO` | 下拉选项 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| 必填 | `vram_fraction` | `FLOAT` | 0.1 ～ 1.0 |
| 可选 | `custom_model_id` | `STRING` | 文本 |
| 可选 | `engine_instances` | `INT` | 0 ～ 3 |
| 可选 | `gpu_device_index` | `INT` | 0 ～ 15 |
| 可选 | `output_directory` | `STRING` | 文本 |
| 可选 | `output_profile` | `COMBO` | 下拉选项 |
| 输出 1 | `interpolated_video` | `VIDEO` | 视频 |
| 输出 2 | `source_video` | `VIDEO` | 视频 |
| 输出 3 | `saved_path` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-206"></a>

### Official Topaz · 视频高清增强 (T8 EXP)

工作流标识 `MiniMaxH3TopazVideoEXPT8`　·　菜单 `T8/MiniMax H3/Post FX/Topaz`

```mermaid
flowchart LR
    N["Official Topaz · 视频高清增强 (T8 EXP)"]
    A["model_id · COMBO<br/>parameters_json · STRING<br/>scale · COMBO<br/>source_video · VIDEO<br/>另有 2 项"] -->|必填| N
    B["add_noise · FLOAT<br/>auto_estimate_frames · INT<br/>compression · FLOAT<br/>custom_model_id · STRING<br/>另有 17 项"] -->|可选| N
    N -->|输出| Z["enhanced_video · VIDEO<br/>source_video · VIDEO<br/>saved_path · STRING<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_id` | `COMBO` | 下拉选项 |
| 必填 | `parameters_json` | `STRING` | 文本 |
| 必填 | `scale` | `COMBO` | 下拉选项 |
| 必填 | `source_video` | `VIDEO` | 视频 |
| 必填 | `topaz_runtime` | `T8_OFFICIAL_TOPAZ_RUNTIME` | — |
| 必填 | `vram_fraction` | `FLOAT` | 0.1 ～ 1.0 |
| 可选 | `add_noise` | `FLOAT` | 0.0 ～ 0.1 |
| 可选 | `auto_estimate_frames` | `INT` | 1 ～ 100 |
| 可选 | `compression` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `custom_model_id` | `STRING` | 文本 |
| 可选 | `details` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `engine_instances` | `INT` | 0 ～ 3 |
| 可选 | `gpu_device_index` | `INT` | 0 ～ 15 |
| 可选 | `grain` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `grain_size` | `FLOAT` | 0.0 ～ 5.0 |
| 可选 | `halo` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `input_blend` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `keep_color` | `BOOLEAN` | 布尔值 |
| 可选 | `noise` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `output_directory` | `STRING` | 文本 |
| 可选 | `output_profile` | `COMBO` | 下拉选项 |
| 可选 | `parameter_mode` | `COMBO` | 下拉选项 |
| 可选 | `preblur` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `sharpen` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `size_mode` | `COMBO` | 下拉选项 |
| 可选 | `target_height` | `INT` | 0 ～ 8192 |
| 可选 | `target_width` | `INT` | 0 ～ 8192 |
| 输出 1 | `enhanced_video` | `VIDEO` | 视频 |
| 输出 2 | `source_video` | `VIDEO` | 视频 |
| 输出 3 | `saved_path` | `STRING` | 文本 |
| 输出 4 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-207"></a>

### MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8)

工作流标识 `MiniMaxH3PromptBudgetCompilerT8Advanced`　·　菜单 `T8/MiniMax H3/Prompt/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8)"]
    A["allow_shared_audio · BOOLEAN<br/>append_role_bindings · BOOLEAN<br/>audio_count · INT<br/>character_limit · INT<br/>另有 6 项"] -->|必填| N
    B["clip · CLIP"] -->|可选| N
    N -->|输出| Z["compiled_prompt · STRING<br/>pass_audit · BOOLEAN<br/>decision · STRING<br/>character_count · INT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_shared_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `append_role_bindings` | `BOOLEAN` | 布尔值 |
| 必填 | `audio_count` | `INT` | 0 ～ 99 |
| 必填 | `character_limit` | `INT` | 1 ～ 1000000 |
| 必填 | `media_assignments_json` | `STRING` | 文本 |
| 必填 | `picture_count` | `INT` | 0 ～ 99 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `require_exact_token_count` | `BOOLEAN` | 布尔值 |
| 必填 | `token_limit` | `INT` | 0 ～ 1000000 |
| 必填 | `video_count` | `INT` | 0 ～ 99 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `compiled_prompt` | `STRING` | 文本 |
| 输出 2 | `pass_audit` | `BOOLEAN` | 布尔值 |
| 输出 3 | `decision` | `STRING` | 文本 |
| 输出 4 | `character_count` | `INT` | 整数 |
| 输出 5 | `estimated_token_count` | `INT` | 整数 |
| 输出 6 | `exact_token_count` | `INT` | 整数 |
| 输出 7 | `media_map_json` | `STRING` | 文本 |
| 输出 8 | `report_json` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-208"></a>

### MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8)

工作流标识 `MiniMaxH3PromptProviderRouterT8Advanced`　·　菜单 `T8/MiniMax H3/Prompt/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8)"]
    A["allow_remote_endpoint · BOOLEAN<br/>api_key_env · STRING<br/>confirm_provider_request · BOOLEAN<br/>contract_repair_attempts · INT<br/>另有 16 项"] -->|必填| N
    B["first_frame · IMAGE<br/>last_frame · IMAGE"] -->|可选| N
    N -->|输出| Z["enhanced_prompt · STRING<br/>integrated_multimodal_description · STRING<br/>overall_soundscape · STRING<br/>non_diegetic_music · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `allow_remote_endpoint` | `BOOLEAN` | 布尔值 |
| 必填 | `api_key_env` | `STRING` | 文本 |
| 必填 | `confirm_provider_request` | `BOOLEAN` | 布尔值 |
| 必填 | `contract_repair_attempts` | `INT` | 0 ～ 2 |
| 必填 | `duration` | `INT` | 整数 |
| 必填 | `endpoint` | `STRING` | 文本 |
| 必填 | `jpeg_quality` | `INT` | 30 ～ 95 |
| 必填 | `max_new_tokens` | `INT` | 1 ～ 32768 |
| 必填 | `maximum_image_edge` | `INT` | 128 ～ 2048 |
| 必填 | `maximum_response_bytes` | `INT` | 4096 ～ 4194304 |
| 必填 | `ollama_keep_alive` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `provider_mode` | `COMBO` | 下拉选项 |
| 必填 | `provider_model` | `STRING` | 文本 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `strict_output_contract` | `BOOLEAN` | 布尔值 |
| 必填 | `task` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `timeout_seconds` | `FLOAT` | 1.0 ～ 600.0 |
| 必填 | `top_p` | `FLOAT` | 0.01 ～ 1.0 |
| 可选 | `first_frame` | `IMAGE` | 图像批次 |
| 可选 | `last_frame` | `IMAGE` | 图像批次 |
| 输出 1 | `enhanced_prompt` | `STRING` | 文本 |
| 输出 2 | `integrated_multimodal_description` | `STRING` | 文本 |
| 输出 3 | `overall_soundscape` | `STRING` | 文本 |
| 输出 4 | `non_diegetic_music` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-209"></a>

### MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8)

工作流标识 `MiniMaxH3PromptSemanticContractAuditT8Advanced`　·　菜单 `T8/MiniMax H3/Prompt/Advanced`

```mermaid
flowchart LR
    N["MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8)"]
    A["accept_candidate_after_review · BOOLEAN<br/>allow_new_media_tags · BOOLEAN<br/>candidate_prompt · STRING<br/>original_prompt · STRING<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["safe_prompt · STRING<br/>candidate_prompt · STRING<br/>mechanical_pass · BOOLEAN<br/>decision · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_candidate_after_review` | `BOOLEAN` | 布尔值 |
| 必填 | `allow_new_media_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `candidate_prompt` | `STRING` | 文本 |
| 必填 | `original_prompt` | `STRING` | 文本 |
| 必填 | `preserve_exact_dialogue` | `BOOLEAN` | 布尔值 |
| 必填 | `preserve_source_media_tags` | `BOOLEAN` | 布尔值 |
| 必填 | `semantic_contract_json` | `STRING` | 文本 |
| 输出 1 | `safe_prompt` | `STRING` | 文本 |
| 输出 2 | `candidate_prompt` | `STRING` | 文本 |
| 输出 3 | `mechanical_pass` | `BOOLEAN` | 布尔值 |
| 输出 4 | `decision` | `STRING` | 文本 |
| 输出 5 | `report_json` | `STRING` | 文本 |

<a name="node-210"></a>

### MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced)

工作流标识 `MiniMaxH3AVSigmaSameNFERedistributionT8Advanced`　·　菜单 `T8/MiniMax H3/Quality/Experimental`

```mermaid
flowchart LR
    N["MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced)"]
    A["accept_turbo_schedule_ood · BOOLEAN<br/>mode · COMBO<br/>profile · COMBO<br/>sampling_route · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS<br/>actual_nfe · INT<br/>report_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accept_turbo_schedule_ood` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `sampling_route` | `COMBO` | 下拉选项 |
| 必填 | `shift_audio` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `shift_video` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_progress` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `tail_power` | `FLOAT` | 0.2 ～ 5.0 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `actual_nfe` | `INT` | 整数 |
| 输出 3 | `report_json` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)
