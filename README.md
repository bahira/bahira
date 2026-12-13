# Romain Abdel-Aal (@bahira)

**AI systems & infrastructure engineer** — lossless model-weight compression, exact retrieval, deterministic inference, compiler and kernel research.

[![Unified research note](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516) [![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira) [![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97-ichibanm-yellow)](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)

## Selected projects

Figures are repository-reported measurements, not independent third-party evaluations. Each result is scoped to the workload and hardware described in its report.

| Project | What it does | Evidence and important boundary |
|---|---|---|
| **[XENO](https://github.com/bahira/xeno-2765)** | Lossless BF16 checkpoint compression and compressed-domain compute. | Qwen2.5-0.5B: 66.40% of unique BF16 tensor storage, with 290/290 tensors round-trip verified. The CPU compressed XenoInfLinear path uses 71.71% of dense weight RAM but runs at 0.24–0.58× PyTorch F.linear on the measured host. The separate llama.cpp comparison explicitly says the native GGML_TYPE_XENO backend is not implemented; its BF16 runtime hook is not upstream llama.cpp support. [DOI](https://doi.org/10.5281/zenodo.25120889) |
| **[XPv4 Exact VecDB](https://github.com/bahira/xpv4-exact-vecdb)** | Zero-build branch-and-bound vector search with AABB/ball upper bounds and exact FP32 reranking. | 1,048,576 vectors, D=64, 60 planted targets: reported 100% Top-K recall and 18.4–107.9× over brute force on one 2-core machine. Synthetic workload; speed depends on data separability and can fall below brute force on isotropic data. |
| **[XL / Xeno-Lang](https://github.com/bahira/xeno-lang)** | Statically shaped AI-oriented language compiling to C. | 73 benchmark kernels and 73/73 parity checks in the published run. The reported geometric mean is 2.48× against C with equal compiler flags (5.75× against C -O2); the run reports 57% median spread on a loaded 4-logical-CPU machine. The benchmark methodology audit lists parity/build-flag and workload issues that must be closed before making broad speed claims. [DOI](https://doi.org/10.5281/zenodo.25120894) |
| **[Omega-Inference](https://github.com/bahira/omega-inference)** | Exact integer decision certificates, adaptive feature acquisition and bounded categorical sampling. | Pure-Python reference with arbitrary-precision integer fallback, verifier and passing Linux/Windows CI. Guarantees apply to the stated affine/integer model and assumptions; this is not a claim of production LLM acceleration. [DOI](https://doi.org/10.5281/zenodo.25119791) · [PyPI](https://pypi.org/project/omega-inference/) |
| **[Proof Elasticity](https://github.com/bahira/proof-elasticity)** | Adaptive feature-acquisition certificates and incremental repair when observations change. | Research preprint and reproducible artifact; reported tests include held-out examples and simulated update streams. The certificate guarantees agreement with the fixed reference classifier, not that its prediction is true. Not peer-reviewed. |
| **[SuperSpear](https://github.com/bahira/superspear)** | Symbolic regression, Pareto kernel search and JS/WASM/C/Python/Rust exports. | Published ledger reports kernel candidates across benchmark tasks and CI parity audits. Low error on searched benchmark tasks does not establish generalization to unseen domains. |
| **[XENO-OSFS](https://github.com/bahira/xeno-osfs)** | Transparent compressed-file compatibility layer for Linux and Windows. | A user-space compatibility shim, not a kernel filesystem; static binaries and direct syscalls can bypass it. See the repository for platform-specific test status. |
| **[SPEAR VM](https://github.com/bahira/SpearVM)** | CPU SIMD math and neural-network kernels. | Useful kernel-engineering work, but the README documents workloads where it is slower than OpenBLAS/PyTorch/ONNX. Treat its speed claims as workload-specific. |

## Research principles

- **Exactness is scoped:** bit-exact codec round trips, exact Top-K identity, exact argmax, approximate attention output, and numerically equivalent model logits are different contracts.
- **Benchmarks include negative controls:** hardware, compiler flags, baselines, workload, variance and reproduction commands matter as much as the headline ratio.
- **Research status is explicit:** prototype, CPU-tested, GPU-tested, independently reproduced and production-ready are not interchangeable labels.

## Portfolio execution

- [90-day product and research roadmap](PORTFOLIO_ROADMAP_90D.md)
- [Technical portfolio audit and evidence ledger](PORTFOLIO_AUDIT_2026-12.md)
- [Portfolio roadmap tracker](https://github.com/bahira/bahira/issues/2)

## Current focus

Consolidating the XENO codec and loader into a dependable distribution; evaluating XPv4 against established retrieval baselines on real datasets; strengthening the numerical and compiler evidence for XL; and developing the exact-decision line around Omega-Inference and Proof Elasticity.

## Contact

For custom C99 / AVX2 / AVX-512 kernels, model-storage optimization, retrieval engineering or deterministic inference, open an issue on the relevant repository.
