<div align="center">

<img src="assets/profile-banner.svg" alt="Romain Abdel-Aal - applied AI / systems engineering" width="100%">

# Romain Abdel-Aal

**CPU-side numerical infrastructure: lossless BF16 compression, exact pruning, SIMD kernels.**

[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/bahira/xeno/blob/main/LICENSE)
[![XENO](https://img.shields.io/badge/XENO-bahira%2Fxeno-0b7285?logo=github)](https://github.com/bahira/xeno)
[![PyPI xenocodec](https://img.shields.io/pypi/v/xenocodec.svg?label=xenocodec)](https://pypi.org/project/xenocodec/)
[![npm spear-kernels](https://img.shields.io/npm/v/spear-kernels.svg?label=spear-kernels)](https://www.npmjs.com/package/spear-kernels)
[![PyPI spur-math](https://img.shields.io/pypi/v/spur-math.svg?label=spur-math)](https://pypi.org/project/spur-math/)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira)

C99 / Rust / TypeScript / Python &nbsp;·&nbsp; AVX2 today, NEON and GPU backends behind the same C ABI &nbsp;·&nbsp; no GPU required

</div>

---

I build the layer between a model and the metal: codecs that never change a number, pruning that never changes an answer, and kernels measured against the naive thing they replace. Every project below is installable, ships measured numbers, and documents where it loses - negative results stay in the repository.

## [XENO](https://github.com/bahira/xeno) - bit-exact lossless compression for BF16 weights

A lossless BF16 codec plus a compressed-domain compute toolkit. Not a quantization: payloads round-trip with `memcmp == 0`. The full Qwen4-35B-A3B checkpoint ships compressed at **66.32%** of its original size on Hugging Face ([model card](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)), with per-tensor SHA-256 verification. On top of the codec: exact XPv4 retrieval, thermal-window attention, a certified LM-head, and out-of-core mmap decoding.

```bash
pip install xenocodec
```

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
