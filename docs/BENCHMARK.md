# Reproducible local benchmark worksheet

No measurements have been performed. The reported 5090 clip (about five seconds in 28 seconds) and MiniMax H3 comparison are publisher claims, not local 5080 results. Do not compare unlike modality, resolution, sampling method, frame count, conditioning or output quality.

## Table of contents

* [Staged candidate plan](#staged-candidate-plan)

## Staged candidate plan

| Stage | Scope | Candidate settings |
|---|---|---|
| 0 | Review without model execution | Exact GPU and available VRAM, RAM/commit, healthy disk free space, driver, Python/PyTorch CUDA build, GPU architecture support, accepted model terms, pinned asset hashes, package and workflow identities. |
| 1 | Small text to video | Distilled UD-Q2_K_XL reference path, batch 1, fixed nonsensitive generated prompt and seed, 512×320 final, 33 frames at 24fps, two stage template if compatible, same approved offload policy. Verify actual template minimum/resolution and both stage dimensions before running. |
| 2 | Longer low resolution | If stage 1 verified output and telemetry safe, 768×448 final, 65 frames at 24fps. |
| 3 | Comparable five second target | If prior stage safe, 1280×704 final, 121 frames at 24fps, two stage 8+3 steps and CFG1 as described by Unsloth. Output duration about 5.04 seconds at 24fps; exact media timing from output metadata. |
| 4 | Quality variant | Compare Q3 then Q4 individually only when earlier candidate verified stable memory headroom. Repeat identical stage/settings/seed and offload, no simultaneous jobs. |

Sizes above are candidate final dimensions divisible by 32 (also divisible by 64 for convenient two stage halves). Model card frame constraints are frames mod 8 = 1. This does not establish actual support at every size or 16GB run. Do not force a workflow with incompatible dimensions or load unsupported precision. Use same original benign prompt (e.g. a paper kite drifting above a grassy hill, ambient wind only) and seed 42, no sensitive source content. Disable optional enhancement only if the template allows; record that choice. No music or protected media required.

Complete [benchmark template](../data/BENCHMARK_TEMPLATE.json) separately per attempt: hardware, OS, driver/torch/CUDA architecture, actual free memory/storage, package/workflow/model immutable identities and expected/actual hashes, configuration, cold/warm mode, seed, stage resolution/fps/frames, load/encode/denoise/decode/output timings, total wall time, peak GPU/RAM/commit, output file metadata and hash, actual success/failure, observational quality. Record missing metrics as null, no fabricated throughput. A successful run must yield a playable complete audiovisual file and verify frame/fps/duration/audio presence, visual consistency and prompt adherence; do not call a sample video a passing local benchmark. Cold and warm separated, repeated attempts with no background contention. Stop on OOM, instability, paging/storage pressure, errors or missing evidence; keep partial receipts separate. Report failure honestly, never automatic replay unknown results.
