# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)](#node-121) | `MiniMaxH3LocalMVVocalLockVisualRendererV3T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)](#node-122) | `MiniMaxH3MVRef2VAPromptCompilerT8Advanced` | 7 / 0 | `H3_T8_MV_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)](#node-123) | `MiniMaxH3MVVocalLockPromptCompilerV2T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)](#node-124) | `MiniMaxH3MVVocalLockScenePlannerV2T8Advanced` | 8 / 0 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)](#node-125) | `MiniMaxH3MVVocalLockVisualDirectorV3T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)](#node-126) | `MiniMaxH3MVVocalScenePlannerT8Advanced` | 7 / 1 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |
| [Meridian 1 · 模型与资源（INT8/T8）](#node-127) | `MiniMaxH3MeridianConfigEXPT8` | 7 / 2 | `T8_MERIDIAN_RUNTIME` · `STRING` |
| [Meridian 2 · 素材窗口与几何（T8）](#node-128) | `MiniMaxH3MeridianMaterialEXPT8` | 3 / 2 | `T8_MERIDIAN_MATERIAL` · `IMAGE` · `STRING` |
| [Meridian 3 · 运镜／时间编辑器（T8）](#node-129) | `MiniMaxH3MeridianCameraEXPT8` | 5 / 0 | `T8_MERIDIAN_PREPARED` · `STRING` · `IMAGE` |
| [Meridian 4 · 原生3前向生成（T8）](#node-130) | `MiniMaxH3MeridianGenerateEXPT8` | 4 / 0 | `VIDEO` · `STRING` |

<a name="node-121"></a>

### MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)

Workflow ID `MiniMaxH3LocalMVVocalLockVisualRendererV3T8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_vae` | `VAE` | VAE |
| Required | `base_seed` | `INT` | Integer |
| Required | `bit_depth` | `COMBO` | Dropdown |
| Required | `chain_id` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `full_song` | `AUDIO` | Audio |
| Required | `height` | `INT` | 32 to 16384 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `model_id` | `STRING` | Text |
| Required | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `resume_existing` | `BOOLEAN` | Boolean |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `shift_audio` | `FLOAT` | 0.01 to 100.0 |
| Required | `shift_video` | `FLOAT` | 0.01 to 100.0 |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `video_vae` | `VAE` | VAE |
| Required | `vocal_lock_audio` | `AUDIO` | Audio |
| Required | `width` | `INT` | 32 to 16384 |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `manifest_path` | `STRING` | Text |
| Output 4 | `completed_scenes` | `INT` | Integer |
| Output 5 | `status` | `STRING` | Text |
| Output 6 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-122"></a>

### MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)

Workflow ID `MiniMaxH3MVRef2VAPromptCompilerT8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_pattern` | `STRING` | Text |
| Required | `exact_lyrics_json` | `STRING` | Text |
| Required | `global_creative_prompt` | `STRING` | Text |
| Required | `non_vocal_action` | `STRING` | Text |
| Required | `performer_description` | `STRING` | Text |
| Required | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| Required | `visual_style` | `STRING` | Text |
| Output 1 | `mv_prompt_plan` | `H3_T8_MV_PROMPT_PLAN` | — |
| Output 2 | `segment_prompts_json` | `STRING` | Text |
| Output 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 4 | `prompt_preview` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-123"></a>

### MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)

Workflow ID `MiniMaxH3MVVocalLockPromptCompilerV2T8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_pattern` | `STRING` | Text |
| Required | `exact_vocal_text_json` | `STRING` | Text |
| Required | `global_creative_prompt` | `STRING` | Text |
| Required | `non_vocal_action` | `STRING` | Text |
| Required | `performer_description` | `STRING` | Text |
| Required | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| Required | `visual_style` | `STRING` | Text |
| Required | `vocal_content_type` | `COMBO` | Dropdown |
| Required | `vocal_language` | `STRING` | Text |
| Output 1 | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| Output 2 | `segment_prompts_json` | `STRING` | Text |
| Output 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 4 | `prompt_preview` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-124"></a>

### MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)

Workflow ID `MiniMaxH3MVVocalLockScenePlannerV2T8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_hop_ms` | `INT` | 20 to 500 |
| Required | `full_song` | `AUDIO` | Audio |
| Required | `manual_boundaries_json` | `STRING` | Text |
| Required | `max_scene_seconds` | `FLOAT` | Float |
| Required | `min_scene_seconds` | `FLOAT` | Float |
| Required | `target_scene_seconds` | `FLOAT` | Float |
| Required | `vocal_active_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `vocal_lock_audio` | `AUDIO` | Audio |
| Output 1 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| Output 2 | `scene_count` | `INT` | Integer |
| Output 3 | `duration_seconds` | `FLOAT` | Float |
| Output 4 | `timeline_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-125"></a>

### MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)

Workflow ID `MiniMaxH3MVVocalLockVisualDirectorV3T8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `exact_vocal_text_json` | `STRING` | Text |
| Required | `global_creative_prompt` | `STRING` | Text |
| Required | `non_vocal_action` | `STRING` | Text |
| Required | `performer_description` | `STRING` | Text |
| Required | `scene_directions_json` | `STRING` | Text |
| Required | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| Required | `visual_style` | `STRING` | Text |
| Required | `vocal_content_type` | `COMBO` | Dropdown |
| Required | `vocal_language` | `STRING` | Text |
| Output 1 | `mv_vocal_lock_prompt_plan` | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` | — |
| Output 2 | `segment_prompts_json` | `STRING` | Text |
| Output 3 | `prompt_relay_events` | `H3_T8_PROMPT_RELAY_EVENTS` | — |
| Output 4 | `prompt_preview` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-126"></a>

### MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)

Workflow ID `MiniMaxH3MVVocalScenePlannerT8Advanced` · Menu `T8/MiniMax H3/MV & Lip Sync/Experimental`

![MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8) · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis_hop_ms` | `INT` | 20 to 500 |
| Required | `full_song` | `AUDIO` | Audio |
| Required | `manual_boundaries_json` | `STRING` | Text |
| Required | `max_scene_seconds` | `FLOAT` | Float |
| Required | `min_scene_seconds` | `FLOAT` | Float |
| Required | `target_scene_seconds` | `FLOAT` | Float |
| Required | `vocal_policy` | `COMBO` | Dropdown |
| Optional | `vocal_stem` | `AUDIO` | Audio |
| Output 1 | `scene_plan` | `H3_T8_MV_SCENE_PLAN` | — |
| Output 2 | `scene_count` | `INT` | Integer |
| Output 3 | `duration_seconds` | `FLOAT` | Float |
| Output 4 | `timeline_json` | `STRING` | Text |
| Output 5 | `report_json` | `STRING` | Text |

<a name="node-127"></a>

### Meridian 1 · 模型与资源（INT8/T8）

Workflow ID `MiniMaxH3MeridianConfigEXPT8` · Menu `T8/MiniMax H3/Meridian (EXP)`

![Meridian 1 · 模型与资源（INT8/T8） · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cache_directory` | `STRING` | Text |
| Required | `cache_gib` | `FLOAT` | Float |
| Required | `model_path` | `STRING` | Text |
| Required | `omega_checkpoint` | `STRING` | Text |
| Required | `omega_source_directory` | `STRING` | Text |
| Required | `source_directory` | `STRING` | Text |
| Required | `vae_path` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `video_vae` | `VAE` | VAE |
| Output 1 | `runtime` | `T8_MERIDIAN_RUNTIME` | — |
| Output 2 | `report_json` | `STRING` | Text |

<a name="node-128"></a>

### Meridian 2 · 素材窗口与几何（T8）

Workflow ID `MiniMaxH3MeridianMaterialEXPT8` · Menu `T8/MiniMax H3/Meridian (EXP)`

![Meridian 2 · 素材窗口与几何（T8） · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `runtime` | `T8_MERIDIAN_RUNTIME` | — |
| Required | `start_frame` | `INT` | Integer |
| Required | `window_frames` | `INT` | Integer |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `video` | `VIDEO` | Video |
| Output 1 | `material` | `T8_MERIDIAN_MATERIAL` | — |
| Output 2 | `source_preview` | `IMAGE` | Image batch |
| Output 3 | `report_json` | `STRING` | Text |

<a name="node-129"></a>

### Meridian 3 · 运镜／时间编辑器（T8）

Workflow ID `MiniMaxH3MeridianCameraEXPT8` · Menu `T8/MiniMax H3/Meridian (EXP)`

![Meridian 3 · 运镜／时间编辑器（T8） · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `camera_plan` | `STRING` | Text |
| Required | `frames` | `INT` | Integer |
| Required | `material` | `T8_MERIDIAN_MATERIAL` | — |
| Required | `preset` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | Float |
| Output 1 | `prepared` | `T8_MERIDIAN_PREPARED` | — |
| Output 2 | `canonical_plan` | `STRING` | Text |
| Output 3 | `warp_preview` | `IMAGE` | Image batch |
| Output 4 | `report_json` | `STRING` | Text |

<a name="node-130"></a>

### Meridian 4 · 原生3前向生成（T8）

Workflow ID `MiniMaxH3MeridianGenerateEXPT8` · Menu `T8/MiniMax H3/Meridian (EXP)`

![Meridian 4 · 原生3前向生成（T8） · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_mode` | `COMBO` | Dropdown |
| Required | `output_directory` | `STRING` | Text |
| Required | `prepared` | `T8_MERIDIAN_PREPARED` | — |
| Required | `seed` | `INT` | Integer |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `saved_path` | `STRING` | Text |
| Output 3 | `report_json` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
