<p align="center">
  <img src="assets/profile-banner.svg" alt="Romain Abdel-Aal — Applied AI and Systems Engineering" width="100%">
</p>

<h1 align="center">XENO&nbsp;//&nbsp;SPEAR</h1>
<h3 align="center">Compression systems · symbolic math engines · zero-heap kernels</h3>

<p align="center">Paris, France · Consulting &amp; freelance · International remote</p>

<p align="center">
  <a href="https://github.com/bahira?tab=repositories">Projects</a> ·
  <a href="https://bahira.github.io/bahira/">Papers</a> ·
  <a href="https://ko-fi.com/bahira">Ko-fi</a> ·
  <a href="https://pypi.org/project/xenocodec/"><img alt="PyPI" src="https://img.shields.io/pypi/v/xenocodec?style=flat-square&color=2f6f6f"></a> ·
  <a href="https://www.npmjs.com/package/xenocodec"><img alt="npm" src="https://img.shields.io/npm/v/xenocodec?style=flat-square&color=cb3837"></a> ·
  <a href="https://huggingface.co/5dimension"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-5dimension-FFD21E?style=flat-square"></a>
</p>

---

I build systems that replace iteration and guesswork with exact structure: a
lossless compression engine (**XENO**) and a symbolic operator engine
(**SPEAR**). Both are C-first, SIMD-aware, and verified bit-exact rather than
benchmarked into a slide.

## Two engines

| | **XENO** | **SPEAR** |
| --- | --- | --- |
| What | Lossless multi-format compressor (BF16 weights, video, binaries, OLAP, KV) | Symbolic operators: exact closed forms instead of iterative solvers |
| Core idea | An entropy auto-router over 6 modes, with SIMD block codecs | Lie/symplectic generators, lattice quantization, Fisher geometry |
| Verified by | `memcmp == 0` roundtrips, SHA-256, a bare-metal kernel | Numerical gates against reference implementations |
| Where | [xeno-2765](https://github.com/bahira/xeno-2765) | [superspear](https://github.com/bahira/superspear) |

## The math that makes it work

### Bucket factorization
A BF16 number is a sign, a 9-bit integer and a power of two:

$$
x = (-1)^S\; (128+M)\; 2^{E-134}, \qquad (-1)^S(128+M)\in\mathbb{Z},\ |{\cdot}|\le 255
$$

Group the terms of a dot product by the exponent bucket $b = E_x + E_y - 268$:

$$
x\cdot y \;=\; \sum_b 2^{b}\Big(\sum_{b(i,j)=b} n_i n_j\Big)
$$

The inner sum is integer and fully associative, so **1 thread == 8 threads**,
bit-exact, with no cancellation across 20 orders of magnitude. See
[xeno-exact-numerics](https://github.com/bahira/xeno-exact-numerics).

### Entropy floor
`v7` splits each BF16 word into an exponent code and a mantissa plane; `v7e`
range-codes the exponent stream and each block picks the smallest of
`{v7, v7e, raw}`. The exponent code carries $H\approx 2.55$ bits instead of the
fixed 4, which puts the paper's floor at $65.38\%$ of raw. Measured on gaussian
BF16 weights: **66.17%** (vs 75.13% for fixed `v7`), and **100.02%** on
incompressible data where `v7` expanded to 216%.

### Lattices and information geometry (SPEAR)
The 240 roots of $E_8$ form an exact spherical 4-design (verified numerically,
max deviation 0.0):

$$
\sum_{r\in\Phi(E_8)} r r^{\top} = 60\;I_8
$$

Quantization on a lattice $\Lambda$ decomposes into an index and an intra-cell
residual. In the fine-quantization regime:

$$
I(Q_\Lambda;R_\Lambda) = \frac{1}{2\ln 2}\;V^{2/d}\;\mathrm{Tr}\big(J\;M_2(\Lambda)\big) + \mathcal{O}(V^{4/d})
$$

and the optimal Fisher whitening is $A^{\star} = (\det J)^{-\frac{1}{2d}}J^{1/2}$,
which turns the arithmetic mean of the Fisher eigenvalues into their geometric
mean, a gain of $\mathrm{AM}(\lambda)/\mathrm{GM}(\lambda)$. The
asymptotic law was checked numerically: the measured gain reaches **5.05** for
$\kappa(J)=100$ as the lattice gets fine, matching the prediction.

## Repositories

### XENO

| Repository | What it is |
| --- | --- |
| [xeno-2765](https://github.com/bahira/xeno-2765) | **The engine (main repo):** XN27 auto-router, 6 modes, 8-lane tANS, AVX2 `v7` + GEMV, CLI, tests, pure-C trainer |
| [xenocodec](https://github.com/bahira/xenocodec) | Python/Node package of the header-only codec: `pip install xenocodec`, AVX2 decode, bit-exact roundtrip |
| [xeno-papers](https://github.com/bahira/xeno-papers) | Codex v2.0 monograph, v3.0 GPU addendum, T4 re-run journal and notebook |
| [xeno-photon](https://github.com/bahira/xeno-photon) | Reverse-engineering of Fujitsu PHOTON and the XENO-PHOTON 3-tier BVH with in-register AVX2 signed intervals (paper codex + audit log) |
| [xeno-kernel](https://github.com/bahira/xeno-kernel) | Bare-metal x86-64 UEFI kernel decoding a container with no OS and no libc (verified QEMU+OVMF) |
| [xeno-osfs](https://github.com/bahira/xeno-osfs) | Transparent compressed VFS: any app reads `.xeno` files unchanged, lazy pages for models larger than RAM |
| [xeno-exact-numerics](https://github.com/bahira/xeno-exact-numerics) | Exact associative BF16 arithmetic: bucket-factoring, Kulisch accumulation, dual-blind matmul, Freivalds checks |
| [xeno-db](https://github.com/bahira/xeno-db) | Compressed columnar OLAP store: query the compressed data with min/max pushdown |
| [xeno-kv](https://github.com/bahira/xeno-kv) | KV-cache compression: RoPE-KV, exact Hölder page pruning, semantic eviction, lazy tensor paging |
| [xeno-video](https://github.com/bahira/xeno-video) | Lossless screen-capture codec, 4.5x smaller than FFV1, bit-exact (C codec + Python player) |
| [xeno-prototypes](https://github.com/bahira/xeno-prototypes) | Ten standalone prototypes: audio shield, KV eviction, telemetry, 3DGS, SIMD range coder |
| [xeno-quantum](https://github.com/bahira/xeno-quantum) | Sparse state-vector quantum simulator in compressed space (20 qubits, Grover pruning) |
| [xeno-dna](https://github.com/bahira/xeno-dna) | Synthetic DNA storage: homopolymer-free encoding, self-healing without FEC |
| [xeno-moe](https://github.com/bahira/xeno-moe) | ZeroCopy-MoE: route Top-2 experts and execute in-register on compressed weights |
| [xeno-selfspec](https://github.com/bahira/xeno-selfspec) | Self-speculative decoding: draft with TriStream, verify with the exact `v7` GEMV |
| [xeno-unified4k](https://github.com/bahira/xeno-unified4k) | Per-tile weight router (Top7-3Bit / v7-4Bit / v6-tANS) for mixed BF16 tensors |
| [xeno-gpu](https://github.com/bahira/xeno-gpu) | WebGPU shaders, CUDA kernels and CPU mirrors (no GPU in the loop yet, stated honestly) |
| [xeno-bench](https://github.com/bahira/xeno-bench) | Reproducible benchmarks on real corpora, and an honest list of what is still missing |
| [xeno-llamacpp](https://github.com/bahira/xeno-llamacpp) | `GGML_TYPE_XENO_Q6/Q8` integration home (not implemented yet) |
| [xeno-zcomp](https://github.com/bahira/xeno-zcomp) | GPR-only tANS for the Linux kernel `zram`/`zcomp` path (roadmap) |

### SPEAR

| Repository | What it is |
| --- | --- |
| [superspear](https://github.com/bahira/superspear) | Evolution-discovered math kernels: symbolic regression engine with parity-audited WASM / MISRA-C exports |
| [speararchitecture](https://github.com/bahira/speararchitecture) | Validated algebraic operators for ML (exact O(n) Wasserstein-1, O(N) linear attention) with a falsification ledger |
| [SpearVM](https://github.com/bahira/SpearVM) | AVX2 math kernels with certified polynomial approximations (gelu, erf, tanh) |
| [spear-unified](https://github.com/bahira/spear-unified) | Python research runtime, numerical validation and CPU inference experiments |
| [spear-fable](https://github.com/bahira/spear-fable) | Ultra-small agentic agent: closed-form kernels, AVX2 hot path, tiny policy |
| [frankenspear](https://github.com/bahira/frankenspear) | Experimental neuro-symbolic architecture combining WASM kernels and small-model routing |

## More research

- [Papers](https://bahira.github.io/bahira/) - manuscripts and systems case studies (PDF), with a submission roadmap.
- [grounded-loop-discovery-mathematics](https://github.com/bahira/grounded-loop-discovery-mathematics) - anchored loops in dynamical systems, and the emergent math structures behind them.
- [proof-elasticity](https://github.com/bahira/proof-elasticity) - exact decision certificates for classifiers under costly, changing observations; preprint and reproducible artifact.
- [omega-inference](https://github.com/bahira/omega-inference) - exact integer decision certificates, bounded ensemble early stopping, adaptive categorical sampling.
- [qwenGPU](https://github.com/bahira/qwenGPU) - Qwen3.5-2B with a SIMT GPU inside its weights, using its Gated DeltaNet layers as registers and memory.
- [TensorFold](https://github.com/bahira/TensorFold) - exact LLM decoding on Apple Silicon (MLX) behind an OpenAI-compatible endpoint.
- [bitcompute](https://github.com/bahira/bitcompute) - BitTorrent-style swarm for distributed compute.

## Packages

- **Python**: [`pip install xenocodec`](https://pypi.org/project/xenocodec/) - lossless BF16/f32 codec with AVX2 SIMD decode, vector search, and a bit-exact roundtrip.
- **Node**: [`npm i xenocodec`](https://www.npmjs.com/package/xenocodec) - N-API binding of the same header-only codec.
- **SPEAR kernels**: [`spear-kernels`](https://www.npmjs.com/package/spear-kernels) on npm.

## How it is verified

- Lossless roundtrips assert `memcmp == 0` (or SHA-256) **before** printing a ratio.
- The kernel boots under QEMU + OVMF and decodes a real container with the real codec, comparing against the embedded original.
- Linux-only paths are tested under WSL (glibc and musl); Windows and Linux builds share the same sources behind `#ifdef`.
- GPU kernels and roadmap repos say so explicitly instead of shipping a fake number.

## Support

If these engines, kernels or papers are useful to you, you can support the work on
[Ko-fi](https://ko-fi.com/bahira).

## Work with me

I take on Senior AI Consultant, AI Solutions Architect, Forward Deployed Engineer
and AI Deployment Engineer engagements: technical discovery, integration,
prototyping, evaluation and performance engineering, including
financial-services environments. French and English.

Technical case studies and evidence: [ENGINEERING-PORTFOLIO.md](ENGINEERING-PORTFOLIO.md).

[Explore all public repositories →](https://github.com/bahira?tab=repositories)
