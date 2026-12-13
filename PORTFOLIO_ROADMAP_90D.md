# Portfolio roadmap — 90-day execution plan

Date: 2026-12-13. Owner: repository maintainer.

## Strategic decision

Stop opening new flagship repositories for 90 days. Concentrate engineering and communication around three pillars:

1. **XENO — product pillar:** lossless model-weight storage, format stability, loader and verifiable deployment.
2. **XPv4 — research pillar:** exact branch-and-bound retrieval with honest data-dependent performance.
3. **XL — developer-tool pillar:** a reliable statically shaped language and compiler, with fair benchmark methodology.

Keep **Omega-Inference / Proof Elasticity** as a focused mathematical research line. Keep **SuperSpear** as an enabling kernel-discovery tool, not a competing headline product. Other repositories are supporting experiments, integrations or archives until they meet a promotion gate.

This is not a recommendation to delete repositories. Preserve history and existing releases.

## What the repository evidence currently says

- XENO has the broadest engineering footprint: C99 core, Python bindings, container/loader work, multiple CI jobs and published negative controls. Its compressed CPU linear layer saves memory but measures 0.24–0.58x PyTorch F.linear on the documented host. The native GGML_TYPE_XENO llama.cpp backend is explicitly not implemented in the 2026-12-13 comparison report.
- XENO's 2026-12-12 BF16 head-to-head report measures 72.1 seconds vs 1492.2 seconds for lzma -9, i.e. 20.7x by arithmetic. The same report's phrase "9.5x smaller time" is inconsistent, and its README still contains a 186–340x figure from a different path/payload. Normalize the public headline to the exact measured run.
- XPv4 Exact VecDB has a small C engine, an exactness CI check and a JavaScript demo. Its 1M-vector results use planted synthetic targets on one i7-7660U host. A separate native XPv4 report shows strong gains on clustered data but 0.58–1.23x on isotropic data. This is a useful result, not a universal speedup.
- XL has a compiler, tests and active CI. Its own benchmark audit documents parity binary flag mismatch, unfair baseline flags, mutated in-place timing inputs, partial output checksums and optimistic minimum-of-rounds reporting. Close these before promoting performance claims.
- Omega-Inference has a pure-Python exact reference, verifier tests and recent passing Linux/Windows CI. Its guarantees are mathematical and model-scoped, not a general LLM acceleration claim.
- The standalone xnt-gpu README describes an M1 prototype whose CUDA decoder was not run on GPU by its author. Do not merge this status with the separate T4-tested kernels in XENO.

## P0 — first 7 days: credibility and safety rails

- [ ] Review and merge the profile README / portfolio audit PR only after checking every figure and DOI.
- [ ] Correct the XENO README: remove inconsistent encode-speed arithmetic; distinguish the 20.7x lzma result from older non-comparable claims.
- [ ] Explicitly label the native llama.cpp GGML_TYPE_XENO backend as planned/not implemented.
- [ ] Add a claim ledger: claim, exact source file, commit, command, machine, dataset, baseline, correctness oracle, date, limitations.
- [ ] Define shared status vocabulary: planned, implemented, unit-tested, CPU-tested, GPU-tested, externally reproduced, production.
- [ ] Freeze new feature work outside critical bug fixes and reproducibility.

**Exit gate:** no top-level speed/accuracy claim without a dated raw report and exact reproduction command.

## P1 — days 8–30: XENO release candidate

- [ ] Pick one canonical format specification for XNT: magic/version, tensor metadata, endian, alignment, checksums, codec identifiers, forward/backward compatibility.
- [ ] Publish a minimal install path and one small public sample checkpoint with checksums.
- [ ] Test pack/unpack round-trip across random BF16 bit patterns, zeros, subnormals, infinities, NaNs, signed zero, malformed/truncated files and large shard boundaries.
- [ ] Test Python wheel install in clean Linux and Windows environments without repository-relative paths.
- [ ] Separate encode/decode throughput, storage ratio, peak RAM, resident RAM and inference throughput.
- [ ] Benchmark C inference and llama.cpp independently with same model, host, threads, prompt, output length and quality target. Keep the unimplemented GGML backend out of product claims.
- [ ] Verify all published GPU kernels on a named GPU and record compiler/toolkit/driver/SM architecture.

**Exit gate:** versioned format spec, clean install, corruption tests, release artifact, and a reproducible benchmark bundle.

## P1 — days 8–30: XPv4 exactness and retrieval science

- [ ] Keep brute-force exact Top-K as the oracle; add tie-aware deterministic result semantics.
- [ ] Add adversarial tests for AABB and ball bounds, quantization rounding, ties, NaN/Inf policy, extreme magnitudes, K=1 and K=max.
- [ ] Add SIFT1M and GIST1M (or an equivalent public ANN-Benchmarks-compatible suite) with checksums.
- [ ] Compare against FAISS Flat and HNSW on identical vectors, queries, metric, K, CPU affinity and thread count.
- [ ] Include clustered, isotropic, heavy-tailed and real embedding distributions.
- [ ] Report index bytes, total RSS, build time, p50/p95/p99 latency, QPS, recall@K, candidates/chunks scanned and run-to-run variance.
- [ ] Publish both positive and negative results. Never generalize the planted-target benchmark.

**Exit gate:** exact agreement with brute force on all supported modes and datasets; external baselines run under a documented protocol.

## P1 — days 8–30: XL benchmark integrity

- [ ] Build and parity-check the exact optimized binary used for timing, including identical compiler flags.
- [ ] Make equal-flags C the primary comparison; C -O2 is secondary; add a genuine auto-vectorized -O3 -march=native baseline.
- [ ] Reset mutable inputs for every timed iteration or use out-of-place kernels.
- [ ] Checksum every output element and reject NaN/Inf where invalid.
- [ ] Replace fixed/degenerate data with seeded, representative distributions and multiple sizes.
- [ ] Interleave A/B runs and report median, IQR and confidence intervals; do not report the best process round as the headline.
- [ ] Publish per-kernel regressions as well as geometric mean.
- [ ] Reconcile old compiler-audit findings with current HEAD; the old audit may be stale as language features have evolved.

**Exit gate:** optimized-binary parity, fair baselines, raw samples and reproducible results on at least two CPU classes.

## P2 — days 31–60: scientific proof and independent reproduction

- [ ] Omega-Inference: publish theorem assumptions, integer domain constraints, tie policy, verifier trust boundary and complexity.
- [ ] Proof Elasticity: distinguish reference-classifier agreement from ground-truth accuracy; test real acquisition costs and time-varying data.
- [ ] XPv4: document the proof of every pruning upper bound, rounding direction and tie behavior; ask an independent engineer to reproduce.
- [ ] SuperSpear: reserve holdout functions/domains before search; measure generalization, compile success and runtime parity across every export target.
- [ ] Pin source commits, package versions, datasets, environment and raw output for every paper/release.

**Exit gate:** one independent reproduction report for each of XENO, XPv4 and XL; one reviewed technical note for the mathematical line.

## P3 — days 61–90: product and publication

- [ ] Release XENO only after format compatibility, clean install, corruption tests and benchmark gates pass.
- [ ] Package XPv4 as a clearly scoped exact retrieval library if the real-dataset results justify it; otherwise publish as a research prototype.
- [ ] Release XL v0.2 only with a documented language support matrix and corrected benchmark report.
- [ ] Submit the strongest mathematical contribution to peer review after related-work comparison and artifact freeze.
- [ ] Create one portfolio landing page linking only to the flagship repositories and their reproducibility artifacts.
- [ ] Archive or mark superseded prototypes; do not delete them.
- [ ] Track adoption: external installs, issues, independent users, downstream integrations and reproducible citations.

**Exit gate:** three clear flagship projects, one reproducibility package per flagship, no unsupported performance headline.

## Engineering rules for all repositories

1. Exactness names its object: encoded bytes, decoded tensor bits, Top-K IDs, argmax, or approximate floating-point output.
2. A benchmark report states hardware, OS, compiler, flags, threads, data, seeds, warm-up, repetitions, timing statistic and oracle.
3. GPU status requires a real run on named hardware. Host simulation is not GPU validation.
4. A package release is tested from a clean environment outside the source checkout.
5. CI green means the configured CI jobs pass; it is not an external reproduction or a security audit.
6. Do not use best-of-N as the only reported performance statistic.
7. Do not compare lossy quantization against lossless compression without an accuracy/quality axis.
8. Keep automation and third-party API quota tooling outside the numerical/storage core; follow provider terms and bounded backoff.

## Explicit non-goals for this 90-day cycle

- No new family of XPv4 demo repositories.
- No sweeping repository renames or deletions.
- No automatic merge to main.
- No unverified CUDA or NEON support claims.
- No "state of the art", "first", "production-ready" or universal speedup claims without independent evidence.
- No broad rewrite of XENO/XL before tests and API contracts identify a specific defect.

## Sources and benchmark standards

- MLPerf Inference rules require replicability, shared benchmark implementations, consistent system/framework and clear hardware/software configuration: https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc
- MLPerf submission guide describes scenarios, load generation, accuracy and performance reporting: https://docs.mlcommons.org/inference/submission/
- ANN-Benchmarks dataset catalogue and baseline ecosystem: https://github.com/erikbern/ann-benchmarks

## Audit boundary

This roadmap is based on repository metadata, selected READMEs/source/docs and recent CI summaries. It is not a complete line-by-line review of all repositories, a formal proof, a security review, a patentability opinion or an independent benchmark execution. All proposed technical changes remain subject to normal code review and CI.
