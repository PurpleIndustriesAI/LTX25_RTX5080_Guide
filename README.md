# LTX 2.5 on Desktop RTX 5080

Independent MIT licensed **original guide** and reproducibility worksheet. The target is the desktop GeForce RTX 5080 with 16 GB GDDR7; host RAM and available storage are unverified. No model, software or workflow was installed, downloaded or run.

## Table of contents

* [Recommendation](#recommendation)
* [Memory and assets](docs/ASSETS.md)
* [Setup review](docs/SETUP_REVIEW.md)
* [Benchmark](docs/BENCHMARK.md)
* [License and security](docs/SECURITY_LICENSE.md)
* [Topic and tag index](docs/INDEX.md)
* [Wiki](docs/WIKI.md)
* [Mind map](docs/MIND_MAP.md)
* [Qwen guidance](docs/QWEN4.md)

## Recommendation

Begin with Unsloth's pinned distilled UD-Q2_K_XL GGUF (9.50 GB transformer file) as a **bounded experiment**, in a separate reviewed environment with CPU offload and sufficient measured memory. Advance to Q3 or Q4 only after a successful measured result. The GGUF transformer is not a standalone video model: it needs the matching conditioning encoder, video/audio decoders and two stage upsampler when that template calls for it. Official ComfyUI INT8 components are a separate documented path; its transformer alone is 21.5 GB, over the nominal 16 GB GPU. Do not conflate stored weight size with VRAM.

The reported social video performance was about 5 seconds of output in 28 seconds on an RTX 5090 (32 GB). That is a publisher claim, not a controlled benchmark or a 5080 observation. The MiniMax H3 comparison is not reproduced here. Do not extrapolate speed from capacity or CUDA cores.

Read [5080 memory and assets](docs/ASSETS.md), [supported backend routes](docs/SETUP_REVIEW.md), [benchmark worksheet](docs/BENCHMARK.md), [license and security](docs/SECURITY_LICENSE.md), [index](docs/INDEX.md), [wiki](docs/WIKI.md), [mind map](docs/MIND_MAP.md), [Qwen guidance](docs/QWEN4.md). Exact reference records in [assets](data/ASSET_REVIEW.json), [sources](data/SOURCES.json) and [software pins pending](data/SOFTWARE_REVIEW.json). Run `python3 tests/validate_review.py` to verify this metadata offline; it does not access a GPU, filesystem model directory, network or credentials.

Readiness is based on source review only. The local package versions, actual available VRAM/RAM/disk, accepted license and approved compatibility test remain pending. Original MIT license covers this guide and its validator only, not third party models, packages or assets.

Writing standard: [AI Prose](https://github.com/PurpleIndustriesAI/AI_Prose). Preserve exact model names, commands, official terms, uncertainty and source attribution.
