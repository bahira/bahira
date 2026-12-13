# Portfolio technical audit — 2026-12-13

## Scope and method

This is a repository-level evidence review, not a full source-code security audit, formal verification, peer review, patent search or independent reproduction of every benchmark. The GitHub account search exposed 172 repositories to the connected GitHub integration. This assessment focuses on flagship repositories, README claims, selected source/docs, repository trees and recent GitHub Actions summaries. Private repositories are excluded.

## Executive conclusion

The strongest engineering evidence is concentrated in:

1. **XENO** — BF16 lossless compression, tensor/container loading, C/AVX2 implementation, Python bindings and multi-platform CI.
2. **Omega-Inference / Proof Elasticity** — a clear mathematical contract around exact decisions under partial or changing observations, with an independent verifier and research artifact.
3. **XL / Xeno-Lang** — a working compiler and benchmark suite, with useful parity evidence but benchmark methodology risks documented in its own audit.
4. **XPv4** — a promising exact branch-and-bound retrieval method; the VecDB prototype is the clearest demonstration, but evidence remains synthetic and hardware-specific.
5. **SuperSpear** — a multi-runtime symbolic-kernel discovery and validation system, with package artifacts and CI.

The evidence does **not** justify claiming that all components are production-ready, that XPv4 universally accelerates attention, or that compressed XENO CPU inference is faster than optimized dense libraries.

## Repository-level evidence

| Area | Supported statement | Boundary / missing evidence |
|---|---|---|
| XENO BF16 storage | README reports 66.40% storage on Qwen2.5-0.5B and 290/290 exact tensor round trips. | Independent external reproduction and broader corpus are still needed. |
| XENO CPU inference | The published XenoInfLinear benchmark reports 71.71% live RAM but 0.24–0.58× PyTorch F.linear throughput. | Market as a memory-capacity option, not a CPU speedup. |
| XENO codec comparison | 2026-12-12 report: XENO 72.1s, lzma -9 1492.2s, zstd -19 938.9s, zlib -9 313.1s on 988.1MB BF16. XENO/lzma ratio is 20.7× by arithmetic. | The report's phrase "9.5x smaller time" is inconsistent; README also contains an older 186–340× figure explicitly not reproduced by this per-tensor run. Correct both. |
| llama.cpp | 2026-12-13 report says the BF16 runtime hook and a planned GGML_TYPE_XENO backend are separate. | GGML_TYPE_XENO is not implemented. The torch eager BF16 vs llama.cpp Q4_K_M measurements are explicitly not comparable. Do not call this native llama.cpp XENO support. |
| XENO CUDA | Six standalone CUDA kernels target sm_75+ and are documented as validated on Tesla T4 in the canonical repo. | No inference speedup on arbitrary GPU/model is established; do not transfer this validation to unrelated xnt-gpu prototype. |
| XPv4 VecDB | Standalone repo CI builds the C engine and runs make check; README reports 100% Top-K recall for K=1/10/50 on a 1M-vector planted-target workload. | One i7-7660U host and synthetic planted targets. Another native report shows large gains on clustered data but 0.58–1.23× on isotropic data. Add standard real datasets and fair baselines. |
| XPv4 attention | D=128 GQA experiment reports exact needle/argmax hits and approximate attention outputs. | Output fidelity falls as pruning increases. Do not label the complete softmax output exact. |
| XL compiler | Current tree has compiler, runtime, tests, docs and recent passing CI workflows. | The compiler audit at docs/audits/COMPILER_AUDIT.md may be stale relative to current xlc.py; re-run against HEAD before repeating its feature-gap claims. |
| XL benchmarks | docs/audits/BENCH_AUDIT.md documents parity built with different flags, unfair baseline flags, mutated in-place inputs, partial output checksum, best-of-round reporting and degenerate input distributions. | Verify each finding against current benchmark runner before changing code; do not use the 5.75× C -O2 headline as a fair language speedup. Equal-flags reported geometric mean is 2.48×; spread is high. |
| Omega-Inference | Pure-Python arbitrary-precision reference path, verifier tests, randomized/property-style cases and recent passing Linux/Windows CI. | Guarantees are scoped to affine/integer assumptions and model contract; not a production LLM speedup claim. |
| Proof Elasticity | Research preprint/artifact with reported held-out classifier tests and simulated update streams. | Not peer-reviewed; certificates agree with a reference classifier, not ground truth. Real acquisition costs and real temporal data remain open. |
| SuperSpear | Published package, kernel ledger, multi-runtime exports and recent passing CI. | MSE on searched tasks is not evidence of out-of-domain generalization. Need independent task holdouts. |
| xnt-gpu | Standalone README calls it an M1 prototype and says its CUDA decoder has not been run on GPU by its author. | Do not describe this repository as GPU-verified until a named GPU run is recorded. |

## Corrections and portfolio hygiene

1. Profile DOI for XENO must be 10.5281/zenodo.25120889, matching the canonical README, not ...25120890.
2. Profile DOI for Omega-Inference must be 10.5281/zenodo.25119791, matching the canonical README, not ...25119792.
3. Do not list NEON as an XL backend without a working, tested NEON backend in the current repository.
4. Distinguish the canonical XENO repo's T4-tested kernels from the standalone xnt-gpu prototype.
5. Correct the XENO codec speed arithmetic and remove/relabel the older non-comparable 186–340× claim.
6. Label the native llama.cpp GGML_TYPE_XENO backend as planned/not implemented. The BF16 runtime hook is a separate integration path.
7. Separate exact codec round-trip, exact retrieval Top-K, exact argmax, approximate attention output and numerically equivalent model logits in all public claims.
8. Move OmniBridge/Gemini automation out of the XENO core repository only after reviewing dependency and deployment consequences. Keep vendor automation isolated, document provider terms and quotas, use explicit bounded concurrency and backoff.
9. Keep experimental, unverified CUDA ports and roadmap-only repositories clearly labelled.
10. Re-run the XL compiler audit against current HEAD; do not repeat old feature-gap statements without checking whether they were fixed.

## Recommended sequence

See PORTFOLIO_ROADMAP_90D.md for the 90-day plan and acceptance gates.

### P0 — Credibility and release hygiene
- Fix profile metadata and DOI links.
- Publish one evidence table with date, commit, host, compiler, command, baseline, correctness oracle and status.
- Ensure every headline README number links to its raw report and reproduction command.
- Make benchmark status labels consistent: planned, implemented, unit-tested, CPU-tested, GPU-tested, independently reproduced, production.

### P1 — XENO productization
- Make xeno-2765 the canonical source of truth; identify snapshots and mirrors explicitly.
- Publish a stable format specification and package/install tests.
- Benchmark compression/decompression, RAM, CPU throughput and GPU throughput separately.
- Keep the CPU memory-saving path separate from speed-oriented inference claims.

### P1 — XPv4 scientific validation
- Publish one canonical XPv4 implementation and shared test harness.
- Compare exact Top-K against brute force on SIFT1M, GIST1M and real embedding corpora.
- Compare against FAISS Flat and HNSW with identical hardware, metrics and query batches.
- Report total index bytes, resident memory, build time, p50/p95 latency, recall and pruning fraction.
- For attention, report exact argmax separately from softmax-output error and discarded probability mass.

### P1 — XL benchmark validity
- Repeat on idle dedicated runners and at least two CPU microarchitectures.
- Compare equal flags first; publish C -O2 as a secondary baseline.
- Report raw samples, confidence intervals, spread and per-kernel regressions.
- Add a backend support matrix and remove unimplemented target claims.

### P2 — Scientific publication
- Expand related-work comparisons for Omega/Proof Elasticity and XPv4.
- Freeze source, environment and raw output for every submitted result.
- Obtain external reproduction and peer review before using "novel", "first" or "state of the art".

## What this audit does not claim

No complete line-by-line review of all 172 repositories was performed. No private source was included. No new benchmark was executed on the user's hardware. The CI results are GitHub-hosted workflow runs, not independent laboratory replications. No patentability, licensing clearance or security certification is implied.
