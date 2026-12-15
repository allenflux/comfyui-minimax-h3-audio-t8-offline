# MiniMax H3 Audio T8 · Node reference

[Node index](nodes.md) · [Previous](ports-37.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Patch Sol-Attn (MiniMax)](#node-371) | `SolAttnMiniMax` | 13 / 1 | `MODEL` |

<a name="node-371"></a>

### Patch Sol-Attn (MiniMax)

Workflow ID `SolAttnMiniMax` · Menu `sol_attn`

![Patch Sol-Attn (MiniMax) · wiring diagram](../docs-cn/art/node-371.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `centroid_tail` | `BOOLEAN` | Boolean |
| Required | `dense_blocks` | `STRING` | Text |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_tokens` | `INT` | 0 to 1048576 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `morton` | `BOOLEAN` | Boolean |
| Required | `morton_curve` | `COMBO` | Dropdown |
| Required | `reuse_qkv_memory` | `BOOLEAN` | Boolean |
| Required | `routed_cap_percent` | `INT` | 0 to 100 |
| Required | `sink_conditioning` | `COMBO` | Dropdown |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `tau` | `FLOAT` | 0.0 to 4.0 |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Optional | `tau_profile` | `STRING` | Connected input |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-37.md)
