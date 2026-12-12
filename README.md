# Romain Abdel-Aal (`@bahira`)

**First-Principles Systems & AI Infrastructure Architect** — Zero-Materialization Compressed Compute, Certified Dual-Bound Vector Retrieval & Deterministic Integer Inference.

[![Unified Paper DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516) [![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira) [![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97-ichibanm-yellow)](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO) [![PyPI](https://img.shields.io/pypi/v/omega-inference)](https://pypi.org/project/omega-inference/)

---

## Flagship Repositories, Live Showcases & Permanent Zenodo DOIs

| Project | Domain & Verified Silicon Highlights | Live Showcase | Permanent DOI |
| :--- | :--- | :--- | :--- |
| **[`Unified Monograph`](https://doi.org/10.5281/zenodo.25125516)** | **XENO × XPv4 × GROUNDED-SPEAR (Preprint)** — Unified theory & silicon audit (`x86_64` AVX2 & Tesla T4, `ASan/UBSan` `RC=0`) | [Zenodo PDF](https://zenodo.org/records/25125516) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516) |
| **[`xeno-2765`](https://github.com/bahira/xeno-2765)** | **XENO × SuperSpear (`v0.9.1`)** — Bit-exact lossless BF16 compression (`66.40%` storage, `72.54%` RAM on Qwen2.5-0.5B `290/290` `memcmp == 0`), C99/AVX2/CUDA T4 fused GEMV (`320 GB/s` equiv.) | [GitHub Pages](https://bahira.github.io/xeno-2765/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120890.svg)](https://doi.org/10.5281/zenodo.25120890) |
| **[`xpv4-quantum-d128`](https://github.com/bahira/xpv4-quantum-d128)** | **XPv4 $D=128$** — Certified dual-bound page/chunk pruning (`0.011%` chunks opened, `2.4 ms` / `121x` vs FP32) & `O(NQ)` exact closed-form solver (`0.018 ms`) | [GitHub Pages](https://bahira.github.io/xpv4-quantum-d128/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120896.svg)](https://doi.org/10.5281/zenodo.25120896) |
| **[`xeno-lang`](https://github.com/bahira/xeno-lang)** | **XL (`v0.1`)** — Statically shaped AI-native language compiling to C99/AVX2/NEON (`73/73` parity-verified kernels, `5.75x` geomean vs `C -O2`) | [GitHub Pages](https://bahira.github.io/xeno-lang/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25120894.svg)](https://doi.org/10.5281/zenodo.25120894) |
| **[`omega-inference`](https://github.com/bahira/omega-inference)** | **Certified Integer Inference (`v0.1.0`)** — Exact integer decision certificates over incomplete input boxes, bounded expert skipping & exact categorical envelope sampling | [PyPI Package](https://pypi.org/project/omega-inference/) | [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25119792.svg)](https://doi.org/10.5281/zenodo.25119792) |
| **[`xeno-audit-cli`](https://github.com/bahira/xeno-audit-cli)** | **Zero-Token Telemetry & Readiness CLI (`v0.2.0`)** — XENO-v7 compression estimator, OmniBridge JSON auditor & `gh` CLI collector | [Interactive Calculator](https://bahira.github.io/xeno-audit-cli/) | — |
| **[`xnt-gpu`](https://github.com/bahira/xnt-gpu)** | **GPU Compressed Tensor Kernels** — Bit-exact `.safetensors.xnt` verification & Tesla T4 execution benchmarks | [Repository](https://github.com/bahira/xnt-gpu) | — |

---\n
## Core Engineering Principles

- **Zero-Materialization (`Compress-Once, Decode-at-Compute`):** Decompressing in registers avoids DRAM bandwidth bottlenecks and L3 RFO cache invalidations.
- **Associative Determinism (`1T == 8T`):** Integer bucketed accumulation (`Kulisch` / `Freivalds` over $\mathbb{F}_{2^{61}-1}$) eliminates multi-thread floating-point drift.
- **Transparent Negative Controls:** Every benchmark documents both verified gains and exact failure boundaries (flat attention, isotropic noise, L3 vs. DRAM crossovers).

---\n
## Enterprise Consulting & Custom Kernels

Available for custom **C99 / AVX2 / AVX-512 / Triton GPU kernels**, **long-context KV-cache optimization**, and **deterministic AI inference pipelines**.

- Reach out via [GitHub Issues](https://github.com/bahira/xeno-2765/issues) or support open-source R&D on [Ko-fi](https://ko-fi.com/bahira).
