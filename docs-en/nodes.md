# MiniMax H3 Audio T8 · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [MiniMax H3 T8/Speed/Experimental](#group-1) (2)
- [T8/MiniMax H3/Acceleration/Experimental](#group-2) (6)
- [T8/MiniMax H3/Acceleration/TRT VAE](#group-3) (4)
- [T8/MiniMax H3/Audio](#group-4) (12)
- [T8/MiniMax H3/Audio/Advanced](#group-5) (3)
- [T8/MiniMax H3/Audio/Experimental](#group-6) (16)
- [T8/MiniMax H3/Compatibility/Advanced](#group-7) (1)
- [T8/MiniMax H3/Conditioning/Advanced](#group-8) (2)
- [T8/MiniMax H3/Conditioning/Experimental](#group-9) (16)
- [T8/MiniMax H3/Control/Advanced](#group-10) (2)
- [T8/MiniMax H3/Control/Experimental/Trajectory](#group-11) (2)
- [T8/MiniMax H3/Diagnostics](#group-12) (2)
- [T8/MiniMax H3/Diagnostics/Experimental](#group-13) (3)
- [T8/MiniMax H3/Experimental](#group-14) (1)
- [T8/MiniMax H3/Experimental Prepared Generation](#group-15) (2)
- [T8/MiniMax H3/Latent](#group-16) (2)
- [T8/MiniMax H3/Latent Upscale/Experimental](#group-17) (1)
- [T8/MiniMax H3/Latent/Advanced](#group-18) (1)
- [T8/MiniMax H3/Latent/Experimental](#group-19) (5)
- [T8/MiniMax H3/Long Video/Advanced](#group-20) (5)
- [T8/MiniMax H3/Long Video/Experimental](#group-21) (30)
- [T8/MiniMax H3/MV &amp; Lip Sync/Experimental](#group-22) (8)
- [T8/MiniMax H3/Meridian (EXP)](#group-23) (4)
- [T8/MiniMax H3/Model/Advanced](#group-24) (1)
- [T8/MiniMax H3/Models/Advanced](#group-25) (1)
- [T8/MiniMax H3/Models/Experimental](#group-26) (14)
- [T8/MiniMax H3/Output/Advanced](#group-27) (1)
- [T8/MiniMax H3/Performance/Advanced](#group-28) (5)
- [T8/MiniMax H3/Performance/Experimental](#group-29) (22)
- [T8/MiniMax H3/Post FX/DLSS-FI](#group-30) (1)
- [T8/MiniMax H3/Post FX/DLSS-NR](#group-31) (4)
- [T8/MiniMax H3/Post FX/Experimental](#group-32) (20)
- [T8/MiniMax H3/Post FX/Experimental/FlashVSR](#group-33) (3)
- [T8/MiniMax H3/Post FX/Experimental/Temporal Restoration](#group-34) (1)
- [T8/MiniMax H3/Post FX/Topaz](#group-35) (3)
- [T8/MiniMax H3/Prompt/Advanced](#group-36) (3)
- [T8/MiniMax H3/Quality/Experimental](#group-37) (25)
- [T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person](#group-38) (6)
- [T8/MiniMax H3/Quality/Experimental/Face Refine Parity](#group-39) (7)
- [T8/MiniMax H3/Quality/Experimental/Face Refine Window](#group-40) (6)
- [T8/MiniMax H3/Quality/Experimental/Motion Recovery](#group-41) (7)
- [T8/MiniMax H3/Quality/Experimental/Optical Flow](#group-42) (2)
- [T8/MiniMax H3/RAVEN Streaming/Experimental](#group-43) (3)
- [T8/MiniMax H3/Repair/Experimental](#group-44) (2)
- [T8/MiniMax H3/SPEED/Experimental](#group-45) (10)
- [T8/MiniMax H3/Sampling/Experimental](#group-46) (1)
- [T8/MiniMax H3/Semantic Bridge](#group-47) (2)
- [T8/MiniMax H3/Source AV/Experimental](#group-48) (3)
- [T8/MiniMax H3/Speech/Experimental](#group-49) (25)
- [T8/MiniMax H3/Still/Experimental](#group-50) (5)
- [T8/MiniMax H3/Studio](#group-51) (1)
- [T8/MiniMax H3/Studio/Experimental](#group-52) (26)
- [T8/MiniMax H3/System/Experimental](#group-53) (2)
- [T8/MiniMax H3/Upscale/Advanced](#group-54) (5)
- [T8/MiniMax H3/VAE](#group-55) (1)
- [T8/MiniMax H3/VAE/Advanced](#group-56) (1)
- [T8/MiniMax H3/Video Outpaint EXP](#group-57) (17)
- [T8/MiniMax H3/World](#group-58) (4)
- [sol_attn](#group-59) (1)

</details>

<a name="group-1"></a>

### MiniMax H3 T8/Speed/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FastH3 V2 · 8-Step Recipe (T8 EXP)](ports-01.md#node-1) | `MiniMaxH3FastH3V2SetupEXPT8` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [FastH3 V2 · Actual Dispatch Audit (T8 EXP)](ports-01.md#node-2) | `MiniMaxH3FastH3V2RuntimeAuditEXPT8` | 2 / 0 | `LATENT` · `STRING` |

<a name="group-2"></a>

### T8/MiniMax H3/Acceleration/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 Super: Draft to LTX Refiner / H3草稿转LTX二阶段 (Advanced/T8)](ports-01.md#node-3) | `MiniMaxH3SolEngineDraftToLTXT8Advanced` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` … |
| [H3 Super: LTX-2.5 3-Step Refiner Setup (Advanced/T8)](ports-01.md#node-4) | `MiniMaxH3SolEngineLTXRefinerSetupT8Advanced` | 6 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [H3 Super: LTX-2.5 Low-Sigma Identity Refiner / LTX低Sigma保脸细化 (Advanced/T8)](ports-01.md#node-5) | `MiniMaxH3SolEngineLTXIdentityRefinerSetupT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [H3 Super: TAEHV Decode / TAEHV解码 (Advanced/T8)](ports-01.md#node-6) | `MiniMaxH3SolEngineTAEHVDecodeT8Advanced` | 4 / 0 | `IMAGE` · `STRING` |
| [H3 Super: TAEHV Wide Loader / TAEHV宽模型加载 (Advanced/T8)](ports-01.md#node-7) | `MiniMaxH3SolEngineTAEHVLoaderT8Advanced` | 1 / 0 | `T8_SOL_ENGINE_TAEHV` |
| [TAEHV Encode (Legacy/Diagnostic) / TAEHV编码（旧兼容/诊断）](ports-01.md#node-8) | `MiniMaxH3SolEngineTAEHVEncodeT8Advanced` | 4 / 0 | `LATENT` · `STRING` |

<a name="group-3"></a>

### T8/MiniMax H3/Acceleration/TRT VAE

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 TRT VAE 安装检查 (T8 EXP)](ports-01.md#node-9) | `MiniMaxH3TRTVAECheckEXPT8` | 1 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 TRT VAE 本机编译 (T8 EXP)](ports-01.md#node-10) | `MiniMaxH3TRTVAECompileEXPT8` | 3 / 0 | `STRING` |
| [MiniMax H3 TRT VAE 编码＋解码 (T8 EXP)](ports-02.md#node-11) | `MiniMaxH3TRTVAEFullEXPT8` | 6 / 0 | `VAE` · `STRING` |
| [MiniMax H3 TRT VAE 解码加速 (T8 EXP)](ports-02.md#node-12) | `MiniMaxH3TRTVAEDecoderEXPT8` | 4 / 0 | `VAE` · `STRING` |

<a name="group-4"></a>

### T8/MiniMax H3/Audio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Audio Conditioning (T8)](ports-02.md#node-13) | `MiniMaxH3AudioConditioningT8` | 15 / 10 | `CONDITIONING` · `LATENT` · `AUDIO` … |
| [MiniMax H3 Audio Latent Control (T8)](ports-02.md#node-14) | `MiniMaxH3AudioLatentControlT8` | 5 / 0 | `LATENT` · `AUDIO` |
| [MiniMax H3 Audio Mix (T8)](ports-02.md#node-15) | `MiniMaxH3AudioMixT8` | 7 / 0 | `AUDIO` |
| [MiniMax H3 Audio Window (T8)](ports-02.md#node-16) | `MiniMaxH3AudioWindowT8` | 6 / 0 | `AUDIO` · `INT` · `FLOAT` … |
| [MiniMax H3 AV Decode (T8)](ports-02.md#node-17) | `MiniMaxH3AVDecodeT8` | 3 / 0 | `IMAGE` · `AUDIO` · `LATENT` |
| [MiniMax H3 Dual-Clock Sampler (T8)](ports-02.md#node-18) | `MiniMaxH3DualClockSamplerT8` | 5 / 2 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Duration Planner (T8)](ports-02.md#node-19) | `MiniMaxH3DurationPlannerT8` | 6 / 0 | `INT` · `FLOAT` · `STRING` |
| [MiniMax H3 Output Trim (T8)](ports-02.md#node-20) | `MiniMaxH3OutputTrimT8` | 4 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 Preflight (T8)](ports-03.md#node-21) | `MiniMaxH3PreflightT8` | 4 / 7 | `BOOLEAN` · `INT` · `STRING` |
| [MiniMax H3 Prompt Tags (T8)](ports-03.md#node-22) | `MiniMaxH3PromptTagsT8` | 7 / 0 | `STRING` |
| [T8 开头音频静音＋淡入（AUDIO）](ports-03.md#node-23) | `MiniMaxH3AudioOpeningMuteFadeT8` | 5 / 0 | `AUDIO` · `STRING` |
| [T8 末端音频静音＋淡入（VIDEO EXP）](ports-03.md#node-24) | `MiniMaxH3VideoOpeningMuteFadeT8` | 4 / 0 | `VIDEO` · `STRING` |

<a name="group-5"></a>

### T8/MiniMax H3/Audio/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Audio Integrity Audit / 音频完整性审计 (Advanced/T8)](ports-03.md#node-25) | `MiniMaxH3AudioIntegrityAuditT8Advanced` | 10 / 0 | `AUDIO` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Audio Perceptual Drift Audit / 音色远近漂移审计 (Advanced/T8)](ports-03.md#node-26) | `MiniMaxH3AudioPerceptualDriftAuditT8Advanced` | 9 / 0 | `AUDIO` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Speaker Routing Audit / 多人对白路由预检 (Advanced/T8)](ports-03.md#node-27) | `MiniMaxH3SpeakerRoutingAuditT8Advanced` | 3 / 0 | `H3_T8_SPEECH_PLAN` · `BOOLEAN` · `STRING` |

<a name="group-6"></a>

### T8/MiniMax H3/Audio/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H16-3 分块 PASS2 · 音频精修（可选）](ports-03.md#node-28) | `DeciiaChunkedPass2Sampler` | 10 / 0 | `LATENT` |
| [H3 Avatar 录音驱动渐进采样（EXP/T8）](ports-03.md#node-29) | `MiniMaxH3AvatarProgressiveEXPT8` | 14 / 8 | `LATENT` · `STRING` |
| [MiniMax H3 Audio Refine 4/8-Step Compatibility Route / 音频精修4/8步兼容路由 (T8 Advanced EXP)](ports-03.md#node-30) | `MiniMaxH3AudioRefineCompatibilityRouteT8Advanced` | 5 / 0 | `MODEL` · `H3_T8_AUDIO_REFINE_COMPAT_ROUTE` · `STRING` |
| [MiniMax H3 Audio Refine Audit / 音频精修前置审计 (T8 Advanced EXP)](ports-04.md#node-31) | `MiniMaxH3AudioRefineAuditT8Advanced` | 9 / 1 | `H3_T8_AUDIO_REFINE_AUDIT` · `STRING` |
| [MiniMax H3 Audio Refine Compatibility Plan / 音频精修兼容计划 (T8 Advanced EXP)](ports-04.md#node-32) | `MiniMaxH3AudioRefineCompatibilityPlanT8Advanced` | 4 / 0 | `H3_T8_AUDIO_REFINE_COMPAT_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Compatibility Setup / 音频精修兼容装配 (T8 Advanced EXP)](ports-04.md#node-33) | `MiniMaxH3AudioRefineCompatibilitySetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Dual-Clock Setup / 音频精修双时钟装配 (T8 Advanced EXP)](ports-04.md#node-34) | `MiniMaxH3AudioRefineDualClockSetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Dual-Model Setup / 音频精修双模型装配 (T8 Advanced EXP)](ports-04.md#node-35) | `MiniMaxH3AudioRefineDualModelSetupT8Advanced` | 4 / 0 | `MODEL` · `NOISE` · `GUIDER` … |
| [MiniMax H3 Audio Refine Long Video Delivery Split / 长视频精修交付分流 (T8 Advanced EXP)](ports-04.md#node-36) | `MiniMaxH3AudioRefineLongVideoDeliveryT8Advanced` | 4 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Audio Refine Model Route / 音频精修双模型路由 (T8 Advanced EXP)](ports-04.md#node-37) | `MiniMaxH3AudioRefineModelRouteT8Advanced` | 5 / 0 | `MODEL` · `H3_T8_AUDIO_REFINE_MODEL_ROUTE` · `STRING` |
| [MiniMax H3 Audio Refine Phase 2 Plan / 音频精修二阶段计划 (T8 Advanced EXP)](ports-04.md#node-38) | `MiniMaxH3AudioRefinePhase2PlanT8Advanced` | 4 / 0 | `H3_T8_AUDIO_REFINE_PHASE2_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Plan / 音频精修尾段计划 (T8 Advanced EXP)](ports-04.md#node-39) | `MiniMaxH3AudioRefinePlanT8Advanced` | 5 / 0 | `H3_T8_AUDIO_REFINE_PLAN` · `STRING` |
| [MiniMax H3 Audio Refine Quality Gate / 音频精修人工质量门 (T8 Advanced EXP)](ports-04.md#node-40) | `MiniMaxH3AudioRefineQualityGateT8Advanced` | 11 / 0 | `LATENT` · `AUDIO` · `BOOLEAN` … |
| [MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)](ports-05.md#node-41) | `MiniMaxH3AVDecodeSafetyT8Advanced` | 10 / 0 | `IMAGE` · `AUDIO` · `LATENT` … |
| [MiniMax H3 Multi-Rate Sampler (EXP/T8)](ports-05.md#node-42) | `MiniMaxH3MultiRateSamplerEXPT8` | 6 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Scheduled Drive Audio Injection (T8 Advanced)](ports-05.md#node-43) | `MiniMaxH3ScheduledDriveAudioInjectionT8Advanced` | 15 / 2 | `MODEL` · `SAMPLER` · `SIGMAS` … |

<a name="group-7"></a>

### T8/MiniMax H3/Compatibility/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Attention Hooks (T8 Advanced)](ports-05.md#node-44) | `MiniMaxH3AttentionHooksT8Advanced` | 1 / 0 | `MODEL` · `STRING` |

<a name="group-8"></a>

### T8/MiniMax H3/Conditioning/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Timed Image Reference (Advanced/T8)](ports-05.md#node-45) | `MiniMaxH3TimedImageReferenceT8Advanced` | 5 / 0 | `CLIP` |
| [MiniMax H3 Timed Video Reference (Advanced EXP/T8)](ports-05.md#node-46) | `MiniMaxH3TimedVideoReferenceT8Advanced` | 7 / 0 | `CLIP` |

<a name="group-9"></a>

### T8/MiniMax H3/Conditioning/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 CADS Visual Reference Annealing (Advanced EXP)](ports-05.md#node-47) | `MiniMaxH3CADSVisualReferenceT8Advanced` | 7 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Keyframe Plan / 中间关键帧计划 (Advanced)](ports-05.md#node-48) | `MiniMaxH3KeyframePlanT8Advanced` | 6 / 1 | `H3_T8_KEYFRAME_PLAN` |
| [MiniMax H3 Long Relay · 窗口文本策略 (T8 EXP)](ports-05.md#node-49) | `MiniMaxH3PromptRelayWindowTextEXPT8` | 2 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Multi-Keyframe Conditioning / 多关键帧条件 (Advanced)](ports-05.md#node-50) | `MiniMaxH3MultiKeyframeConditioningT8Advanced` | 19 / 9 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Packet → Relay Plan / 编译提示词转时间线 (Advanced)](ports-06.md#node-51) | `MiniMaxH3PromptPacketRelayPlanT8Advanced` | 7 / 1 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Prompt Relay Conditioning / 分段提示词条件 (Advanced)](ports-06.md#node-52) | `MiniMaxH3PromptRelayConditioningT8Advanced` | 17 / 9 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Relay Event / 单事件串联 (Advanced)](ports-06.md#node-53) | `MiniMaxH3PromptRelayEventT8Advanced` | 4 / 1 | `H3_T8_PROMPT_RELAY_EVENTS` · `STRING` |
| [MiniMax H3 Prompt Relay Plan / 分段提示词时间线 (Advanced)](ports-06.md#node-54) | `MiniMaxH3PromptRelayPlanT8Advanced` | 9 / 1 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Prompt Relay Preview / 时间线预检 (Advanced)](ports-06.md#node-55) | `MiniMaxH3PromptRelayPreviewT8Advanced` | 1 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `BOOLEAN` · `INT` … |
| [MiniMax H3 Prompt Relay Query Route / 联合音画路由 (Advanced)](ports-06.md#node-56) | `MiniMaxH3PromptRelayQueryRouteT8Advanced` | 2 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Prompt Relay Resource Estimate / 资源预估 (Advanced)](ports-06.md#node-57) | `MiniMaxH3PromptRelayResourceEstimateT8Advanced` | 15 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 Prompt Rewriter 8B / 多模态提示词改写 (Advanced)](ports-06.md#node-58) | `MiniMaxH3PromptRewriter8BT8Advanced` | 18 / 2 | `STRING` |
| [MiniMax H3 Prompt Rewriter Unload / 手动卸载 (Advanced)](ports-06.md#node-59) | `MiniMaxH3PromptRewriterUnloadT8Advanced` | 1 / 0 | `STRING` |
| [MiniMax H3 Qwen Prefix Cache Stats / 前缀缓存统计 (Advanced)](ports-06.md#node-60) | `MiniMaxH3QwenPrefixCacheStatsT8Advanced` | 1 / 1 | `STRING` |
| [MiniMax H3 Qwen Reference Prefix Cache / 参考前缀缓存 (Advanced)](ports-07.md#node-61) | `MiniMaxH3QwenReferencePrefixCacheT8Advanced` | 5 / 0 | `CLIP` · `H3_T8_QWEN_PREFIX_CACHE` · `STRING` |
| [MiniMax H3 Visual Reference Strength (EXP/T8)](ports-07.md#node-62) | `MiniMaxH3VisualReferenceStrengthEXPT8` | 2 / 0 | `CONDITIONING` · `STRING` |

<a name="group-10"></a>

### T8/MiniMax H3/Control/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Fun ControlNet Apply (T8 Advanced)](ports-07.md#node-63) | `MiniMaxH3FunControlApplyT8Advanced` | 13 / 0 | `MODEL` · `CONDITIONING` · `STRING` |
| [MiniMax H3 Fun ControlNet Loader (T8 Advanced)](ports-07.md#node-64) | `MiniMaxH3FunControlLoaderT8Advanced` | 1 / 0 | `H3_T8_FUN_CONTROL` · `STRING` |

<a name="group-11"></a>

### T8/MiniMax H3/Control/Experimental/Trajectory

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Trajectory Control Plan / 轨迹控制规划 (Advanced)](ports-07.md#node-65) | `MiniMaxH3TrajectoryControlPlanT8Advanced` | 7 / 0 | `H3_T8_TRAJECTORY_CONTROL_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Trajectory Control Render / 轨迹控制视频 (Advanced)](ports-07.md#node-66) | `MiniMaxH3TrajectoryControlRenderT8Advanced` | 5 / 2 | `IMAGE` · `MASK` · `STRING` |

<a name="group-12"></a>

### T8/MiniMax H3/Diagnostics

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [T8 节点来源／运行版本诊断](ports-07.md#node-67) | `MiniMaxH3NodeSourceDiagnosticT8` | 1 / 0 | `STRING` |
| [T8 音频来源／缓存说明（只读）](ports-07.md#node-68) | `MiniMaxH3AudioSourceExplanationT8` | 1 / 0 | `STRING` |

<a name="group-13"></a>

### T8/MiniMax H3/Diagnostics/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Generic Loop Capability / 通用循环能力探针 (Advanced EXP/T8)](ports-07.md#node-69) | `MiniMaxH3GenericLoopCapabilityT8Advanced` | 0 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 Official Risk Diagnostic / 官方问题证据诊断 (Advanced EXP/T8)](ports-07.md#node-70) | `MiniMaxH3OfficialRiskDiagnosticT8Advanced` | 10 / 0 | `STRING` · `INT` |
| [MiniMax H3 TAEH3 Preview Capability / 快速预览能力 (Advanced EXP/T8)](ports-08.md#node-71) | `MiniMaxH3TAEH3PreviewCapabilityT8Advanced` | 0 / 0 | `BOOLEAN` · `STRING` |

<a name="group-14"></a>

### T8/MiniMax H3/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 一采动态预览＋安全取消（TAEH3 EXP/T8）](ports-08.md#node-72) | `MiniMaxH3TAEH3SamplingPreviewEXPT8` | 11 / 0 | `MODEL` |

<a name="group-15"></a>

### T8/MiniMax H3/Experimental Prepared Generation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Tao / LTX · 串行生成与解码 (T8 EXP)](ports-08.md#node-73) | `MiniMaxH3PreparedVideoEXPT8` | 5 / 0 | `VIDEO` · `STRING` |
| [Tao / LTX · 读取已准备生成输入 (T8 EXP)](ports-08.md#node-74) | `MiniMaxH3PreparedGenerationBundleEXPT8` | 1 / 0 | `T8_PREPARED_GENERATION_BUNDLE` · `STRING` |

<a name="group-16"></a>

### T8/MiniMax H3/Latent

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 → LTX 视频潜空间 / Learned Adapter (T8 EXP)](ports-08.md#node-75) | `MiniMaxH3LTXLatentAdapterEXPT8` | 10 / 0 | `LATENT` · `INT` · `FLOAT` … |
| [Latent Upscale by 32 / 32整除潜空间放大 (T8)](ports-08.md#node-76) | `MiniMaxH3LatentUpscaleBy32T8` | 5 / 0 | `LATENT` · `INT` · `STRING` |

<a name="group-17"></a>

### T8/MiniMax H3/Latent Upscale/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Subject-Safe RGB Composite / 人物安全RGB合成 (v8 Advanced EXP)](ports-08.md#node-77) | `MiniMaxH3SubjectSafeRGBCompositeT8Advanced` | 11 / 2 | `IMAGE` · `MASK` · `AUDIO` … |

<a name="group-18"></a>

### T8/MiniMax H3/Latent/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 AV Latent Builder (T8 Advanced)](ports-08.md#node-78) | `MiniMaxH3AVLatentBuilderT8Advanced` | 2 / 0 | `LATENT` |

<a name="group-19"></a>

### T8/MiniMax H3/Latent/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Learned Latent Upscale / H3学习型潜空间放大 (Advanced)](ports-08.md#node-79) | `MiniMaxH3LearnedLatentUpscaleT8Advanced` | 11 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Learned Two-Pass Parity Plan / H3学习放大原版二采计划 (Advanced)](ports-08.md#node-80) | `MiniMaxH3LearnedTwoPassParityPlanT8Advanced` | 4 / 0 | `SIGMAS` · `STRING` |
| [MiniMax H3 Two-Pass Audio Audit / H3二采音频硬校验 (Advanced)](ports-09.md#node-81) | `MiniMaxH3TwoPassAudioAuditT8Advanced` | 5 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Two-Pass Latent Reconcile / H3二采潜空间协调 (Advanced)](ports-09.md#node-82) | `MiniMaxH3TwoPassLatentReconcileT8Advanced` | 4 / 2 | `LATENT` · `CONDITIONING` · `STRING` |
| [MiniMax H3 Two-Pass Sigma Plan / H3二采Sigma计划 (Advanced)](ports-09.md#node-83) | `MiniMaxH3TwoPassSigmaPlanT8Advanced` | 4 / 0 | `SIGMAS` · `STRING` |

<a name="group-20"></a>

### T8/MiniMax H3/Long Video/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Long Video Color Match / 长视频接缝颜色统一 (Advanced EXP/T8)](ports-09.md#node-84) | `MiniMaxH3LongVideoColorMatchT8Advanced` | 11 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Seam Drift / 长视频接缝色彩漂移审计 (Advanced EXP/T8)](ports-09.md#node-85) | `MiniMaxH3LongVideoSeamDriftT8Advanced` | 12 / 1 | `IMAGE` · `STRING` |
| [MiniMax H3 Long Video Tail/Second Pass Plan (Advanced EXP/T8)](ports-09.md#node-86) | `MiniMaxH3LongVideoSamplingPlanT8Advanced` | 4 / 0 | `H3_T8_LONG_VIDEO_SAMPLING_PLAN` · `STRING` |
| [MiniMax H3 Long Video Voice Context / 长视频人物音色与句界 (Advanced EXP/T8)](ports-09.md#node-87) | `MiniMaxH3LongVideoVoiceContextT8Advanced` | 9 / 0 | `H3_T8_LONG_VIDEO_VOICE_CONTEXT_PLAN` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Voice Context Review Gate / 首段人工确认门 (Advanced EXP/T8)](ports-09.md#node-88) | `MiniMaxH3LongVideoVoiceReviewGateT8Advanced` | 2 / 0 | `STRING` · `BOOLEAN` |

<a name="group-21"></a>

### T8/MiniMax H3/Long Video/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FastH3 V2 · Dual MODEL4+Upscale+4 Loop (T8 EXP)](ports-09.md#node-89) | `MiniMaxH3FastH3V2DualModelLongVideoEXPT8` | 48 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Accepted Context / 读取已接受上下文 (EXP/T8)](ports-09.md#node-90) | `MiniMaxH3LongVideoAcceptedContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Auto Accept &amp; Continue / 自动接受续跑 (EXP/T8)](ports-10.md#node-91) | `MiniMaxH3LongVideoAutoQueueT8` | 10 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Background Start / 后台长视频启动 (EXP/T8)](ports-10.md#node-92) | `MiniMaxH3LongVideoBackgroundStartT8` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Chain Orchestrator / 总时长自动分段 (EXP/T8)](ports-10.md#node-93) | `MiniMaxH3LongVideoOrchestratorT8` | 13 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 Compose Accepted / 合成已接受片段 (EXP/T8)](ports-10.md#node-94) | `MiniMaxH3LongVideoComposeAcceptedT8` | 6 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Dual-Clock NFE Checkpoint + Resume / 双时钟步边界断点恢复 (Advanced EXP/T8)](ports-10.md#node-95) | `MiniMaxH3NFEResumeSamplerT8Advanced` | 12 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 FreeNoise Long Video / 长视频噪声重排 (Advanced EXP)](ports-10.md#node-96) | `MiniMaxH3FreeNoiseLongVideoT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 HyperFlow 原生8步长片 / Single8 (EXP/T8)](ports-10.md#node-97) | `MiniMaxH3HyperFlowSingle8LongVideoEXPT8` | 23 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 HyperFlow 双采长片 / Long Video (EXP/T8)](ports-10.md#node-98) | `MiniMaxH3HyperFlowLongVideoEXPT8` | 27 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video + Relay/EAV / 内循环长视频增强 (Advanced EXP/T8)](ports-10.md#node-99) | `MiniMaxH3LongVideoInNodeLoopEffectsT8Advanced` | 47 / 13 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 In-Node Long Video Loop / 节点内循环长视频 (Advanced EXP/T8)](ports-10.md#node-100) | `MiniMaxH3LongVideoInNodeLoopT8Advanced` | 38 / 11 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Long Video Conditioning / 长视频续写条件 (EXP/T8)](ports-11.md#node-101) | `MiniMaxH3LongVideoConditioningT8` | 20 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Native AV Latent Checkpoint Load / 原生音画Latent检查点加载 (Advanced EXP/T8)](ports-11.md#node-102) | `MiniMaxH3NativeLatentCheckpointLoadT8Advanced` | 4 / 0 | `LATENT` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Native AV Latent Checkpoint Save / 原生音画Latent检查点保存 (Advanced EXP/T8)](ports-11.md#node-103) | `MiniMaxH3NativeLatentCheckpointSaveT8Advanced` | 6 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Native Latent Continuation Concat / 原生续段去重拼接 (Advanced EXP/T8)](ports-11.md#node-104) | `MiniMaxH3NativeLatentContinuationConcatT8Advanced` | 6 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Latent Resume Manifest / 原生Latent恢复清单 (Advanced EXP/T8)](ports-11.md#node-105) | `MiniMaxH3NativeLatentResumeManifestT8Advanced` | 5 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Native Latent Timeline Concat / 原生时格拼接 (Advanced EXP/T8)](ports-11.md#node-106) | `MiniMaxH3NativeLatentTimelineConcatT8Advanced` | 4 / 1 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 Native Masked Video Context / 原生画面硬续接 Plan B (Advanced EXP/T8)](ports-11.md#node-107) | `MiniMaxH3NativeMaskedVideoContextT8Advanced` | 4 / 0 | `LATENT` · `INT` · `STRING` |
| [MiniMax H3 NFE Run Contract / 断点运行合约编译器 (Advanced EXP/T8)](ports-11.md#node-108) | `MiniMaxH3NFERunContractT8Advanced` | 5 / 0 | `STRING` |
| [MiniMax H3 Previous Context / 读取上一段上下文 (EXP/T8)](ports-11.md#node-109) | `MiniMaxH3LongVideoContextLoadT8` | 2 / 0 | `H3_T8_CONTEXT` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Progressive Long Video / 渐进双采长视频 (EXP/T8)](ports-11.md#node-110) | `MiniMaxH3ProgressiveLongVideoEXPT8` | 37 / 5 | `VIDEO` · `STRING` |
| [MiniMax H3 Prompt Relay Long Video Conditioning / 长视频分段路由条件 (Advanced)](ports-12.md#node-111) | `MiniMaxH3PromptRelayLongVideoConditioningT8Advanced` | 22 / 13 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 Prompt Relay Long Video Window / 长视频绝对时间窗口 (Advanced)](ports-12.md#node-112) | `MiniMaxH3PromptRelayLongVideoPlanT8Advanced` | 6 / 0 | `H3_T8_PROMPT_RELAY_PLAN` · `STRING` |
| [MiniMax H3 Review &amp; Accept / 预览并接受候选 (EXP/T8)](ports-12.md#node-113) | `MiniMaxH3LongVideoAcceptCandidateT8` | 4 / 0 | `VIDEO` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Save AV Tail / 保存下一段上下文 (EXP/T8)](ports-12.md#node-114) | `MiniMaxH3LongVideoContextSaveT8` | 6 / 0 | `STRING` |
| [MiniMax H3 Save Candidate / 保存候选片段 (EXP/T8)](ports-12.md#node-115) | `MiniMaxH3LongVideoCandidateSaveT8` | 16 / 0 | `STRING` |
| [MiniMax H3 Segment Planner / 长视频分段规划 (EXP/T8)](ports-12.md#node-116) | `MiniMaxH3LongVideoPlannerT8` | 7 / 0 | `STRING` · `INT` · `FLOAT` … |
| [MiniMax H3 双MODEL潜空间放大长视频 / Dual Model Long Video (EXP/T8)](ports-12.md#node-117) | `MiniMaxH3DualModelLongVideoEXPT8` | 53 / 18 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 舞蹈动作参考 / Dance Motion Source (EXP/T8)](ports-12.md#node-118) | `MiniMaxH3DanceMotionSourceEXPT8` | 4 / 2 | `H3_T8_DANCE_MOTION` · `STRING` · `AUDIO` |

<a name="group-22"></a>

### T8/MiniMax H3/MV &amp; Lip Sync/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Local MV In-Node Renderer / 全本地MV内循环生成 (Advanced EXP/T8)](ports-12.md#node-119) | `MiniMaxH3LocalMVInNodeRendererT8Advanced` | 21 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Local MV Vocal Lock Renderer V2 / 独立人声锁定生成 (Advanced EXP/T8)](ports-12.md#node-120) | `MiniMaxH3LocalMVVocalLockRendererV2T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 Local MV Vocal Lock Visual Renderer V3 / 单人物视觉合同生成 (Advanced EXP/T8)](ports-13.md#node-121) | `MiniMaxH3LocalMVVocalLockVisualRendererV3T8Advanced` | 22 / 0 | `VIDEO` · `STRING` · `INT` |
| [MiniMax H3 MV Ref2VA Prompt Compiler / 本地口型分镜提示词 (Advanced EXP/T8)](ports-13.md#node-122) | `MiniMaxH3MVRef2VAPromptCompilerT8Advanced` | 7 / 0 | `H3_T8_MV_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Prompt Compiler V2 / 官方六段式口型提示词 (Advanced EXP/T8)](ports-13.md#node-123) | `MiniMaxH3MVVocalLockPromptCompilerV2T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Lock Scene Planner V2 / 独立人声分镜 (Advanced EXP/T8)](ports-13.md#node-124) | `MiniMaxH3MVVocalLockScenePlannerV2T8Advanced` | 8 / 0 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 MV Vocal Lock Visual Director V3 / 单人物逐镜头导演 (Advanced EXP/T8)](ports-13.md#node-125) | `MiniMaxH3MVVocalLockVisualDirectorV3T8Advanced` | 9 / 0 | `H3_T8_MV_VOCAL_LOCK_PROMPT_PLAN` · `STRING` · `H3_T8_PROMPT_RELAY_EVENTS` |
| [MiniMax H3 MV Vocal Scene Planner / 本地歌曲分镜 (Advanced EXP/T8)](ports-13.md#node-126) | `MiniMaxH3MVVocalScenePlannerT8Advanced` | 7 / 1 | `H3_T8_MV_SCENE_PLAN` · `INT` · `FLOAT` … |

<a name="group-23"></a>

### T8/MiniMax H3/Meridian (EXP)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Meridian 1 · 模型与资源（INT8/T8）](ports-13.md#node-127) | `MiniMaxH3MeridianConfigEXPT8` | 7 / 2 | `T8_MERIDIAN_RUNTIME` · `STRING` |
| [Meridian 2 · 素材窗口与几何（T8）](ports-13.md#node-128) | `MiniMaxH3MeridianMaterialEXPT8` | 3 / 2 | `T8_MERIDIAN_MATERIAL` · `IMAGE` · `STRING` |
| [Meridian 3 · 运镜／时间编辑器（T8）](ports-13.md#node-129) | `MiniMaxH3MeridianCameraEXPT8` | 5 / 0 | `T8_MERIDIAN_PREPARED` · `STRING` · `IMAGE` |
| [Meridian 4 · 原生3前向生成（T8）](ports-13.md#node-130) | `MiniMaxH3MeridianGenerateEXPT8` | 4 / 0 | `VIDEO` · `STRING` |

<a name="group-24"></a>

### T8/MiniMax H3/Model/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 LoRA Compatibility Loader (Advanced/T8)](ports-14.md#node-131) | `MiniMaxH3LoRACompatibilityLoaderT8Advanced` | 3 / 0 | `MODEL` · `STRING` |

<a name="group-25"></a>

### T8/MiniMax H3/Models/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Residency Strategy / 低显存驻留策略 (Advanced EXP/T8)](ports-14.md#node-132) | `MiniMaxH3ResidencyStrategyT8Advanced` | 2 / 2 | `H3_T8_VRAM_POLICY` · `FLOAT` · `BOOLEAN` … |

<a name="group-26"></a>

### T8/MiniMax H3/Models/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Chunk FeedForward / 分块前馈 (Advanced EXP/T8)](ports-14.md#node-133) | `MiniMaxH3ChunkFeedForwardT8Advanced` | 3 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Environment Audit / 环境兼容审计 (Advanced)](ports-14.md#node-134) | `MiniMaxH3EnvironmentAuditT8Advanced` | 14 / 2 | `BOOLEAN` · `STRING` |
| [MiniMax H3 External BlockSwap Bridge / 流式驻留桥接 (Advanced)](ports-14.md#node-135) | `MiniMaxH3ExternalBlockSwapBridgeT8Advanced` | 12 / 0 | `MINIMAX_H3_SWAP` · `STRING` |
| [MiniMax H3 Hybrid Artifact Builder / 小型混合补丁构建 (Advanced)](ports-14.md#node-136) | `MiniMaxH3HybridArtifactBuilderT8Advanced` | 1 / 0 | `H3_T8_HYBRID_ARTIFACT` · `STRING` |
| [MiniMax H3 Hybrid Artifact Maintenance / 混合补丁安全维护 (Advanced)](ports-14.md#node-137) | `MiniMaxH3HybridArtifactMaintenanceT8Advanced` | 5 / 0 | `BOOLEAN` · `STRING` |
| [MiniMax H3 Hybrid Compatibility Audit / 混合模型组合兼容审计 (Advanced)](ports-14.md#node-138) | `MiniMaxH3HybridCompatibilityAuditT8Advanced` | 5 / 1 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Hybrid Model Loader / 混合模型加载 (Advanced)](ports-14.md#node-139) | `MiniMaxH3HybridModelLoaderT8Advanced` | 3 / 2 | `MODEL` · `STRING` |
| [MiniMax H3 Hybrid Pair Inspector / 混合模型配对检查 (Advanced)](ports-14.md#node-140) | `MiniMaxH3HybridPairInspectorT8Advanced` | 4 / 1 | `H3_T8_HYBRID_PLAN` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Low VRAM Attention / 低显存注意力 (Advanced EXP/T8)](ports-15.md#node-141) | `MiniMaxH3LowVRAMAttentionT8Advanced` | 2 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 MLP Activation Chunk / MLP激活分块 (Advanced)](ports-15.md#node-142) | `MiniMaxH3ActivationChunkT8Advanced` | 10 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Trajectory Checkpoint Load / 轨迹续跑 (Advanced)](ports-15.md#node-143) | `MiniMaxH3TrajectoryCheckpointLoadT8Advanced` | 4 / 0 | `LATENT` · `SIGMAS` · `STRING` … |
| [MiniMax H3 Trajectory Checkpoint Save / 轨迹保存 (Advanced)](ports-15.md#node-144) | `MiniMaxH3TrajectoryCheckpointSaveT8Advanced` | 4 / 0 | `STRING` |
| [MiniMax H3 Trajectory Probe / 采样轨迹探针 (Advanced)](ports-15.md#node-145) | `MiniMaxH3TrajectoryProbeT8Advanced` | 7 / 0 | `H3_T8_TRAJECTORY_PROBE` · `SIGMAS` · `STRING` … |
| [MiniMax H3 VRAM Policy / VBAR显存预留策略 (Advanced)](ports-15.md#node-146) | `MiniMaxH3VRAMPolicyT8Advanced` | 10 / 0 | `H3_T8_VRAM_POLICY` · `BOOLEAN` · `STRING` |

<a name="group-27"></a>

### T8/MiniMax H3/Output/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Safe AV Save / 安全音视频保存 (Advanced EXP/T8)](ports-15.md#node-147) | `MiniMaxH3SafeAVSaveT8Advanced` | 4 / 0 | `VIDEO` · `STRING` |

<a name="group-28"></a>

### T8/MiniMax H3/Performance/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Forward Sync Optimization (T8 Advanced)](ports-15.md#node-148) | `MiniMaxH3ForwardSyncOptimizationT8Advanced` | 1 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 OpenVDN Execution Plan (Advanced/T8)](ports-15.md#node-149) | `MiniMaxH3VDNExecutionPlanT8Advanced` | 2 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 OpenVDN Model Composer (Advanced/T8)](ports-15.md#node-150) | `MiniMaxH3VDNModelComposerT8Advanced` | 5 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 OpenVDN Runtime Audit (Advanced/T8)](ports-16.md#node-151) | `MiniMaxH3VDNRuntimeAuditT8Advanced` | 5 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 VDN Two-Pass Refine / VDN二采 (Advanced EXP/T8)](ports-16.md#node-152) | `MiniMaxH3VDNRefinePlanT8Advanced` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |

<a name="group-29"></a>

### T8/MiniMax H3/Performance/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 FastH3 4-Step Setup (Advanced EXP/T8)](ports-16.md#node-153) | `MiniMaxH3FastH34StepSetupT8Advanced` | 4 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow 8-Step Plan (EXP/T8)](ports-16.md#node-154) | `MiniMaxH3HyperFlowPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow AV Sampler (EXP/T8)](ports-16.md#node-155) | `MiniMaxH3HyperFlowSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow Continuous Split (EXP/T8)](ports-16.md#node-156) | `MiniMaxH3HyperFlowSplitT8Advanced` | 7 / 1 | `LATENT` · `STRING` |
| [MiniMax H3 HyperFlow Head 4 Plan (EXP/T8)](ports-16.md#node-157) | `MiniMaxH3HyperFlowHeadPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow Latent Parity Audit (EXP/T8)](ports-16.md#node-158) | `MiniMaxH3HyperFlowLatentParityT8Advanced` | 2 / 0 | `STRING` |
| [MiniMax H3 HyperFlow Loader (Two-Time EXP/T8)](ports-16.md#node-159) | `MiniMaxH3HyperFlowLoaderT8Advanced` | 2 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 HyperFlow Partial 4 Sampler (EXP/T8)](ports-16.md#node-160) | `MiniMaxH3HyperFlowCoarseSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow Partial 4+4 Refine (EXP/T8)](ports-17.md#node-161) | `MiniMaxH3HyperFlowPartialRefineSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 HyperFlow Tail 4 Plan (EXP/T8)](ports-17.md#node-162) | `MiniMaxH3HyperFlowTailPlanT8Advanced` | 1 / 0 | `T8_H3_HYPERFLOW_PLAN_V1` · `STRING` |
| [MiniMax H3 HyperFlow Tail New-Noise Sampler (EXP/T8)](ports-17.md#node-163) | `MiniMaxH3HyperFlowRefineSamplerT8Advanced` | 3 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 LightX2V SLA + KJ Sage Composer (Advanced EXP)](ports-17.md#node-164) | `MiniMaxH3LightX2VSLAKJSageComposerT8Advanced` | 6 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |
| [MiniMax H3 LightX2V SLA Loader + Attention (Advanced EXP)](ports-17.md#node-165) | `MiniMaxH3LightX2VSLAT8Advanced` | 6 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |
| [MiniMax H3 LightX2V SLA Runtime Audit (Advanced EXP)](ports-17.md#node-166) | `MiniMaxH3LightX2VSLAAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 PDD 8-Step Setup (T8 Advanced EXP)](ports-17.md#node-167) | `MiniMaxH3PDD8StepSetupT8Advanced` | 5 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Progressive Dual Setup / 渐进双模型配置 (EXP/T8)](ports-17.md#node-168) | `MiniMaxH3ProgressiveSetupEXPT8` | 4 / 1 | `MODEL` · `SAMPLER` · `SIGMAS` |
| [MiniMax H3 Progressive Sampler / 渐进分辨率首采 (EXP/T8)](ports-17.md#node-169) | `MiniMaxH3ProgressiveSamplerEXPT8` | 14 / 8 | `LATENT` · `STRING` |
| [MiniMax H3 SLA Dynamic LoRA Bypass V2 (Advanced EXP)](ports-17.md#node-170) | `MiniMaxH3SLADynamicLoRABypassV2T8Advanced` | 2 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 SLA Precision V2 Attention (Advanced EXP)](ports-18.md#node-171) | `MiniMaxH3SLAPrecisionV2T8Advanced` | 8 / 5 | `MODEL` · `MINIMAX_H3_SLA_PRECISION_V2_RUNTIME` · `STRING` |
| [MiniMax H3 SLA Precision V2 Runtime Audit (Advanced EXP)](ports-18.md#node-172) | `MiniMaxH3SLAPrecisionV2AuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 TST Temporal Query / 时序Query修正 (EXP/T8)](ports-18.md#node-173) | `MiniMaxH3TSTModelEXPT8` | 5 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Turbo / SLA Profile Router (Advanced EXP)](ports-18.md#node-174) | `MiniMaxH3TurboSLAProfileRouterT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_LIGHTX2V_SLA_RUNTIME` · `STRING` |

<a name="group-30"></a>

### T8/MiniMax H3/Post FX/DLSS-FI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 DLSS 视频插帧 2x (T8 EXP)](ports-18.md#node-175) | `MiniMaxH3DLSSFrameInterpolationEXPT8` | 4 / 0 | `VIDEO` · `STRING` |

<a name="group-31"></a>

### T8/MiniMax H3/Post FX/DLSS-NR

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 DLSS-NR Image / 图片超分 (T8 Advanced)](ports-18.md#node-176) | `MiniMaxH3DLSSNRImageSuperResolutionT8Advanced` | 17 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 DLSS-NR Runtime Audit (T8 Advanced)](ports-18.md#node-177) | `MiniMaxH3DLSSNRRuntimeAuditT8Advanced` | 4 / 0 | `T8_DLSS_NR_RUNTIME` · `BOOLEAN` · `STRING` |
| [MiniMax H3 DLSS-NR Video File / 文件视频超分 (T8 Advanced)](ports-18.md#node-178) | `MiniMaxH3DLSSNRVideoFileT8Advanced` | 20 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 DLSS-NR Video Frames / 帧序列超分 (T8 Advanced)](ports-18.md#node-179) | `MiniMaxH3DLSSNRVideoFramesT8Advanced` | 19 / 1 | `IMAGE` · `AUDIO` · `STRING` |

<a name="group-32"></a>

### T8/MiniMax H3/Post FX/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Skin Finish / H3肤质收尾 (Advanced)](ports-18.md#node-180) | `MiniMaxH3SkinFinishAdvancedT8` | 16 / 3 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish / H3肤质收尾 (T8)](ports-19.md#node-181) | `MiniMaxH3SkinFinishT8` | 8 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Dichromatic Specular / 二色反射高光抑制 (Advanced EXP)](ports-19.md#node-182) | `MiniMaxH3SkinFinishDichromaticT8Advanced` | 25 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Frequency Split / 肤色纹理解耦 (Advanced EXP)](ports-19.md#node-183) | `MiniMaxH3SkinFinishFrequencySplitT8Advanced` | 13 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Guided Surface / 引导滤波肤质收尾 (Advanced EXP)](ports-19.md#node-184) | `MiniMaxH3SkinFinishSurfaceT8Advanced` | 27 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Multi-Person / 多人肤质收尾 (Advanced)](ports-19.md#node-185) | `MiniMaxH3SkinFinishMultiPersonT8Advanced` | 19 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Multi-Person Profile Semantic Mask / 多人侧脸语义皮肤遮罩 (Advanced EXP)](ports-19.md#node-186) | `MiniMaxH3SkinFinishMultiPersonProfileSemanticMaskT8Advanced` | 17 / 1 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Multi-Person Semantic Mask / 多人语义皮肤遮罩 (Advanced EXP)](ports-19.md#node-187) | `MiniMaxH3SkinFinishMultiPersonSemanticMaskT8Advanced` | 16 / 1 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Per-Person / 逐人物逐镜头肤质收尾 (Advanced EXP)](ports-19.md#node-188) | `MiniMaxH3SkinFinishPerPersonT8Advanced` | 15 / 3 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Person Profile / 逐人物肤质参数 (Advanced EXP)](ports-19.md#node-189) | `MiniMaxH3SkinFinishPersonProfileT8Advanced` | 7 / 1 | `H3_T8_SKIN_FINISH_PERSON_PROFILES` · `STRING` |
| [MiniMax H3 Skin Finish Preview / 肤质收尾预览审计 (Advanced)](ports-19.md#node-190) | `MiniMaxH3SkinFinishPreviewAuditT8Advanced` | 9 / 2 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 Skin Finish Quality Stream / 语义低内存肤质收尾 (Advanced EXP)](ports-20.md#node-191) | `MiniMaxH3SkinFinishQualityVideoStreamT8Advanced` | 28 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Skin Finish Safety Audit / 肤质候选安全审计 (Advanced EXP)](ports-20.md#node-192) | `MiniMaxH3SkinFinishSafetyAuditT8Advanced` | 12 / 3 | `IMAGE` · `AUDIO` · `BOOLEAN` … |
| [MiniMax H3 Skin Finish Semantic Mask / 语义皮肤遮罩 (Advanced EXP)](ports-20.md#node-193) | `MiniMaxH3SkinFinishSemanticMaskT8Advanced` | 11 / 0 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 Skin Finish Specular-Aware Split / 高光感知纹理解耦 (Advanced EXP)](ports-20.md#node-194) | `MiniMaxH3SkinFinishSpecularFrequencyT8Advanced` | 19 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Studio Timeline / 逐人物肤质时间执行 (Advanced EXP)](ports-20.md#node-195) | `MiniMaxH3SkinFinishTimelineT8Advanced` | 11 / 2 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Texture Guard / 肤质纹理保护 (Advanced EXP)](ports-20.md#node-196) | `MiniMaxH3SkinFinishTextureGuardT8Advanced` | 13 / 1 | `IMAGE` · `AUDIO` · `MASK` … |
| [MiniMax H3 Skin Finish Timeline Keyframe / 肤质时间关键帧 (Advanced EXP)](ports-20.md#node-197) | `MiniMaxH3SkinFinishTimelineKeyframeT8Advanced` | 11 / 1 | `H3_T8_SKIN_FINISH_TIMELINE_PLAN` · `STRING` |
| [MiniMax H3 Skin Finish Video Finalize / 原音频封装 (Advanced)](ports-20.md#node-198) | `MiniMaxH3SkinFinishVideoFinalizeT8Advanced` | 5 / 0 | `VIDEO` · `STRING` |
| [MiniMax H3 Skin Finish Video Stream / 两遍低内存肤质收尾 (Advanced)](ports-20.md#node-199) | `MiniMaxH3SkinFinishVideoStreamT8Advanced` | 17 / 0 | `VIDEO` · `STRING` |

<a name="group-33"></a>

### T8/MiniMax H3/Post FX/Experimental/FlashVSR

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 FlashVSR Model / 视频超分模型 (T8 Advanced EXP)](ports-20.md#node-200) | `MiniMaxH3FlashVSRModelT8Advanced` | 3 / 0 | `H3_T8_FLASHVSR_MODEL` · `STRING` |
| [MiniMax H3 FlashVSR Plan / 质量与显存计划 (T8 Advanced EXP)](ports-21.md#node-201) | `MiniMaxH3FlashVSRExecutionPlanT8Advanced` | 9 / 0 | `H3_T8_FLASHVSR_PLAN` · `STRING` |
| [MiniMax H3 FlashVSR Restore / 视频超分执行 (T8 Advanced EXP)](ports-21.md#node-202) | `MiniMaxH3FlashVSRRestoreT8Advanced` | 7 / 1 | `IMAGE` · `AUDIO` · `STRING` |

<a name="group-34"></a>

### T8/MiniMax H3/Post FX/Experimental/Temporal Restoration

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 RealBasicVSR Temporal Restore / 时序修复 (Advanced)](ports-21.md#node-203) | `MiniMaxH3RealBasicVSRRestoreT8Advanced` | 9 / 1 | `IMAGE` · `AUDIO` · `STRING` |

<a name="group-35"></a>

### T8/MiniMax H3/Post FX/Topaz

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Official Topaz · 环境检查 (T8 EXP)](ports-21.md#node-204) | `MiniMaxH3TopazEnvironmentEXPT8` | 3 / 0 | `T8_OFFICIAL_TOPAZ_RUNTIME` · `STRING` |
| [Official Topaz · 视频插帧 (T8 EXP)](ports-21.md#node-205) | `MiniMaxH3TopazFrameInterpolationEXPT8` | 6 / 5 | `VIDEO` · `STRING` |
| [Official Topaz · 视频高清增强 (T8 EXP)](ports-21.md#node-206) | `MiniMaxH3TopazVideoEXPT8` | 6 / 21 | `VIDEO` · `STRING` |

<a name="group-36"></a>

### T8/MiniMax H3/Prompt/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Prompt Budget + Role Compiler / 提示词预算与角色编译 (Advanced/T8)](ports-21.md#node-207) | `MiniMaxH3PromptBudgetCompilerT8Advanced` | 10 / 1 | `STRING` · `BOOLEAN` · `INT` |
| [MiniMax H3 Prompt Provider Router / 提示词服务路由 (Advanced/T8)](ports-21.md#node-208) | `MiniMaxH3PromptProviderRouterT8Advanced` | 20 / 2 | `STRING` |
| [MiniMax H3 Prompt Semantic Contract Audit / 提示词语义合同审计 (Advanced/T8)](ports-21.md#node-209) | `MiniMaxH3PromptSemanticContractAuditT8Advanced` | 7 / 0 | `STRING` · `BOOLEAN` |

<a name="group-37"></a>

### T8/MiniMax H3/Quality/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 AV Sigma Same-NFE / 音画同NFE重分布 (Advanced)](ports-21.md#node-210) | `MiniMaxH3AVSigmaSameNFERedistributionT8Advanced` | 9 / 0 | `SIGMAS` · `INT` · `STRING` |
| [MiniMax H3 AV Sigma Tail Subdivision / 音画尾段细分 (Advanced)](ports-22.md#node-211) | `MiniMaxH3AVSigmaTailSubdivisionT8Advanced` | 13 / 0 | `SIGMAS` · `INT` · `STRING` |
| [MiniMax H3 AV Tail Detail Schedule / 音画尾段细化 (Advanced)](ports-22.md#node-212) | `MiniMaxH3AVTailDetailScheduleT8Advanced` | 6 / 0 | `SIGMAS` · `INT` · `STRING` |
| [MiniMax H3 Detail Mixer Sampler / 混合细节采样 (Advanced)](ports-22.md#node-213) | `MiniMaxH3DetailMixerSamplerT8Advanced` | 23 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Dynamic Guidance / 动态引导 (Advanced)](ports-22.md#node-214) | `MiniMaxH3DynamicCFGGuiderT8Advanced` | 14 / 1 | `GUIDER` · `H3_T8_DYNAMIC_GUIDANCE_RUNTIME` · `STRING` |
| [MiniMax H3 Dynamic Guidance Audit / 动态引导审计 (Advanced)](ports-22.md#node-215) | `MiniMaxH3DynamicGuidanceAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Enhance-A-Video + BlockCache (Advanced EXP)](ports-22.md#node-216) | `MiniMaxH3EnhanceAVideoBlockCacheComposerT8Advanced` | 8 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Long Video (Advanced EXP)](ports-22.md#node-217) | `MiniMaxH3EnhanceAVideoLongVideoComposerT8Advanced` | 10 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Prompt Relay (Advanced EXP)](ports-22.md#node-218) | `MiniMaxH3EnhanceAVideoPromptRelayComposerT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + STG (Advanced EXP)](ports-22.md#node-219) | `MiniMaxH3EnhanceAVideoSTGComposerT8Advanced` | 14 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video + Strict Sage (Advanced EXP)](ports-22.md#node-220) | `MiniMaxH3EnhanceAVideoSageComposerT8Advanced` | 10 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video / FETA (Advanced EXP)](ports-23.md#node-221) | `MiniMaxH3EnhanceAVideoT8Advanced` | 9 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video Ref2VA / Hybrid Composer (Advanced EXP)](ports-23.md#node-222) | `MiniMaxH3EnhanceAVideoReferenceComposerT8Advanced` | 8 / 0 | `MODEL` · `H3_T8_EAV_RUNTIME` · `STRING` |
| [MiniMax H3 Enhance-A-Video Runtime Audit (Advanced EXP)](ports-23.md#node-223) | `MiniMaxH3EnhanceAVideoAuditT8Advanced` | 2 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Latent / 脸部二次生成条件 (Advanced)](ports-23.md#node-224) | `MiniMaxH3FaceRefineConditioningT8Advanced` | 7 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Plan / 远景脸修复规划 (Advanced)](ports-23.md#node-225) | `MiniMaxH3FaceRefinePlanT8Advanced` | 18 / 0 | `H3_T8_FACE_REFINE_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Face Refine Sampler / 低去噪双时钟采样 (Advanced)](ports-23.md#node-226) | `MiniMaxH3FaceRefineSamplerT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Face Refine Stitch Audit / 脸部回贴审计 (Advanced)](ports-23.md#node-227) | `MiniMaxH3FaceRefineStitchAuditT8Advanced` | 10 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Joint AV RF Restart / 联合音画流重启 (Advanced)](ports-23.md#node-228) | `MiniMaxH3RectifiedFlowRestartSamplerT8Advanced` | 8 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Motion Quality Audit / 高速动态质量审计 (Advanced)](ports-23.md#node-229) | `MiniMaxH3MotionQualityAuditT8Advanced` | 12 / 1 | `BOOLEAN` · `INT` · `STRING` |
| [MiniMax H3 Motion Repair Plan / 动态风险重做计划 (Advanced)](ports-23.md#node-230) | `MiniMaxH3MotionRepairPlanT8Advanced` | 10 / 0 | `H3_T8_REPAIR_PLAN` · `INT` · `STRING` |
| [MiniMax H3 Smooth Model-Time Bias / 平滑模型时间偏置 (Advanced)](ports-24.md#node-231) | `MiniMaxH3ModelTimeBiasSamplerT8Advanced` | 9 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |
| [MiniMax H3 Spatio-Temporal Guidance / 时空引导 (Advanced)](ports-24.md#node-232) | `MiniMaxH3SpatioTemporalGuidanceT8Advanced` | 7 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 Temporal Detail Enhance / 时序保护细节增强 (Advanced)](ports-24.md#node-233) | `MiniMaxH3TemporalDetailEnhanceT8Advanced` | 9 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Two-Pass Detail Mixer / 二采混合细节设置 (Advanced)](ports-24.md#node-234) | `MiniMaxH3TwoPassDetailMixerT8Advanced` | 22 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |

<a name="group-38"></a>

### T8/MiniMax H3/Quality/Experimental/Face Refine Multi-Person

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Face Cast Merge / 2-3人角色表 (Advanced)](ports-24.md#node-235) | `MiniMaxH3FaceCastMergeT8Advanced` | 1 / 1 | `H3_T8_MULTIFACE_CAST` · `IMAGE` · `STRING` |
| [MiniMax H3 Face Character Profile / 多人角色参考 (Advanced)](ports-24.md#node-236) | `MiniMaxH3FaceCharacterProfileT8Advanced` | 3 / 0 | `H3_T8_MULTIFACE_CHARACTER_PROFILE` · `IMAGE` · `STRING` |
| [MiniMax H3 Face Track Assign / 轨迹绑定角色 (Advanced)](ports-24.md#node-237) | `MiniMaxH3FaceTrackAssignT8Advanced` | 10 / 0 | `H3_T8_MULTIFACE_IDENTITY_ASSIGNMENT` · `IMAGE` · `STRING` … |
| [MiniMax H3 Multi-Face Composite / 多人候选合成 (Advanced)](ports-24.md#node-238) | `MiniMaxH3MultiFaceCompositeT8Advanced` | 6 / 1 | `IMAGE` · `H3_T8_MULTIFACE_COMPOSITE` · `STRING` … |
| [MiniMax H3 Multi-Face Repair Job / 单角色修复任务 (Advanced)](ports-24.md#node-239) | `MiniMaxH3MultiFaceRepairJobT8Advanced` | 13 / 2 | `H3_T8_FACE_REFINE_PARITY_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 SAM3.1 Multi-Person Track / 多人分色追踪 (Advanced)](ports-24.md#node-240) | `MiniMaxH3SAM31MultiPersonTrackT8Advanced` | 11 / 0 | `H3_T8_SAM31_MULTIFACE_TRACK_PLAN` · `IMAGE` · `STRING` … |

<a name="group-39"></a>

### T8/MiniMax H3/Quality/Experimental/Face Refine Parity

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Face Refine MANUAL512 REL Baseline / 人工验收512相对模式基线 (Advanced)](ports-25.md#node-241) | `MiniMaxH3FaceRefineManual512RelativeBaselineT8Advanced` | 7 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Face Refine Parity Latent / 原版机制Latent (Advanced)](ports-25.md#node-242) | `MiniMaxH3FaceRefineParityLatentT8Advanced` | 7 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Parity Plan / 原版机制规划 (Advanced)](ports-25.md#node-243) | `MiniMaxH3FaceRefineParityPlanT8Advanced` | 19 / 0 | `H3_T8_FACE_REFINE_PARITY_PLAN` · `IMAGE` · `STRING` … |
| [MiniMax H3 Face Refine Parity Stitch / 原版机制回贴 (Advanced)](ports-25.md#node-244) | `MiniMaxH3FaceRefineParityStitchT8Advanced` | 11 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Per-Frame Denoise / 逐帧去噪 (Advanced)](ports-25.md#node-245) | `MiniMaxH3FaceRefinePerFrameDenoiseT8Advanced` | 11 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Face Refine Quality Gate / 候选质量门 (Advanced)](ports-25.md#node-246) | `MiniMaxH3FaceRefineQualityGateT8Advanced` | 11 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Sampler-Mask Fix V1.1 / 采样遮罩修正 (Advanced)](ports-25.md#node-247) | `MiniMaxH3FaceRefineSamplerMaskPatchV11T8Advanced` | 4 / 0 | `MODEL` · `LATENT` · `STRING` |

<a name="group-40"></a>

### T8/MiniMax H3/Quality/Experimental/Face Refine Window

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Face Refine Manual Review / 人工选择回贴 (Advanced)](ports-25.md#node-248) | `MiniMaxH3FaceRefineManualReviewT8Advanced` | 8 / 0 | `IMAGE` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Window Extract / 合法窗口提取 (Advanced)](ports-25.md#node-249) | `MiniMaxH3FaceRefineWindowExtractT8Advanced` | 4 / 1 | `IMAGE` · `AUDIO` · `H3_T8_FACE_REFINE_WINDOW_MAPPING` … |
| [MiniMax H3 Face Refine Window Plan / 局部修脸窗口规划 (Advanced)](ports-25.md#node-250) | `MiniMaxH3FaceRefineWindowPlanT8Advanced` | 12 / 0 | `H3_T8_FACE_REFINE_WINDOW_PLAN` · `MASK` · `INT` … |
| [MiniMax H3 Face Refine Window Studio Commit / 人工决策提交 (Advanced)](ports-26.md#node-251) | `MiniMaxH3FaceRefineWindowStudioCommitT8Advanced` | 12 / 0 | `IMAGE` · `MASK` · `BOOLEAN` … |
| [MiniMax H3 Face Refine Window Studio Compose / 已接受窗口合成 (Advanced)](ports-26.md#node-252) | `MiniMaxH3FaceRefineWindowStudioComposeT8Advanced` | 3 / 1 | `IMAGE` · `MASK` · `BOOLEAN` … |
| [MiniMax H3 Face Refine Window Studio Start / 多窗口串行启动 (Advanced)](ports-26.md#node-253) | `MiniMaxH3FaceRefineWindowStudioStartT8Advanced` | 6 / 0 | `INT` · `STRING` · `BOOLEAN` |

<a name="group-41"></a>

### T8/MiniMax H3/Quality/Experimental/Motion Recovery

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Motion Auto Gate / 动作自动修复旁路 (Advanced)](ports-26.md#node-254) | `MiniMaxH3MotionAutoGateT8Advanced` | 6 / 0 | `IMAGE` · `AUDIO` · `BOOLEAN` … |
| [MiniMax H3 Motion Overload Analyze / 动作过载分析 (Advanced)](ports-26.md#node-255) | `MiniMaxH3MotionOverloadAnalyzeT8Advanced` | 11 / 0 | `H3_T8_MOTION_RECOVERY_PLAN` · `IMAGE` · `BOOLEAN` … |
| [MiniMax H3 Motion Recover AV / 动作音画回时钟 (Advanced)](ports-26.md#node-256) | `MiniMaxH3MotionRecoverAVT8Advanced` | 6 / 0 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 Motion Recovery Composer / 动作二采编排 (Advanced)](ports-26.md#node-257) | `MiniMaxH3MotionRecoveryComposerT8Advanced` | 6 / 0 | `LATENT` · `SIGMAS` · `H3_T8_MOTION_RECOVERY_PLAN` … |
| [MiniMax H3 Motion Retiming Prepare / 动作扩时二采准备 (Advanced)](ports-26.md#node-258) | `MiniMaxH3MotionRetimingPrepareT8Advanced` | 4 / 2 | `LATENT` · `IMAGE` · `AUDIO` … |
| [MiniMax H3 Motion Segment Plan / 动作分段窗口计划 (Advanced)](ports-26.md#node-259) | `MiniMaxH3MotionSegmentPlanT8Advanced` | 7 / 0 | `IMAGE` · `H3_T8_MOTION_RECOVERY_PLAN` · `AUDIO` … |
| [MiniMax H3 Motion Window Collect / 动作窗口断点收集 (Advanced)](ports-26.md#node-260) | `MiniMaxH3MotionWindowCollectT8Advanced` | 10 / 0 | `IMAGE` · `AUDIO` · `BOOLEAN` … |

<a name="group-42"></a>

### T8/MiniMax H3/Quality/Experimental/Optical Flow

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 RAFT Mask Propagation / 光流遮罩传播 (Advanced)](ports-27.md#node-261) | `MiniMaxH3RAFTMaskPropagationT8Advanced` | 13 / 0 | `MASK` · `IMAGE` · `STRING` |
| [MiniMax H3 RAFT Motion Audit / 光流运动审计 (Advanced)](ports-27.md#node-262) | `MiniMaxH3RAFTMotionAuditT8Advanced` | 9 / 0 | `IMAGE` · `STRING` · `FLOAT` … |

<a name="group-43"></a>

### T8/MiniMax H3/RAVEN Streaming/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 RAVEN Guarded Loader / 受保护加载器 (Advanced EXP/T8)](ports-27.md#node-263) | `MiniMaxH3RavenGuardedLoaderT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3 RAVEN Request Audit / 流式请求审计 (Advanced EXP/T8)](ports-27.md#node-264) | `MiniMaxH3RavenRequestAuditT8Advanced` | 11 / 0 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [MiniMax H3 RAVEN Streaming Profile / 流式参数配置 (Advanced EXP/T8)](ports-27.md#node-265) | `MiniMaxH3RavenStreamingProfileT8Advanced` | 7 / 0 | `INT` · `FLOAT` · `COMBO` … |

<a name="group-44"></a>

### T8/MiniMax H3/Repair/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 LanPaint AV Composite / 原片音画回贴 (Advanced)](ports-27.md#node-266) | `MiniMaxH3LanPaintAVCompositeT8Advanced` | 7 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [MiniMax H3 LanPaint AV Prepare / 音画局部重绘准备 (Advanced)](ports-27.md#node-267) | `MiniMaxH3LanPaintAVPrepareT8Advanced` | 7 / 1 | `LATENT` · `IMAGE` · `AUDIO` … |

<a name="group-45"></a>

### T8/MiniMax H3/SPEED/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Modality-Stable AV Noise / AV独立随机噪声 (Advanced)](ports-27.md#node-268) | `MiniMaxH3SPEEDModalityStableNoiseT8Advanced` | 1 / 0 | `NOISE` |
| [MiniMax H3 SPEED Calibration Window / 画幅安全标定窗口 (Advanced)](ports-27.md#node-269) | `MiniMaxH3SPEEDCalibrationWindowT8Advanced` | 7 / 0 | `IMAGE` · `INT` · `STRING` |
| [MiniMax H3 SPEED Model + VAE Fingerprint / 模型与VAE指纹 (Advanced)](ports-27.md#node-270) | `MiniMaxH3SPEEDModelVAEFingerprintT8Advanced` | 2 / 0 | `STRING` |
| [MiniMax H3 SPEED Plan / 渐进分辨率计划 (Advanced)](ports-28.md#node-271) | `MiniMaxH3SPEEDPlanT8Advanced` | 11 / 1 | `H3_T8_SPEED_PLAN` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset Accumulate / 频谱数据集累积 (Advanced)](ports-28.md#node-272) | `MiniMaxH3SPEEDSpectrumDatasetAccumulateT8Advanced` | 6 / 3 | `H3_T8_SPEED_SPECTRUM_DATASET` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset File / 频谱数据集文件 (Advanced)](ports-28.md#node-273) | `MiniMaxH3SPEEDSpectrumDatasetFileT8Advanced` | 4 / 1 | `H3_T8_SPEED_SPECTRUM_DATASET` · `STRING` |
| [MiniMax H3 SPEED Spectrum Dataset Finalize / 频谱数据集定稿 (Advanced)](ports-28.md#node-274) | `MiniMaxH3SPEEDSpectrumDatasetFinalizeT8Advanced` | 4 / 0 | `H3_T8_SPEED_PROFILE` · `STRING` |
| [MiniMax H3 SPEED Spectrum Harvester / 空间频谱标定 (Advanced)](ports-28.md#node-275) | `MiniMaxH3SPEEDSpectrumHarvesterT8Advanced` | 8 / 0 | `H3_T8_SPEED_PROFILE` · `STRING` |
| [MiniMax H3 SPEED Stage Source / 分阶段条件源 (Advanced)](ports-28.md#node-276) | `MiniMaxH3SPEEDSourceT8Advanced` | 15 / 8 | `H3_T8_SPEED_SOURCE` · `STRING` |
| [MiniMax H3 SPEED Whole-Chain Sampler / 整链采样 (Advanced)](ports-28.md#node-277) | `MiniMaxH3SPEEDSamplerT8Advanced` | 7 / 0 | `LATENT` · `AUDIO` · `STRING` |

<a name="group-46"></a>

### T8/MiniMax H3/Sampling/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Dual-Clock AYS Schedule Contract (Advanced EXP)](ports-28.md#node-278) | `MiniMaxH3DualClockAYSScheduleT8Advanced` | 9 / 0 | `MODEL` · `SAMPLER` · `SIGMAS` … |

<a name="group-47"></a>

### T8/MiniMax H3/Semantic Bridge

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 Semantic Bridge / 应用条件 (T8 EXP)](ports-28.md#node-279) | `MiniMaxH3SemanticBridgeApplyT8` | 2 / 0 | `CONDITIONING` · `STRING` |
| [H3 Semantic Bridge / 模型与设置 (T8 EXP)](ports-28.md#node-280) | `MiniMaxH3SemanticBridgeConfigT8` | 7 / 0 | `T8_SEMANTIC_BRIDGE` · `STRING` |

<a name="group-48"></a>

### T8/MiniMax H3/Source AV/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 AV Latent Separate / 联合潜空间拆分 (EXP/T8)](ports-29.md#node-281) | `MiniMaxH3AVLatentSeparateT8` | 1 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Source AV Prepare / 来源音画重绘准备 (EXP/T8)](ports-29.md#node-282) | `MiniMaxH3SourceAVPrepareT8` | 8 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Source Media Window / 来源视频窗口 (EXP/T8)](ports-29.md#node-283) | `MiniMaxH3SourceMediaWindowT8` | 8 / 1 | `IMAGE` · `AUDIO` · `INT` … |

<a name="group-49"></a>

### T8/MiniMax H3/Speech/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Dialogue Boundary Analyzer / 对白边界分析 (EXP/T8)](ports-29.md#node-284) | `MiniMaxH3DialogueBoundaryAnalyzerT8` | 8 / 0 | `STRING` · `BOOLEAN` · `FLOAT` … |
| [MiniMax H3 Dialogue Safe Master / 对白安全混音 (EXP/T8)](ports-29.md#node-285) | `MiniMaxH3DialogueSafeMasterT8` | 15 / 3 | `AUDIO` · `STRING` |
| [MiniMax H3 Dialogue Script / 对话脚本 (EXP/T8)](ports-29.md#node-286) | `MiniMaxH3DialogueScriptT8` | 5 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Dialogue Turn Select / 选择对白句 (EXP/T8)](ports-29.md#node-287) | `MiniMaxH3DialogueTurnSelectT8` | 2 / 0 | `H3_T8_VOICE_PROFILE` · `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Joint Dialogue Conditioning / 多人同段条件 (EXP/T8)](ports-29.md#node-288) | `MiniMaxH3JointDialogueConditioningT8` | 8 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Speech Abnormal-Exit Guard / 异常释放保护 (EXP/T8)](ports-29.md#node-289) | `MiniMaxH3SpeechGuardT8` | 1 / 0 | `H3_T8_SPEECH_GUARD` · `STRING` |
| [MiniMax H3 Speech ADR Exact Fit / 配音精确时长 (EXP/T8)](ports-29.md#node-290) | `MiniMaxH3SpeechADRFitT8` | 6 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Assemble / 语音时间线 (EXP/T8)](ports-30.md#node-291) | `MiniMaxH3SpeechAssembleT8` | 5 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Conditioning / 语音条件 (EXP/T8)](ports-30.md#node-292) | `MiniMaxH3SpeechConditioningT8` | 8 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Speech Decode / 仅解码语音 (EXP/T8)](ports-30.md#node-293) | `MiniMaxH3SpeechDecodeT8` | 5 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Finalize &amp; Release / 完成并释放 (EXP/T8)](ports-30.md#node-294) | `MiniMaxH3SpeechFinalizeT8` | 2 / 2 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Accept / 接受语音分段 (EXP/T8)](ports-30.md#node-295) | `MiniMaxH3SpeechLongFormAcceptT8` | 9 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Compose / 合成长文本 (EXP/T8)](ports-30.md#node-296) | `MiniMaxH3SpeechLongFormComposeT8` | 4 / 0 | `AUDIO` · `STRING` |
| [MiniMax H3 Speech Long Form Control / 长文本控制 (EXP/T8)](ports-30.md#node-297) | `MiniMaxH3SpeechLongFormControlT8` | 3 / 0 | `STRING` |
| [MiniMax H3 Speech Long Form Start/Resume / 长文本恢复 (EXP/T8)](ports-30.md#node-298) | `MiniMaxH3SpeechLongFormStartT8` | 2 / 0 | `H3_T8_SPEECH_LONGFORM_SESSION` · `H3_T8_VOICE_PROFILE` · `INT` … |
| [MiniMax H3 Speech Performance Direction / 演绎控制 (EXP/T8)](ports-30.md#node-299) | `MiniMaxH3SpeechPerformanceT8` | 8 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Speech Plan / 语音规划 (EXP/T8)](ports-30.md#node-300) | `MiniMaxH3SpeechPlanT8` | 10 / 0 | `H3_T8_SPEECH_PLAN` · `STRING` |
| [MiniMax H3 Speech Studio / 一站式语音 (EXP/T8)](ports-31.md#node-301) | `MiniMaxH3SpeechStudioT8` | 27 / 1 | `AUDIO` · `STRING` · `LATENT` … |
| [MiniMax H3 Speech Verify &amp; Align / ASR校验裁切 (EXP/T8)](ports-31.md#node-302) | `MiniMaxH3SpeechVerifyT8` | 17 / 1 | `AUDIO` · `STRING` · `FLOAT` … |
| [MiniMax H3 Speech VRAM Preflight / 显存预检 (EXP/T8)](ports-31.md#node-303) | `MiniMaxH3SpeechVRAMPreflightT8` | 3 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [MiniMax H3 Timed Background Bed Lock / 分时背景底轨锁定 (EXP/T8)](ports-31.md#node-304) | `MiniMaxH3TimedAudioBedLockT8` | 8 / 0 | `LATENT` · `STRING` |
| [MiniMax H3 Voice Library Delete / 删除音色 (EXP/T8)](ports-31.md#node-305) | `MiniMaxH3VoiceLibraryDeleteT8` | 2 / 0 | `STRING` |
| [MiniMax H3 Voice Library Load / 加载音色 (EXP/T8)](ports-31.md#node-306) | `MiniMaxH3VoiceLibraryLoadT8` | 1 / 0 | `H3_T8_VOICE_PROFILE` · `STRING` |
| [MiniMax H3 Voice Library Save / 保存音色 (EXP/T8)](ports-31.md#node-307) | `MiniMaxH3VoiceLibrarySaveT8` | 3 / 0 | `H3_T8_VOICE_PROFILE` · `STRING` |
| [MiniMax H3 Voice Profile / 音色资料 (EXP/T8)](ports-31.md#node-308) | `MiniMaxH3VoiceProfileT8` | 9 / 1 | `H3_T8_VOICE_PROFILE` · `AUDIO` · `STRING` |

<a name="group-50"></a>

### T8/MiniMax H3/Still/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Five-View Character Sheet (EXP/T8)](ports-31.md#node-309) | `MiniMaxH3FiveViewConditioningEXPT8` | 5 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Five-View Decode (EXP/T8)](ports-31.md#node-310) | `MiniMaxH3FiveViewDecodeEXPT8` | 2 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Reference Image Edit (EXP/T8)](ports-32.md#node-311) | `MiniMaxH3StillConditioningT8` | 12 / 1 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3 Still Decode (EXP/T8)](ports-32.md#node-312) | `MiniMaxH3StillDecodeT8` | 4 / 0 | `IMAGE` · `STRING` |
| [MiniMax H3 Still Preflight (EXP/T8)](ports-32.md#node-313) | `MiniMaxH3StillPreflightT8` | 6 / 4 | `BOOLEAN` · `INT` · `STRING` |

<a name="group-51"></a>

### T8/MiniMax H3/Studio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [曜石导演台 / Obsidian Director D1 (T8)](ports-32.md#node-314) | `MiniMaxH3DirectorProjectT8` | 2 / 0 | `STRING` · `INT` |

<a name="group-52"></a>

### T8/MiniMax H3/Studio/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Creator Artifact Quarantine / 候选文件可恢复隔离 (Advanced EXP/T8)](ports-32.md#node-315) | `MiniMaxH3CreatorArtifactQuarantineT8Advanced` | 7 / 0 | `H3_T8_CREATOR_QUARANTINE_MANIFEST` · `STRING` · `INT` |
| [MiniMax H3 Creator Artifact Retention Plan / 候选保留与拟删除清单 (Advanced/T8)](ports-32.md#node-316) | `MiniMaxH3CreatorRetentionPlanT8Advanced` | 2 / 1 | `H3_T8_CREATOR_RETENTION_PLAN` · `STRING` |
| [MiniMax H3 Creator Resume Plan / 下一候选与继续位置 (Advanced/T8)](ports-32.md#node-317) | `MiniMaxH3CreatorResumePlanT8Advanced` | 1 / 1 | `H3_T8_CREATOR_RESUME_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Creator Run Receipt / 候选运行回执 (Advanced/T8)](ports-32.md#node-318) | `MiniMaxH3CreatorRunReceiptT8Advanced` | 9 / 1 | `H3_T8_CREATOR_RUN_LEDGER` · `STRING` |
| [MiniMax H3 Creator Segment Cache / 创作分段语义缓存计划 (Advanced EXP/T8)](ports-32.md#node-319) | `MiniMaxH3CreatorSegmentCacheT8Advanced` | 8 / 0 | `H3_T8_CREATOR_SEGMENT_CACHE_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Creator Shot Override / 可编辑镜头卡 (Advanced/T8)](ports-32.md#node-320) | `MiniMaxH3CreatorShotOverrideT8Advanced` | 12 / 1 | `H3_T8_CREATOR_EDIT_PLAN` · `STRING` |
| [MiniMax H3 Creator Synchronized A/B / 同步候选对比 (Advanced/T8)](ports-33.md#node-321) | `MiniMaxH3CreatorSynchronizedCompareT8Advanced` | 9 / 0 | `IMAGE` · `STRING` · `INT` |
| [MiniMax H3 Creator Workspace / 创作运行窗口 (Advanced/T8)](ports-33.md#node-322) | `MiniMaxH3CreatorWorkspaceT8Advanced` | 5 / 1 | `H3_T8_CREATOR_WORKSPACE` · `STRING` |
| [MiniMax H3 Creator Workspace Shot Select / 工作区镜头选择 (Advanced/T8)](ports-33.md#node-323) | `MiniMaxH3CreatorWorkspaceShotSelectT8Advanced` | 3 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` |
| [MiniMax H3 Creator × Long Video Background Start / 创作工作区后台绑定 (Advanced/T8)](ports-33.md#node-324) | `MiniMaxH3CreatorBackgroundStartT8Advanced` | 6 / 0 | `H3_T8_CREATOR_WORKSPACE` · `STRING` · `BOOLEAN` |
| [MiniMax H3 Creator × Long Video Run Select / 按后台进度选择镜头 (Advanced/T8)](ports-33.md#node-325) | `MiniMaxH3CreatorBackgroundRunSelectT8Advanced` | 3 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` … |
| [MiniMax H3 Reel Delivery Compose / 成片合成 (Advanced)](ports-33.md#node-326) | `MiniMaxH3ReelDeliveryComposeT8Advanced` | 5 / 0 | `STRING` |
| [MiniMax H3 Reel Delivery Plan / 成片交付计划 (Advanced)](ports-33.md#node-327) | `MiniMaxH3ReelDeliveryPlanT8Advanced` | 5 / 1 | `H3_T8_REEL_DELIVERY_PLAN` · `INT` · `FLOAT` … |
| [MiniMax H3 Repair Segment Select / 重做段选择 (Advanced)](ports-33.md#node-328) | `MiniMaxH3RepairSegmentSelectT8Advanced` | 2 / 0 | `STRING` · `INT` |
| [MiniMax H3 Selective Repair Accept / 修复接受 (Advanced)](ports-33.md#node-329) | `MiniMaxH3SelectiveRepairAcceptT8Advanced` | 3 / 0 | `STRING` · `BOOLEAN` |
| [MiniMax H3 Selective Repair Bind / 修复绑定 (Advanced)](ports-33.md#node-330) | `MiniMaxH3SelectiveRepairBindT8Advanced` | 3 / 0 | `H3_T8_REPAIR_EXECUTION` · `STRING` · `INT` … |
| [MiniMax H3 Selective Repair Compose / 修复合成 (Advanced)](ports-34.md#node-331) | `MiniMaxH3SelectiveRepairComposeT8Advanced` | 8 / 0 | `STRING` |
| [MiniMax H3 Selective Repair Stage / 修复暂存 (Advanced)](ports-34.md#node-332) | `MiniMaxH3SelectiveRepairStageT8Advanced` | 2 / 0 | `H3_T8_REPAIR_STAGED` · `STRING` |
| [MiniMax H3 Selective Segment Repair / 选择性分段重做 (Advanced)](ports-34.md#node-333) | `MiniMaxH3SelectiveSegmentRepairT8Advanced` | 10 / 0 | `H3_T8_REPAIR_PLAN` · `STRING` |
| [MiniMax H3 Sound Canvas / 声音画布 (Advanced)](ports-34.md#node-334) | `MiniMaxH3SoundCanvasT8Advanced` | 4 / 0 | `H3_T8_SOUND_CANVAS` · `STRING` |
| [MiniMax H3 Studio Shot Select / 镜头选择 (Advanced)](ports-34.md#node-335) | `MiniMaxH3StudioShotSelectT8Advanced` | 2 / 0 | `H3_T8_PROMPT_PACKET` · `STRING` · `INT` |
| [MiniMax H3 Studio Timeline / 创作时间轴 (Advanced)](ports-34.md#node-336) | `MiniMaxH3StudioTimelineT8Advanced` | 9 / 2 | `H3_T8_STUDIO_TIMELINE` · `STRING` |
| [MiniMax H3 Unified Cast / 统一角色表 (Advanced)](ports-34.md#node-337) | `MiniMaxH3UnifiedCastT8Advanced` | 2 / 0 | `H3_T8_UNIFIED_CAST` · `STRING` |
| [T8 Context IR Prompt Compiler / IR提示词编译 (Advanced)](ports-34.md#node-338) | `MiniMaxH3ContextIRPromptCompilerT8Advanced` | 6 / 5 | `H3_T8_PROMPT_PACKET` · `STRING` |
| [T8 Context IR Provider / 参考语义理解 (Advanced)](ports-34.md#node-339) | `MiniMaxH3ContextIRProviderT8Advanced` | 12 / 3 | `H3_T8_CONTEXT_IR` · `STRING` |
| [T8 Video Prompt Compiler / 多后端提示词编译 (Advanced)](ports-34.md#node-340) | `MiniMaxH3PromptCompilerT8Advanced` | 5 / 6 | `H3_T8_PROMPT_PACKET` · `STRING` |

<a name="group-53"></a>

### T8/MiniMax H3/System/Experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 ClipProj Compatibility Audit / 小编码器投影审计 (Advanced/T8)](ports-35.md#node-341) | `MiniMaxH3ClipProjCompatibilityAuditT8Advanced` | 9 / 0 | `CLIP` · `BOOLEAN` · `STRING` … |
| [MiniMax H3 Sol-Attn Compatibility Audit / 外部补丁所有权审计 (Advanced/T8)](ports-35.md#node-342) | `MiniMaxH3SolAttnCompatibilityAuditT8Advanced` | 5 / 0 | `MODEL` · `BOOLEAN` · `STRING` … |

<a name="group-54"></a>

### T8/MiniMax H3/Upscale/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Chunked Two-Pass Global Noise Plan (v2 Advanced EXP/T8)](ports-35.md#node-343) | `MiniMaxH3ChunkedTwoPassGlobalNoisePlanT8Advanced` | 16 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |
| [MiniMax H3 Chunked Two-Pass Plan (Advanced EXP/T8)](ports-35.md#node-344) | `MiniMaxH3ChunkedTwoPassPlanT8Advanced` | 15 / 8 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` · `INT` |
| [MiniMax H3 Chunked Two-Pass Upscale (Advanced EXP/T8)](ports-35.md#node-345) | `MiniMaxH3ChunkedTwoPassUpscaleT8Advanced` | 8 / 1 | `LATENT` · `STRING` |
| [MiniMax H3 Complete First Pass + Low-Sigma Refine Plan (v3 Advanced EXP/T8)](ports-35.md#node-346) | `MiniMaxH3ChunkedTwoPassLowSigmaPlanT8Advanced` | 17 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |
| [MiniMax H3 Mask-Preserving Low-Sigma Refine Plan (v4 Advanced EXP/T8)](ports-35.md#node-347) | `MiniMaxH3ChunkedTwoPassMaskedLowSigmaPlanT8Advanced` | 18 / 0 | `T8_H3_CHUNKED_TWO_PASS_PLAN` · `STRING` |

<a name="group-55"></a>

### T8/MiniMax H3/VAE

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 HyperVAE 2× 加载 (T8 EXP)](ports-35.md#node-348) | `MiniMaxH3HyperVAE2xLoaderEXPT8` | 2 / 0 | `VAE` · `STRING` |

<a name="group-56"></a>

### T8/MiniMax H3/VAE/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Tiled VAE Coordinate Audit (T8 Advanced EXP)](ports-35.md#node-349) | `MiniMaxH3GlobalCoordinateTiledVAET8Advanced` | 2 / 0 | `VAE` · `STRING` |

<a name="group-57"></a>

### T8/MiniMax H3/Video Outpaint EXP

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [H3 Video Outpaint · Compose (EXP)](ports-35.md#node-350) | `MiniMaxH3VideoOutpaintComposeT8` | 4 / 2 | `VIDEO` · `STRING` |
| [H3 Video Outpaint · Plan (EXP)](ports-36.md#node-351) | `MiniMaxH3VideoOutpaintPlanT8` | 11 / 0 | `T8_H3_OUTPAINT_PLAN` · `STRING` |
| [H3 Video Outpaint · Prepare (EXP)](ports-36.md#node-352) | `MiniMaxH3VideoOutpaintPrepareT8` | 9 / 1 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · Serial Sample (EXP)](ports-36.md#node-353) | `MiniMaxH3VideoOutpaintSampleT8` | 5 / 1 | `T8_H3_OUTPAINT_SAMPLED` · `STRING` |
| [H3 Video Outpaint · 保存所选扩画 (EXP)](ports-36.md#node-354) | `MiniMaxH3VideoOutpaintComposeCandidateT8` | 3 / 0 | `VIDEO` · `STRING` |
| [H3 Video Outpaint · 准备区域引导缓存 (EXP)](ports-36.md#node-355) | `MiniMaxH3VideoOutpaintPrepareGuidedT8` | 10 / 1 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 区域引导模型 (EXP)](ports-36.md#node-356) | `MiniMaxH3VideoOutpaintRegionalModelT8` | 3 / 0 | `MODEL` · `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 区域提示/人物保护计划 (EXP)](ports-36.md#node-357) | `MiniMaxH3VideoOutpaintGuidanceT8` | 3 / 0 | `T8_H3_OUTPAINT_GUIDANCE` · `STRING` |
| [H3 Video Outpaint · 恢复已确认候选 (EXP)](ports-36.md#node-358) | `MiniMaxH3VideoOutpaintLoadSelectionT8` | 3 / 0 | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 扩画范围预览 (EXP)](ports-36.md#node-359) | `MiniMaxH3VideoOutpaintGeometryPreviewT8` | 3 / 0 | `T8_H3_OUTPAINT_PLAN` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 接续所选候选 (EXP)](ports-36.md#node-360) | `MiniMaxH3VideoOutpaintContinueCandidateT8` | 2 / 0 | `T8_H3_OUTPAINT_SELECTED_SAMPLED` · `STRING` |
| [H3 Video Outpaint · 模型组合审计 (EXP)](ports-37.md#node-361) | `MiniMaxH3VideoOutpaintCompatibilityAuditT8` | 1 / 0 | `MODEL` · `BOOLEAN` · `STRING` |
| [H3 Video Outpaint · 生成首帧候选 (EXP)](ports-37.md#node-362) | `MiniMaxH3VideoOutpaintCandidateT8` | 8 / 2 | `T8_H3_OUTPAINT_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 确认所连候选 (EXP)](ports-37.md#node-363) | `MiniMaxH3VideoOutpaintSelectCandidateT8` | 2 / 0 | `T8_H3_OUTPAINT_SELECTED_CANDIDATE` · `STRING` |
| [H3 Video Outpaint · 读取已准备缓存 (EXP)](ports-37.md#node-364) | `MiniMaxH3VideoOutpaintLoadPreparedT8` | 2 / 0 | `T8_H3_OUTPAINT_PREPARED` · `STRING` |
| [H3 Video Outpaint · 读取已存候选 (EXP)](ports-37.md#node-365) | `MiniMaxH3VideoOutpaintLoadCandidateT8` | 3 / 0 | `T8_H3_OUTPAINT_CANDIDATE` · `IMAGE` · `STRING` |
| [H3 Video Outpaint · 读取已完成选择 (EXP)](ports-37.md#node-366) | `MiniMaxH3VideoOutpaintLoadCompletedSelectionT8` | 3 / 0 | `T8_H3_OUTPAINT_SELECTED_SAMPLED` · `IMAGE` · `STRING` |

<a name="group-58"></a>

### T8/MiniMax H3/World

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3-World Action Timeline / 动作时间线 (T8)](ports-37.md#node-367) | `MiniMaxH3WorldActionTimelineT8Advanced` | 2 / 0 | `T8_H3_WORLD_ACTION_PLAN` · `STRING` |
| [MiniMax H3-World I2VA 832×480×124 (T8)](ports-37.md#node-368) | `MiniMaxH3WorldI2VAConditioningT8Advanced` | 6 / 0 | `CONDITIONING` · `LATENT` · `STRING` |
| [MiniMax H3-World Model Composer / 模型组合 (T8)](ports-37.md#node-369) | `MiniMaxH3WorldModelComposerT8Advanced` | 4 / 0 | `MODEL` · `STRING` |
| [MiniMax H3-World Safe Video Save / 安全视频保存 (T8)](ports-37.md#node-370) | `MiniMaxH3WorldSafeVideoSaveT8Advanced` | 4 / 0 | `VIDEO` · `STRING` |

<a name="group-59"></a>

### sol_attn

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Patch Sol-Attn (MiniMax)](ports-38.md#node-371) | `SolAttnMiniMax` | 13 / 1 | `MODEL` |
