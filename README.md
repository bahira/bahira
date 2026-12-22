<div align="center">

<img src="assets/profile-banner.svg" alt="Romain Abdel-Aal - applied AI / systems engineering" width="100%">

# Romain Abdel-Aal

**CPU-side numerical infrastructure: lossless BF16 compression, exact pruning, SIMD kernels.**

[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/bahira/xeno/blob/main/LICENSE)
[![XENO](https://img.shields.io/badge/XENO-bahira%2Fxeno-0b7285?logo=github)](https://github.com/bahira/xeno)
[![XL](https://img.shields.io/badge/XL-bahira%2Fxeno--lang-3fb950?logo=github)](https://github.com/bahira/xeno-lang)
[![XENO-OS](https://img.shields.io/badge/XENO--OS-xeno--osfs-58a6ff?logo=github)](https://github.com/bahira/xeno-osfs)
[![PyPI xenocodec](https://img.shields.io/pypi/v/xenocodec.svg?label=xenocodec)](https://pypi.org/project/xenocodec/)
[![PyPI xl-lang](https://img.shields.io/pypi/v/xl-lang.svg?label=xl-lang)](https://pypi.org/project/xl-lang/)
[![npm spear-kernels](https://img.shields.io/npm/v/spear-kernels.svg?label=spear-kernels)](https://www.npmjs.com/package/spear-kernels)
[![PyPI spur-math](https://img.shields.io/pypi/v/spur-math.svg?label=spur-math)](https://pypi.org/project/spur-math/)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira)

C99 / Rust / TypeScript / Python &nbsp;·&nbsp; AVX2 today, NEON and GPU backends behind the same C ABI &nbsp;·&nbsp; no GPU required

</div>

---

I build the layer between a model and the metal: codecs that never change a number, pruning that never changes an answer, and kernels measured against the naive thing they replace. Every project below is installable, ships measured numbers, and documents where it loses - negative results stay in the repository.

## [XENO](https://github.com/bahira/xeno) - bit-exact lossless compression for BF16 weights

A lossless BF16 codec plus a compressed-domain compute toolkit (x86_64 `AVX2`/`AVX-512` + `ARM64 NEON`, 4-platform `cibuildwheel` CI). Not a quantization: payloads round-trip with `memcmp == 0`. The full Qwen4-35B-A3B checkpoint ships compressed at **66.32%** of its original size on Hugging Face ([model card](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)), with per-tensor SHA-256 verification. On top of the codec: exact XPv4 retrieval (`314×` RAM cut via `XPv4Mmap`), `XenoExactKVHead` (`0/8` argmax drift on real `Qwen2.5-0.5B`), clustered `VocabHorizon` (**`49.08%`** certified rows pruned on real `151,936×896` `Qwen2.5-0.5B` with `0` misses and `fallback=0/4`, honest `0.46×` vs 8-row dense AVX2), lossless `llama.cpp` sidecar (`66.68%`, PPL equal to `fp16`), and [`omarchy-xeno`](https://github.com/bahira/omarchy-xeno) desktop/container integration.

```bash
pip install xenocodec
```

## [XL (`xeno-lang`)](https://github.com/bahira/xeno-lang) - statically shaped AI compiler to C99 / SIMD / GPU

An AI-native language with reverse-mode autodiff, pure `u8 -> f32` LUT hoisting, AVX2/NEON `argmax` & guarded-call `top-k` passes, SPEAR fast-slots, and CUDA/WGSL emission. In Ubuntu GitHub Actions CI (`gcc 15.2`, `--trials 15`, run `#49662063428`), **75/77** kernels beat `gcc -O2` (**`5.69×`** geomean, **`1.61×`** at equal flags, **`5.90×`** native, `0` parity failures across 77 kernels), with `0.99999994` cosine similarity against PyTorch on `tiny1m`.

```bash
pip install xl-lang
```

## [XENO-OS & XVM (`xeno-osfs`)](https://github.com/bahira/xeno-osfs) - transparent lazy VFS & out-of-core tensor VM

Linux `LD_PRELOAD` (`PROT_NONE`/`SIGSEGV` + `FALLOC_FL_PUNCH_HOLE` FIFO memfd, `17/17` v2 + `25/25` lazy) and Win32 IAT compatibility VFS executing zero-copy `XL` bridges and `XVM`: runs a deleted `36 MiB` `.xeno` bank inside a `2 MiB` physical RAM window (`0` drift), achieves **`100.0%`** on `tiny_lm` (Linux `50.326 ms` `1.04×`, Windows `38.317 ms` `1.41×`), `ACT` **`3.28×–43.53×`**, and `asm v7` `5.9`/`6.3 GB/s` (run `#49662641739`).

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

---

## Wave 1 (`M1`–`M10`) & Wave 2 (`S1`–`S10`) Highlights (`2026-12-21`)

- **Wave 1 (`M1`–`M10`):** `XENO-PTE` (`9.6×–15.7×`), `XENO-LAZARUS` (`2.98 ms` MITM), `XL-TERNLOG` (`116.43 GS/s`), `SPUR-TERNLOG` W^X JIT (`299.38 GG/s`, `11.57×`), `KILO-PDF` (`1 134 B`, `PSNR = ∞`), live `PDF-SHIELD`, `GSUB-SHIELD` (`920 B .otf`), `XMVP` (`4.80 kbps`) + `H264-BIPRED-CNN`, `SPUR-KAN` (`285.9 Mpts/s`), and `XPv4-ADAPTIVE` (`20.5×–43.0×` needles).
- **Wave 2 (`S1`–`S10`):** `S1` `VAEKTOR-CERTIFIED` (`1 152 B` SO(3) PDF), `S2` `VAEKTOR-OMEGA` (`96.9%` `log()` pruned), `S3` `OMEGA-XPV4-ROUTER` (`99.6%` saved / `55.5×`), `S4` `JEPA-VAEKTOR-LIE` (`3.55e-15` drift), `S5` `JEPA-OMEGA-ROLLOUT` (`97.7%` saved), `S6` `XENO-VIDEO-LAZARUS` (4-byte GF(2) heal, `PSNR = ∞`), `S7` `XENO-DB-OMEGA-OLAP` (`99.2%` pruned, `5.3×`), `S8` rebuilt `kernel_xeno.efi` + QEMU/OVMF CI boot (`exit=3`, `bad=0`), `S9` profile sync, `S10` 13-site Observatory.

## 2026-12-22 Update: Persistent Mode XL v2.0, `DS41-Fast`, `SimpleLoop` & Model Specializer

- **`bahira/xeno` (`d1fb295`, CI `50974683457` `9/9 PASS` incl. `macos-arm64`):** `SimpleLoop` C99/Python runtime (`19076` checks, `bf16_split3` `1024/1024 bit-exact`, `LoopKV` XOR-delta+`v7` `0.5574`), `DS41-Fast` lossless jewels (`51545` checks, Split-Nibble INT8 `256/256`, Philox4x32 zero `log()`, `UE8M0` hybrid, `MoE-TETRIS`), DFlash2, `XenoPrefixKVCache` (`0.6626`), and `XNF8` `O_DIRECT`.
- **`bahira/xeno-lang` (`7b77e49`):** `@persistent(deadline_s)` Persistent Mode XL v2.0 + `XVM v5`, State-Gated Model Specializer (`c63975a`, `17/17` persona blocks), and `SimpleLoop` XL runtime/autotuner/PDL profiler (`38/38` pytest).
- **`bahira/SpearVM` (`5c5c8ba`):** `LoopedMiniLM` zero-init retrofit (`max_abs_diff = 0.0`), exact split-resume, DFlash2 tree decode (`1ecfd46`), and lossless 2-stage LFlash (`76/76` pytest).
- **`bahira/xeno-audit-cli` (`f315a5b`) & `bahira/brainlab` (`038fc42`):** receipt-grounding hard-veto CLI (`7/7` pytest), `acceptance_gate`, `data_hygiene_gate`, and `loop_retrofit_gate` (`29/29` pytest).

## XENO 15-Site Ecosystem Observatory

| Repository | Layer | Live GitHub Pages |
| :--- | :--- | :--- |
| **[`bahira/bahira.github.io`](https://github.com/bahira/bahira.github.io)** | Central Hub (`M1`–`M10`, `S1`–`S10`, 2026-12-22 + Fanfare) | **[bahira.github.io](https://bahira.github.io/)** |
| **[`bahira/superspear`](https://github.com/bahira/superspear)** | Symbolic regression (92 kernels) & **PULSE v2 Live Observatory** | **[bahira.github.io/superspear/dashboard.html](https://bahira.github.io/superspear/dashboard.html)** |
| **[`bahira/xeno`](https://github.com/bahira/xeno)** | Lossless `BF16`, `DS41-Fast`, `SimpleLoop` `LoopKV`, `XPv4-ADAPTIVE`, CUDA | **[bahira.github.io/xeno](https://bahira.github.io/xeno/)** |
| **[`bahira/xeno-lang`](https://github.com/bahira/xeno-lang)** | `XL` compiler, Persistent Mode v2.0 (`XVM v5`), Specializer, Loop Autotuner | **[bahira.github.io/xeno-lang](https://bahira.github.io/xeno-lang/)** |
| **[`bahira/xeno-osfs`](https://github.com/bahira/xeno-osfs)** | Transparent compressed VFS (`LD_PRELOAD` / Win32 IAT) & `XVM v1`–`v5` | **[bahira.github.io/xeno-osfs](https://bahira.github.io/xeno-osfs/)** |
| **[`bahira/SpearVM`](https://github.com/bahira/SpearVM)** | CPU SIMD math, `SPUR-TERNLOG` W^X JIT (`299.38 GG/s`), DFlash2 & LFlash | **[bahira.github.io/SpearVM](https://bahira.github.io/SpearVM/)** |
| **[`bahira/xeno-audit-cli`](https://github.com/bahira/xeno-audit-cli)** | Readiness audit, receipt-grounding hard-veto CLI & Zenodo DOIs | **[bahira.github.io/xeno-audit-cli](https://bahira.github.io/xeno-audit-cli/)** |
| **[`bahira/xeno-browser`](https://github.com/bahira/xeno-browser)** | Auto-hybrid browser, `PDF-SHIELD`, `GSUB-SHIELD`, `XMVP`, `H264-CNN` | **[bahira.github.io/xeno-browser](https://bahira.github.io/xeno-browser/)** |
| **[`bahira/kernel-forge`](https://github.com/bahira/kernel-forge)** | Exact Bernstein minimax proofs, `KILO-PDF`, `S1 VAEKTOR-CERTIFIED` | **[bahira.github.io/kernel-forge](https://bahira.github.io/kernel-forge/)** |
| **[`bahira/xeno-kernel`](https://github.com/bahira/xeno-kernel)** | Bare-metal UEFI x86-64 microkernel (QEMU/OVMF CI boot) | **[bahira.github.io/xeno-kernel](https://bahira.github.io/xeno-kernel/)** |
| **[`bahira/Vaektor`](https://github.com/bahira/Vaektor)** | SE(3) `exp`/`log`/6×6 Jacobian (JS/C99/WASM) + `S2` branch-and-bound | **[bahira.github.io/Vaektor](https://bahira.github.io/Vaektor/)** |
| **[`bahira/omega-inference`](https://github.com/bahira/omega-inference)** | Exact integer decision certificates + `S3` super-page router | **[bahira.github.io/omega-inference](https://bahira.github.io/omega-inference/)** |
| **[`bahira/xeno-jepa`](https://github.com/bahira/xeno-jepa)** | BF16 JEPA + `S4` block-SO(3) Lie transport + `S5` certified rollouts | **[bahira.github.io/xeno-jepa](https://bahira.github.io/xeno-jepa/)** |
| **[`bahira/xeno-video`](https://github.com/bahira/xeno-video)** | Lossless screen-capture codec + `S6` CRC32C GF(2) tile self-healing | **[bahira.github.io/xeno-video](https://bahira.github.io/xeno-video/)** |
| **[`bahira/xeno-db`](https://github.com/bahira/xeno-db)** | Compressed columnar OLAP + `S7` certified exact `TOP-K` + CRC32C | **[bahira.github.io/xeno-db](https://bahira.github.io/xeno-db/)** |

