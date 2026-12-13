# Romain Abdel-Aal (@bahira)

**AI systems & infrastructure engineer** — lossless model-weight compression, exact retrieval, deterministic inference, compiler and kernel research.

[![Unified research note](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516) [![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira) [![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97-ichibanm-yellow)](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)

## Selected projects

The figures below are project-reported measurements, not independent third-party evaluations. Each result is scoped to the workload and hardware described in its repository.

| Project | What it does | Evidence and important boundary |
|---|---|---|
| **[XENO](https://github.com/bahira/xeno-2765)** | Lossless BF16 checkpoint compression and compressed-domain compute. | Qwen2.5-0.5B: 66.40% of raw BF16 storage, with 290/290 tensors round-trip verified. The CPU compressed XenoInfLinear path saves RAM but measured 0.24–0.58× the speed of PyTorch F.linear; the llama.cpp patch reports 96.9% of baseline prefill and 0.41× single-token decode on its stated 2-thread setup. [DOI](https://doi.org/10.5281/zenodo.25120889) |
| **[XPv4 Exact VecDB](https://github.com/bahira/xpv4-exact-vecdb)** | Zero-build branch-and-bound vector search with AABB/ball upper bounds and exact FP32 reranking. | 1,048,576 vectors, D=64, 60 planted targets: reported 100% Top-K recall and 18.4–107.9× over brute force on one 2-core machine. Synthetic workload; speed depends on data separability. |
| **[XL / Xeno-Lang](https://github.com/bahira/xeno-lang)** | Statically shaped AI-oriented language compiling to C. | 73 benchmark kernels and 73/73 parity checks in the published run. The reported geometric mean is 2.48× against C with equal compiler flags (5.75× against C -O2); the run reports 57% median spread on a loaded 4-logical-CPU machine. [DOI](https://doi.org/10.5281/zenodo.25120894) |
| **[Omega-Inference](https://github.com/bahira/omega-inference)** | Exact integer decision certificates, adaptive feature acquisition and bounded categorical sampling. | Pure-Python reference with arbitrary-precision integer path, verifier and CI. Guarantees apply to the stated affine/integer model and assumptions; this is not a claim of production LLM acceleration. [DOI](https://doi.org/10.5281/zenodo.25119791) · [PyPI](https://pypi.org/project/omega-inference/) |
| **[Proof Elasticity](https://github.com/bahira/proof-elasticity)** | Adaptive feature-acquisition certificates and incremental repair when observations change. | Research preprint and reproducible artifact; reported tests include 892 held-out examples and simulated update streams. The certificate guarantees agreement with the fixed reference classifier, not that its prediction is true. Not peer-reviewed. |
| **[SuperSpear](https://github.com/bahira/superspear)** | Symbolic regression, Pareto kernel search and JS/WASM/C/Python/Rust exports. | Published ledger reports 92 kernels across benchmark tasks and CI parity audits. Low MSE on a benchmark task does not establish generalization to unseen domains. |
| **[XENO-OSFS](https://github.com/bahira/xeno-osfs)** | Transparent compressed-file compatibility layer for Linux and Windows. | A user-space compatibility shim, not a kernel filesystem; static binaries and direct syscalls can bypass it. See the repository for platform-specific test status. |
| **[SPEAR VM](https://github.com/bahira/SpearVM)** | CPU SIMD math and neural-network kernels. | Useful kernel-engineering work, but the README documents workloads where it is slower than OpenBLAS/PyTorch/ONNX. Treat its speed claims as workload-specific. |

## Research principles

- **Exactness is scoped:** bit-exact codec round trips, exact argmax, approximate attention output, and numerically equivalent logits are different contracts.
- **Benchmarks include negative controls:** hardware, compiler flags, baselines, workload and reproduction commands matter as much as the headline ratio.
- **Research status is explicit:** prototype, CPU-verified, GPU-verified, reproducible artifact and production-ready are not interchangeable labels.

## Current focus

Consolidating the XENO codec and loader into a dependable distribution; evaluating XPv4 against established retrieval baselines on real datasets; strengthening the numerical and compiler evidence for XL; and developing the exact-decision line around Omega-Inference and Proof Elasticity.

## Contact

For custom C99 / AVX2 / AVX-512 kernels, model-storage optimization, retrieval engineering or deterministic inference, open an issue on the relevant repository.
