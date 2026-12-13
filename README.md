# Romain Abdel-Aal

I work on CPU-side numerical infrastructure: lossless compression of BF16 weights,
SIMD math kernels, and symbolic regression that emits portable code. C99, Rust,
TypeScript. No GPU required.

Three projects are worth your time. Each one is installable, ships measured numbers,
and documents where it loses.

## [XENO](https://github.com/bahira/xeno-2765) — bit-exact lossless compression for BF16 weights

A lossless BF16 codec plus a compressed-domain compute toolkit. Not a quantization:
payloads round-trip with `memcmp == 0`. The full Qwen4-35B-A3B checkpoint ships
compressed at 66.32% of its original size on Hugging Face
([model card](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)), with per-tensor
SHA-256 verification.
`pip install xenocodec`

## [SPEAR](https://github.com/bahira/superspear) — symbolic regression that exports kernels

A seeded genetic-programming engine that searches for closed-form expressions and
exports them as WebAssembly, C99 and PyTorch. 111 benchmark tasks registered, 92
audited as kernels, with a Pareto ledger tracking accuracy against cost.
`npm install spear-kernels`

## [SpearVM](https://github.com/bahira/SpearVM) — SIMD math and NN kernels without a GPU

Vectorized transcendental kernels, tiled matmul, fused GELU layers and a small
training loop, in Python and C. Faster than PyTorch on the MLP workloads I measured,
slower on plain GEMM and on the transformer encoder I tested.
`pip install spur-math`

## How I work

- Benchmarks record the machine, the command and the date. Numbers that did not
  reproduce are labelled as historical.
- Negative results stay in the repository. If pruning loses on real weights, the
  README says so.
- Claims are either checked in CI or marked unverified.

## Also published

A unified monograph on [Zenodo](https://doi.org/10.5281/zenodo.25125516), plus exact
vector retrieval, a statically shaped language compiling to C99, and an integer
inference package — all listed under [my repositories](https://github.com/bahira?tab=repositories).

Available for consulting on SIMD kernels, CPU inference optimization and lossless
compression. Reach me through [GitHub issues](https://github.com/bahira/xeno-2765/issues)
or [Ko-fi](https://ko-fi.com/bahira).
