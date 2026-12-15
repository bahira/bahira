<div align="center">

<img src="assets/profile-banner.svg" alt="Romain Abdel-Aal - applied AI / systems engineering" width="100%">

# Romain Abdel-Aal

**CPU-side numerical infrastructure: lossless BF16 compression, exact pruning, SIMD kernels.**

[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/bahira/xeno/blob/main/LICENSE)
[![XENO](https://img.shields.io/badge/XENO-bahira%2Fxeno-0b7285?logo=github)](https://github.com/bahira/xeno)
[![XL](https://img.shields.io/badge/XL-bahira%2Fxeno--lang-3fb950?logo=github)](https://github.com/bahira/xeno-lang)
[![XENO-OS](https://img.shields.io/badge/XENO--OS-xeno--osfs-58a6ff?logo=github)](https://github.com/bahira/xeno-osfs)
[![PyPI xenocodec](https://img.shields.io/pypi/v/xenocodec.svg?label=xenocodec)](https://pypi.org/project/xenocodec/)
[![PyPI xl-lang](https://img.shields.io/pypi/v/xl-lang.svg?label=xl-lang)](https://pypi.org/project/xl-lang/)
[![npm spear-kernels](https://img.shields.io/npm/v/spear-kernels.svg?label=spear-kernels)](https://www.npmjs.com/package/spear-kernels)
[![PyPI spur-math](https://img.shields.io/pypi/v/spur-math.svg?label=spur-math)](https://pypi.org/project/spur-math/)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira)

C99 / Rust / TypeScript / Python &nbsp;·&nbsp; AVX2 today, NEON and GPU backends behind the same C ABI &nbsp;·&nbsp; no GPU required

</div>

---

I build the layer between a model and the metal: codecs that never change a number, pruning that never changes an answer, and kernels measured against the naive thing they replace. Every project below is installable, ships measured numbers, and documents where it loses - negative results stay in the repository.

## [XENO](https://github.com/bahira/xeno) - bit-exact lossless compression for BF16 weights

A lossless BF16 codec plus a compressed-domain compute toolkit (x86_64 `AVX2`/`AVX-512` + `ARM64 NEON`, 4-platform `cibuildwheel` CI). Not a quantization: payloads round-trip with `memcmp == 0`. The full Qwen4-35B-A3B checkpoint ships compressed at **66.32%** of its original size on Hugging Face ([model card](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)), with per-tensor SHA-256 verification. On top of the codec: exact XPv4 retrieval (`314×` RAM cut via `XPv4Mmap`), `XenoExactKVHead` (`0/8` argmax drift on real `Qwen2.5-0.5B`), clustered `VocabHorizon` (**`49.08%`** certified rows pruned on real `151,936×896` `Qwen2.5-0.5B` with `0` misses and `fallback=0/4`, honest `0.46×` vs 8-row dense AVX2), lossless `llama.cpp` sidecar (`66.68%`, PPL equal to `fp16`), and [`omarchy-xeno`](https://github.com/bahira/omarchy-xeno) desktop/container integration.

```bash
pip install xenocodec
```

## [XL (`xeno-lang`)](https://github.com/bahira/xeno-lang) - statically shaped AI compiler to C99 / SIMD / GPU

An AI-native language with reverse-mode autodiff, pure `u8 -> f32` LUT hoisting, AVX2/NEON `argmax` & guarded-call `top-k` passes, SPEAR fast-slots, and CUDA/WGSL emission. In Ubuntu GitHub Actions CI (`gcc 15.2`, `--trials 15`, run `#49662063428`), **75/77** kernels beat `gcc -O2` (**`5.69×`** geomean, **`1.61×`** at equal flags, **`5.90×`** native, `0` parity failures across 77 kernels), with `0.99999994` cosine similarity against PyTorch on `tiny1m`.

```bash
pip install xl-lang
```

## [XENO-OS & XVM (`xeno-osfs`)](https://github.com/bahira/xeno-osfs) - transparent lazy VFS & out-of-core tensor VM

Linux `LD_PRELOAD` (`PROT_NONE`/`SIGSEGV` + `FALLOC_FL_PUNCH_HOLE` FIFO memfd, `17/17` v2 + `25/25` lazy) and Win32 IAT compatibility VFS executing zero-copy `XL` bridges and `XVM`: runs a deleted `36 MiB` `.xeno` bank inside a `2 MiB` physical RAM window (`0` drift), achieves **`100.0%`** on `tiny_lm` (Linux `50.326 ms` `1.04×`, Windows `38.317 ms` `1.41×`), `ACT` **`3.28×–43.53×`**, and `asm v7` `5.9`/`6.3 GB/s` (run `#49662641739`).

## [SPEAR](https://github.com/bahira/superspear) - symbolic regression that exports kernels

A seeded genetic-programming engine that searches for closed-form expressions and exports them as WebAssembly, C99 and PyTorch. **111** benchmark tasks registered, **92** audited as kernels, with a Pareto ledger tracking accuracy against cost.

```bash
npm install spear-kernels
```

## [SpearVM](https://github.com/bahira/SpearVM) - SIMD math and NN kernels without a GPU

Vectorized transcendental kernels, tiled matmul, fused GELU layers and a small training loop, in Python and C. Faster than PyTorch on the MLP workloads I measured, slower on plain GEMM and on the transformer encoder I tested.

```bash
pip install spur-math
```

## How I work

- Benchmarks record the machine, the command and the date. Numbers that did not reproduce are labelled as historical.
- Negative results stay in the repository. If pruning loses on real weights, the README says so.
- Claims are either checked in CI or marked unverified.

## Papers & writing

A unified monograph on [Zenodo](https://doi.org/10.5281/zenodo.25125516), plus preprints on exact vector retrieval, statically shaped language compilation, integer inference and more, collected under [`docs/papers`](docs/papers) and on [my repositories](https://github.com/bahira?tab=repositories).

## Consulting

Available for SIMD kernels, CPU inference optimization, lossless compression and agentic-AI integration. Reach me through [GitHub issues](https://github.com/bahira/xeno/issues) or [Ko-fi](https://ko-fi.com/bahira).
