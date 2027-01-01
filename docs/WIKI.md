# LTX 2.5 on a small Blackwell card

## Table of contents

* [Concept](#concept)
* [Routes](#routes)
* [Evidence](#evidence)

## Concept
22B class audiovisual diffusion transformer, projected Gemma4 conditioning encoder, separate video and audio VAEs, optional spatial upsampling and enhancement. Distilled and dev schedules differ. A file size is disk storage; GPU peak depends on loaded tensors, dequantization, activations, latency/attention, decode stage and offload. Host capacity not established.

## Routes
Unsloth Studio Video GGUF selects a transformer and obtains matching Diffusers auxiliary components. Comfy built-in template documents BF16 and official INT8 ConvRot components. GGUF external loader is separately reviewed; do not conflate mixed configurations. Standalone Python BF16/NVFP4 has different format support. No native execution measured.

## Evidence
Pinned Unsloth GGUF expected publisher SHA256 is a source pointer, not local bytes. Official gated model lists filenames and rounded size; full revision/hash pending owner-authorized access. 5090 reel claim is not 5080 measurement. Use actual recorded hardware/peak/wall time/playable output. Retain honest unknowns, preserve source and rollback.

Keywords: RTX 5080, LTX 2.5, Blackwell, audiovisual diffusion, quantization, GGUF, INT8 ConvRot, Unsloth Studio Video, ComfyUI, decoder, encoder, source review, offload, license.
