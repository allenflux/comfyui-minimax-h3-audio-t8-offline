# comfyui-minimax-h3-audio-T8 · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-37.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Patch Sol-Attn (MiniMax)](#node-371) | `SolAttnMiniMax` | 13 / 1 | `MODEL` |

<a name="node-371"></a>

### Patch Sol-Attn (MiniMax)

工作流标识 `SolAttnMiniMax`　·　菜单 `sol_attn`

```mermaid
flowchart LR
    N["Patch Sol-Attn (MiniMax)"]
    A["centroid_tail · BOOLEAN<br/>dense_blocks · STRING<br/>end_percent · FLOAT<br/>min_tokens · INT<br/>另有 9 项"] -->|必填| N
    B["tau_profile · STRING"] -->|可选| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `centroid_tail` | `BOOLEAN` | 布尔值 |
| 必填 | `dense_blocks` | `STRING` | 文本 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_tokens` | `INT` | 0 ～ 1048576 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `morton` | `BOOLEAN` | 布尔值 |
| 必填 | `morton_curve` | `COMBO` | 下拉选项 |
| 必填 | `reuse_qkv_memory` | `BOOLEAN` | 布尔值 |
| 必填 | `routed_cap_percent` | `INT` | 0 ～ 100 |
| 必填 | `sink_conditioning` | `COMBO` | 下拉选项 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tau` | `FLOAT` | 0.0 ～ 4.0 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 可选 | `tau_profile` | `STRING` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-37.md)
