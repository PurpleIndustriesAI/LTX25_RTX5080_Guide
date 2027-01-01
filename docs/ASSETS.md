# 16 GB desktop capacity and exact file selection

Source review date: 2026-12-26. NVIDIA describes desktop [RTX 5080](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/) as 16 GB GDDR7, Blackwell CC 12.0 and 10,752 CUDA cores; desktop [RTX 5090](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/) is 32 GB. Actual available GPU memory may be lower. No local RAM or disk claim. The LTX-2.5 22B class audiovisual diffusion transformer is different from an LLM. A transformer can be quantized but the projected Gemma encoder, separate decoders and activations remain.

## Table of contents

* [Pinned Unsloth transformer experiment](#pinned-unsloth-transformer-experiment)
* [Official Lightricks ComfyUI low-memory set](#official-lightricks-comfyui-low-memory-set)
* [Distinguish GGUF reference from mixed experiment](#distinguish-gguf-reference-from-mixed-experiment)

## Pinned Unsloth transformer experiment

Metadata from [pinned file directory](https://huggingface.co/unsloth/LTX-2.5-GGUF/tree/ac3c540c6025903784336e99b2dc179385c4c3b7/distilled) and individual publisher pointer pages, not downloaded bytes. Distilled branch, not dev. Publisher describes an 8+3 two-stage recipe with CFG 1; dev uses a 30-step recipe and CFG 3; don't mix. Select **one** candidate.

| Variant | File size GB | 5080 approach |
|---|---:|---|
| UD-Q2_K_XL | 9.50 | First constrained experiment; smallest selected dynamic variant; offload required for full system. |
| UD-Q3_K_XL | 12.00 | Second experiment only after Q2 completes with measured headroom. |
| UD-Q4_K_XL | 14.00 | Publisher's general recommendation; too close to 16GB for guaranteed working memory. Use only after measured spare capacity. |

Exact filenames and expected SHA256s are in data/ASSET_REVIEW.json. These are publisher Xet pointer SHA256 fields, not hashes independently computed from downloaded weights. The pinned commit notes that auxiliary files were copied from upstream revision prefix 49b093a39c; do not treat it as a complete verified current upstream pin. GGUF derivatives carry the LTX-2.x license.

## Official Lightricks ComfyUI low-memory set

[Public file listings](https://huggingface.co/Lightricks/LTX-2.5/tree/main) expose names and rounded decimal file sizes. Official model is gated; pointer hashes and exact current full revision remain pending authorized owner access. The [official Comfy guide](https://docs.ltx.io/open-source-model/integration-tools/comfy-ui/) states 32 GB+ VRAM and 100 GB+ free disk as its starting prerequisites, and documents a lower-VRAM set. This does not guarantee a 16 GB run.

| File (under models) | Role | GB |
|---|---|---:|
| diffusion_models/ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors | Comfy-only distilled transformer | 21.5 |
| text_encoders/gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors | Comfy-only projected encoder | 15.4 |
| vae/ltx-2.5-video-vae-conv-bf16.safetensors | lighter video decoder | 1.45 |
| vae/ltx-2.5-audio-vae-bf16.safetensors | separate audio decoder | 0.365 |
| latent_upscale_models/ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors | two-stage spatial upsampler | 0.996 |

Rounded total 39.711 GB on disk; excludes cache, duplicate files, outputs, environments and optional 10.3 GB Gemma E2B prompt enhancer from Comfy-Org/gemma-4. The template can turn Prompt Enhance off. The single-stage First Frame/Last Frame template does not need the spatial upsampler; do not remove needed nodes from another workflow. Audio-video templates need both decoders. INT8 Comfy weights do not load through the ordinary LTX Python pipeline. Official NVFP4 distilled 18.7 GB is another Blackwell-capable model card option, but itself exceeds 16 GB and is not selected here.

## Distinguish GGUF reference from mixed experiment

The pinned Unsloth documentation describes GGUF DiT with matching BF16 encoder (26.3 GB), BF16 diffusion video VAE (1.47 GB), audio VAE and upsampler. Reference rounded Q2 total is 38.631 GB, Q3 41.131 GB, Q4 43.131 GB, before disk/cache overhead. The alternative Q2 + official INT8 encoder + lighter Conv decoder totals 27.711 GB of files, but **that combination is unverified**; it combines separately documented paths and must not be presented as loaded or compatible. Do not silently replace the encoder with a generic Gemma or mismatched LTX 2.3 artifact.

For scale, full BF16 reference components total about 71.131 decimal GB (close to 66 GiB described by LTX source). Disk sums are planning arithmetic, not simultaneous VRAM, RAM, minimum free disk, speed or successful inference. Dequantization buffers, latent tensors, attention, encoder, decoding, GPU framebuffer and transfer staging all matter. On-the-fly casting or CPU offload may shift load to host RAM. A hypothetical 64 GB host RAM is not confirmed and does not guarantee a run: measure actual available/free committed memory, offload peaks and disk health. Stop on OOM, paging saturation, device or storage errors rather than disabling protections. Respect source file size, cache duplication and actual free capacity; no downloads on unhealthy/near-full storage.
