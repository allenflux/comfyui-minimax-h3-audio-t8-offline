# comfyui-minimax-h3-audio-t8-offline 1.86.4

使用 --no-deps 安装。包不会自动安装第三方依赖。

音频重采样、变速、变调与滤波使用包内 PyTorch 算子，来源及许可证见 _audio_ops.py 和 LICENSE-torchaudio。长音频的 IIR 滤波可能较慢。模型、视频后端和可选加速器仍需单独准备。

请按 pyproject.toml 和 requirements.txt（如有）核对镜像中的依赖版本。运行环境应与本机 Python、PyTorch、CUDA 兼容。缺少模型或运行库时应先补齐离线镜像，再重新运行相应工作流。
