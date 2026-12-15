# MiniMax H3 Audio T8

[简体中文](README.md) · English

## About

Sample MiniMax H3 video and audio together, estimate decoding memory, and split the result into frames and sound.

**Features**

- Combine and separate audio and video latents
- Set a cap on estimated output size and a minimum memory reserve for decoding
- Tune spatial tile size, overlap, and temporal span for decoding

<a name="catalog"></a>

[Browse all 371 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Combine and decode audio and video latents</summary>

1. Prepare audio and video latents.
2. Combine them into one latent.
3. Estimate memory before decoding.
4. Retrieve frames and audio separately.

Nodes · [MiniMax H3 AV Latent Builder (T8 Advanced)](docs-en/ports-08.md#node-78) · [MiniMax H3 AV Decode Safety / 音视频安全解码 (T8 Advanced)](docs-en/ports-05.md#node-41) · [MiniMax H3 AV Decode (T8)](docs-en/ports-02.md#node-17)

![Combine and decode audio and video latents (Chinese diagram)](docs-cn/art/workflow.svg)

![MiniMax H3 AV Latent Builder (T8 Advanced) wiring diagram](docs-cn/art/node-078.svg)

</details>

<details>
<summary>Trim a clip by duration</summary>

Trim the first `0.125` seconds from a five-frame sequence at `24 fps`.

Example node · [MiniMax H3 Output Trim (T8)](docs-en/ports-02.md#node-20)

![Trim a clip by duration](docs-cn/art/node-020.svg)

</details>

## ComfyUI workflow

[Trim a clip by duration · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/064-h3-trim.json)

The preview should measure `64 × 64` pixels.

[Generate a rainy rooftop scene with synchronized sound · JSON](examples/workflows/01-basic-generation/2026-08-06_H3_Turbo_Stable_4V4A.json) · [Generate a singing performance with the original audio · JSON](examples/workflows/02-audio-control/2026-08-06_H3_Audio_Lock_Source_Stable_4V4A.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-minimax-h3-audio-t8-offline@1.86.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `MiniMax H3 AV Decode (T8)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
