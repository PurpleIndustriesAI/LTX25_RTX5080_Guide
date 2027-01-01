# Reviewed setup routes (planning only)

## Table of contents

* [Common environment](#common-environment)
* [A. Unsloth Studio Video](#a-unsloth-studio-video)
* [B. Official ComfyUI](#b-official-comfyui)
* [C. GGUF ComfyUI alternative](#c-gguf-comfyui-alternative)

## Common environment

Desktop RTX 5080 is SM120. [CUDA 12.8 introduced SM120 compilation support](https://docs.nvidia.com/cuda/archive/12.8.2/cuda-features-archive/index.html). Select the framework wheel with Blackwell-compatible kernels from the [official PyTorch selector](https://pytorch.org/get-started/locally/), not just the CUDA number reported by the driver. [PyTorch 2.12 release notes](https://pytorch.org/blog/pytorch-2-12-release-blog/) recommend CUDA 13.0+ wheels for newer hardware and describe corresponding driver thresholds 580.65.06 Linux / 580.88 Windows for that release. Confirm the actual selected wheel/driver combination; these are not universal requirements for every newer build. Separate Unsloth and Comfy environments. Record exact package version, commit, wheel/container digest and SHA256; no environment here was resolved or installed.

## A. Unsloth Studio Video

[Unsloth requirements](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements) support native Windows and Linux/WSL, Python 3.11 to 3.13. For Blackwell consult [their guide](https://unsloth.ai/docs/blog/fine-tuning-llms-with-blackwell-rtx-50-series-and-unsloth) and [Windows guidance](https://unsloth.ai/docs/get-started/install/windows-installation). In an approved installed Studio, choose Video, LTX-2.5, a pinned distilled GGUF variant. The model card states Studio uses the GGUF transformer with auxiliary components from [Lightricks/LTX-2.5-Diffusers](https://huggingface.co/Lightricks/LTX-2.5-Diffusers). Those exact Diffusers revision/asset hashes and Studio version are currently unverified. Review the real asset requests, license and space first; no automatic full repo import. Confirm whether Studio can explicitly select the pinned immutable variant and supported offload policy. If it cannot, do not substitute main silently; use the other reviewed route. LLM QLoRA memory tables are irrelevant to this audiovisual model. No video fine tuning claim.

## B. Official ComfyUI

[Comfy requirements](https://docs.comfy.org/installation/system_requirements) describe isolated Python 3.12 to 3.14 and CUDA 13.0 PyTorch on NVIDIA. Windows portable currently embeds Python 3.13; native Windows Desktop and Linux Desktop/manual routes supported; Windows portable guide [here](https://docs.comfy.org/installation/comfyui_portable_windows). Review the official LTX-2.5 Text-to-Video template and asset list from [LTX docs](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/). Start with included template, batch one, shortest permitted clip, prompt enhancer disabled if supported and not selected, documented offload. Keep matching audio and video decoders and two stage upscaler. Official low-VRAM set is documented, not proof on 16 GB; do not try full BF16 resident load.

## C. GGUF ComfyUI alternative

Pinned Unsloth model card describes replacing the included template's Load Diffusion Model with Unet Loader (GGUF) from [city96/ComfyUI-GGUF](https://github.com/city96/ComfyUI-GGUF), using compatible LTX-2.5 build. GGUF selected file belongs in models/unet for that loader; official safetensor transformer belongs in models/diffusion_models. Keep original text conditioning, VAEs and upscaler from the verified matching template. A mixed INT8 encoder and Conv VAE is a distinct experiment, not documented and tested GGUF reference. Review exact custom node source and its imports/dependencies before any install; upstream license does not guarantee safety. Pin entire Comfy package, node and workflow commits; currently not established. Do not automatic installation missing nodes, run arbitrary install hooks, or use unreviewed third party workflows.

Official LTX source also offers standalone Python with BF16 checkpoints and CPU offload, plus NVFP4 prequant for Blackwell and ltx-kernels. It describes optional natten acceleration as Linux/CUDA-only, with different Windows decoding fallback. The standalone route is not the same as Comfy INT8 or GGUF; package pins and host memory are pending. Native Linux may offer kernel support that Windows lacks; WSL must verify actual GPU passthrough and host/guest RAM/device storage, no assumption. No WSL configuration change or system install performed.

Rollback: preserve existing working environment, models, workflows and package lock. Use a separate chosen healthy project directory for a single reviewed variant; do not overwrite, downgrade, delete existing data or change installed system packages. If any source, license, memory or compatibility witness is missing, record that specific gap and continue independent review.
