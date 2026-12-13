# Portfolio technical audit — 2026-12-13

## Scope and method

This is a repository-level evidence review, not a full source-code security audit, formal verification, peer review, patent search or independent reproduction of every benchmark. The GitHub account search exposed 172 repositories to the connected GitHub integration; this document assesses the public portfolio and focuses on flagship repositories, README claims, selected source/docs, and recent GitHub Actions runs. Private repositories are intentionally excluded.

## Executive conclusion

The portfolio contains several substantial engineering artifacts. The strongest evidence is concentrated in:

1. **XENO** — BF16 lossless compression, tensor/container loading, C/AVX2 implementation, documented llama.cpp integration and CI.
2. **Omega-Inference / Proof Elasticity** — a clear mathematical contract around exact decisions under partial or changing observations, with an independent verifier and a research artifact.
3. **XL / Xeno-Lang** — a working compiler and benchmark suite, with useful parity evidence but unstable timings and a much larger speedup against C -O2 than against equal flags.
4. **XPv4** — a promising exact branch-and-bound retrieval method; the VecDB prototype is the clearest demonstration, but its evidence is still synthetic and hardware-specific.
5. **SuperSpear** — a multi-runtime symbolic-kernel discovery and validation system, with active CI and published package artifacts.

The evidence does **not** justify claiming that all components are production-ready, that XPv4 universally accelerates attention, or that compressed XENO CPU inference is faster than optimized dense libraries.

## Evidence ledger

| Area | Supported statement | Boundary / missing evidence |
|---|---|---|
| XENO BF16 storage | README reports 66.40% storage on Qwen2.5-0.5B and 290/290 exact tensor round trips. | Independent external reproduction and a broader corpus are still needed. |
| XENO CPU inference | The published XenoInfLinear benchmark reports 71.71% live RAM but 0.24–0.58× PyTorch F.linear throughput. | Market as a memory-capacity option, not a CPU speedup. |
| llama.cpp integration | A reproducible patch and measured 169/169 weight verification are documented. Prefill is 96.9% of stock in the stated setup. | Single-token decode is 0.41× stock in the same report. The patch is not upstream llama.cpp support. |
| XENO compression comparison | The 2026-12-12 head-to-head report measures 66.40% vs 70.85% lzma, 77.24% zstd and 79.33% zlib. | That report measures encode time; it explicitly says an older 186–340× speed claim is from a different path/payload and is not reproduced there. |
| XPv4 VecDB | 100% Top-K recall is checked against brute force in a 1M-vector D=64 synthetic experiment. | 60 planted targets, single-query prototype, one 2-core host. Add real public datasets, batching, memory accounting and FAISS/HNSW/ScaNN comparisons. |
| XPv4 attention | D=128 GQA experiment reports exact needle/argmax hits and approximate attention outputs. | Output fidelity falls as pruning increases. Do not label the complete softmax output exact. |
| XL compiler | 73/73 parity checks and 59 compiler tests are documented. | Benchmark run reports 57% median spread; equal-flags speedup is 2.48×, not the 5.75× C -O2 headline. Need repeatable dedicated runners and multi-machine validation. |
| Omega-Inference | Exact integer certificates and arbitrary-precision reference implementation; latest observed CI run passes Linux/Windows matrix. | Claims are scoped to the mathematical model and assumptions. No production LLM speedup claim. |
| Proof Elasticity | Preprint and research artifact; reported held-out classifier tests and simulated update streams. | Not peer-reviewed; certificates agree with a reference classifier, not ground truth. Real acquisition costs and real temporal data remain open. |
| SuperSpear | Published package, kernel ledger, multi-runtime exports and CI audit. | MSE on the searched task is not evidence of out-of-domain generalization. Need independent task holdouts and user adoption. |
| xnt-gpu | Repository README calls it an M1 prototype and says its CUDA decoder has not been run on GPU by its author. | Do not describe this standalone repository as T4-validated. Distinguish it from CUDA kernels tested in the XENO monorepo. |

## Corrections and portfolio hygiene

1. Profile DOI for XENO must be 10.5281/zenodo.25120889, matching the XENO repository README, not ...25120890.
2. Profile DOI for Omega-Inference must be 10.5281/zenodo.25119791, matching its repository README, not ...25119792.
3. Do not list NEON as an XL backend without a working, tested NEON backend in the current repository.
4. Do not label the standalone xnt-gpu repository GPU-verified until its T4 notebook has a recorded successful run.
5. Separate exact codec round-trip, exact retrieval argmax, approximate attention output and numerically equivalent model logits in all public claims.
6. Move OmniBridge/Gemini automation out of the XENO core repository. Its current worker describes rotating multiple API keys to maximize free-tier rate limits. Keep vendor automation isolated, document provider terms and quotas, use explicit bounded concurrency and backoff, and avoid presenting quota saturation as a XENO capability.
7. Keep experimental, unverified CUDA ports and roadmap-only repositories clearly labelled. Never merge their status into the claims of the validated CPU/T4 code.

## Recommended sequence

### P0 — Credibility and release hygiene
- Fix profile metadata and DOI links.
- Publish one evidence table with date, commit, host, compiler, command, baseline, correctness oracle and status.
- Ensure every headline README number links to its raw report and reproduction command.
- Make the benchmark status labels consistent: planned, implemented, CPU-tested, GPU-tested, independently reproduced, production.

### P1 — XENO productization
- Make xeno-2765 the canonical source of truth; identify snapshots and mirrors explicitly.
- Publish a clean pip package and a stable C ABI with versioned format compatibility.
- Benchmark compression/decompression, RAM, CPU throughput and GPU throughput separately.
- Add a clean external-user install test and a small sample model that can be downloaded quickly.
- Keep the CPU memory-saving path separate from speed-oriented inference claims.

### P1 — XPv4 scientific validation
- Publish a single canonical XPv4 implementation and a shared test harness.
- Compare exact Top-K against brute force on SIFT1M, GIST1M and at least one real embedding corpus.
- Compare against FAISS Flat, HNSW, IVF/PQ and ScaNN with identical hardware, metrics and query batches.
- Report total index bytes, resident memory, build time, p50/p95 latency, recall and pruning fraction.
- For attention, report exact argmax separately from softmax-output error and mass discarded.

### P1 — XL benchmark validity
- Repeat on idle dedicated runners and at least two CPU microarchitectures.
- Compare equal flags first; publish C -O2 as a secondary baseline.
- Report raw samples, confidence intervals, spread and per-kernel regressions.
- Add a backend support matrix and remove unimplemented target claims.

### P2 — Scientific publication
- Expand related-work comparisons for Omega/Proof Elasticity and XPv4.
- Freeze source, environment and raw output for every submitted result.
- Obtain external reproduction and peer review before using “novel”, “first” or “state of the art”.

## What this audit does not claim

No complete line-by-line review of all 172 repositories was performed. No private source was included. No new benchmark was executed on the user's hardware. The CI results cited are GitHub-hosted workflow runs, not independent laboratory replications. No patentability, licensing clearance or security certification is implied.
