# Romain Abdel-Aal (`bahira`)

**Systems Architect & Researcher — Compressed Compute, Certified Geometric Retrieval & Deterministic AI Kernels**

[![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira) [![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-ichibanm-yellow)](https://huggingface.co/ichibanm) [![PyPI](https://img.shields.io/pypi/v/omega-inference)](https://pypi.org/project/omega-inference/) [![Unified Paper DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25122397.svg)](https://doi.org/10.5281/zenodo.25122397)

Building zero-materialization C99/AVX2/CUDA runtimes, certified geometric pruning engines, and deterministic integer verification primitives audited bit-exact (`memcmp == 0`, `ASan/UBSan` clean) with full negative controls published.

---\n## Flagship Publications, Repositories & Zenodo DOIs

| Artifact / Repository | Domain & Verified Silicon Highlights | Live Showcase | Zenodo DOI |
| :--- | :--- | :--- | :--- |
| **Unified Monograph (`PDF`)** | *XENO × XPv4 × GROUNDED-SPEAR*: Bit-exact compressed compute, isometric dual bounds, symplectic Lie operators & self-falsifying Triton JIT | [Zenodo Open Access](https://zenodo.org/records/25122397) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25122397.svg)](https://doi.org/10.5281/zenodo.25122397) |
| **[`xeno-2765`](https://github.com/bahira/xeno-2765)** | Bit-exact lossless BF16 codec (`66.40%` storage / `72.54%` RAM on Qwen2.5-0.5B `290/290` tensors), fused GEMV & CUDA T4 kernels (`320 GB/s` equiv.) | [GitHub Pages](https://bahira.github.io/xeno-2765/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120890.svg)](https://doi.org/10.5281/zenodo.25120890) |
| **[`xpv4-quantum-d128`](https://github.com/bahira/xpv4-quantum-d128)** | Certified dual-bound (`AABB ∩ Ball`) 20-qubit hypercube pruning (`0.011%` chunks opened, `121x` vs FP32) & `O(NQ)` closed-form solver (`0.018 ms`) | [GitHub Pages](https://bahira.github.io/xpv4-quantum-d128/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120896.svg)](https://doi.org/10.5281/zenodo.25120896) |
| **[`xeno-lang`](https://github.com/bahira/xeno-lang)** | Statically shaped AI-native language compiling to C99/AVX2/NEON (`73` kernels, `0` parity failures, `5.75x` geomean vs `C -O2`) | [GitHub Pages](https://bahira.github.io/xeno-lang/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120894.svg)](https://doi.org/10.5281/zenodo.25120894) |
| **[`omega-inference`](https://github.com/bahira/omega-inference)** | Pure-integer decision certificates, bounded ensemble early stopping & adaptive categorical sampling (`PyPI: omega-inference`) | [PyPI Package](https://pypi.org/project/omega-inference/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25119792.svg)](https://doi.org/10.5281/zenodo.25119792) |
| **[`xeno-audit-cli`](https://github.com/bahira/xeno-audit-cli)** | Standalone XENO-v7 compression estimator, OmniBridge telemetry summarizer & zero-token `gh` CLI collector | [GitHub Pages](https://bahira.github.io/xeno-audit-cli/) | — |

---\n## Core Research Pillars

- **Zero-Materialization Compressed Compute (`XENO`):** Routing compressed BF16/INT4 tensors directly into SIMD/GPU registers (`Decode-at-Compute`) with associative 64-bit exponent-bucketed reductions (`1T == 8T`, Kulisch `0.000e+00`) and `100%` GPR `tANS-11` (`6.86 GiB/s`).\n- **Certified Dual-Bound Geometric Retrieval (`XPv4 / HYPERION-X`):** Outward-rounded `AABB ∩ Centered-L2-Ball` Super-Pages (`1.25 MiB` L3-resident) achieving `25–35 µs` exact retrieval at `1M` tokens (`1,028x` vs FP32) and exact partition function contraction up to `2^320` states.\n- **Open Weights & Artifacts:** [Qwen4-35B-A3B-XENO (33 shards)](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO) on Hugging Face.\n\n---\n## Enterprise Consulting & Collaboration

Available for custom C99 / AVX2 / NEON / Triton kernel engineering, long-context KV-cache optimization, and deterministic inference verification.\n- Open an issue on any repository or support open-source R&D via [Ko-fi](https://ko-fi.com/bahira).
