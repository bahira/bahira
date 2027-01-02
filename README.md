<div align="center">

<img src="assets/profile-banner.svg" alt="Romain Abdel-Aal - applied AI / systems engineering" width="100%">

# Romain Abdel-Aal

**CPU-side numerical infrastructure: lossless `BF16` compression, exact pruning, SIMD/GPU compilers, and proof-carrying verification.**

[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25125516.svg)](https://doi.org/10.5281/zenodo.25125516)
[![XL v2.9.0](https://img.shields.io/badge/XL-v2.9.0%20single--source-3fb950?logo=github)](https://github.com/bahira/xeno-lang)
[![XENO-OSFS v0.2.0](https://img.shields.io/badge/XENO--OSFS-v0.2.0%20XVM%20v6-58a6ff?logo=github)](https://github.com/bahira/xeno-osfs)
[![Observatory](https://img.shields.io/badge/Observatory-20--Site%20Parity-22c55e?logo=github)](https://bahira.github.io/)
[![WASM32](https://img.shields.io/badge/WASM32-0--Import%20196.2%20KB-6fe7d2)](https://bahira.github.io/)
[![Lean 4](https://img.shields.io/badge/Lean%204-0%20sorry%20%2F%200%20axiom-eab676)](https://github.com/bahira/xeno/actions/workflows/lean.yml)
[![PyPI xenocodec](https://img.shields.io/pypi/v/xenocodec.svg?label=xenocodec)](https://pypi.org/project/xenocodec/)
[![PyPI xl-lang](https://img.shields.io/pypi/v/xl-lang.svg?label=xl-lang)](https://pypi.org/project/xl-lang/)
[![npm spear-kernels](https://img.shields.io/npm/v/spear-kernels.svg?label=spear-kernels)](https://www.npmjs.com/package/spear-kernels)
[![PyPI spur-math](https://img.shields.io/pypi/v/spur-math.svg?label=spur-math)](https://pypi.org/project/spur-math/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/bahira/xeno/blob/main/LICENSE)
[![Levier-IA HF](https://img.shields.io/badge/Hugging%20Face-Levier--IA-ffcc00?logo=huggingface&logoColor=black)](https://huggingface.co/Levier-IA)
[![Levier-IA GH](https://img.shields.io/badge/GitHub-Levier--IA-181717?logo=github&logoColor=white)](https://github.com/Levier-IA)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Sponsor-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/bahira)

**[Live Portfolio (`bahira.github.io/bahira`)](https://bahira.github.io/bahira/)** · **[Silicon Studio (`bahira.github.io`)](https://bahira.github.io/)** · **[2026-12-26 GB10 & Synergies](#2026-12-26-update-gb10-sm_121-ultra-speed-v2-csa2--5-repo-synergies)** · **[Observatory (20 Sites)](#xeno-21-site-ecosystem-observatory)** · **[Papers](#papers--writing)** · **[Consulting](#consulting)**

C99 / Rust / TypeScript / Python / Lean 4 &nbsp;·&nbsp; AVX2, NEON, WASM32 SIMD128 &amp; CUDA behind the same C ABI (`0x00040101u`) &nbsp;·&nbsp; zero external runtime dependencies

</div>

---

I build the layer between a model and the metal: codecs that never change a number, pruning that never changes an answer, and kernels measured against the naive thing they replace. Every project below is installable, ships measured numbers, and documents where it loses — negative results stay in the repository.

> The interesting part is not running a model.
> The interesting part is the layer around it: exact where it must be, measured where it claims, and verifiable in CI.

[Build logs on X](https://x.com/RomainAbdelAal) · [Models on Hugging Face](https://huggingface.co/Levier-IA) · [Silicon Studio](https://bahira.github.io/) · [Papers](#papers--writing) · [Consulting](#consulting)

## Current experiments

**[XENO](https://github.com/bahira/xeno)** · *bit-exact lossless compression for `BF16` weights*

A lossless `BF16` codec plus a compressed-domain compute toolkit (`x86_64` `AVX2`/`AVX-512` + `ARM64 NEON` + `CUDA sm_75+`, 4-platform `cibuildwheel` CI). Not a quantization: payloads round-trip with `memcmp == 0`. The full `Qwen4-35B-A3B` checkpoint ships compressed at **66.32%** of its original size on Hugging Face ([model card](https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO)), with per-tensor SHA-256 verification. On top of the codec: exact `XPv4` retrieval (`314×` RAM cut via `XPv4Mmap`), `XenoExactKVHead` (`0/8` argmax drift on real `Qwen2.5-0.5B`), clustered `VocabHorizon` (**`49.08%`** certified rows pruned on real `151,936×896` `Qwen2.5-0.5B` with `0` misses and `fallback=0/4`, honest `0.46×` vs 8-row dense AVX2), lossless `llama.cpp` sidecar (`66.68%`, PPL equal to `fp16`), `SimpleLoop`/`LoopKV` (`0.5574`), `DS41-Fast` lossless jewels, and [`omarchy-xeno`](https://github.com/bahira/omarchy-xeno).

```bash
pip install xenocodec
```

**[XL (`xeno-lang`)](https://github.com/bahira/xeno-lang)** · *statically shaped AI compiler to C99 / SIMD / WASM32 / CUDA / WGSL*

An AI-native language (**`v2.9.0`**, PyPI [`xl-lang`](https://pypi.org/project/xl-lang/), Release `v2.9.0`) with reverse-mode autodiff, pure `u8 -> f32` LUT hoisting, AVX2/NEON `argmax` & guarded-call `top-k` passes, `SPEAR` fast-slots, `@persistent(deadline_s)` Persistent Mode v2.0 + `XVM v5`, `@packed`, `@warp_reduce(16|32)`, `@kulisch`, `--cuda-graph`, and 0-import `wasm32 -msimd128` emission. Ships **XENO-MIND** (`runtime/xl_se3_planner.h`, `QUBO N<=256`, `Block-SO(3)` RevNet, GPR-only `tANS-11`, `CertStop-K` loop), clean-room stdlib kernels `lib/dice_bole.xl` + `lib/anchorkv_dp.xl`, zero-dep `xl-mind` CLI & `xl-mind-mcp` stdio MCP `2025-06-18` server (**21 tools** incl. `xl_mind_plan_se3`, `xl_mind_check_xl`, `smithery.yaml`), `xeno_qubo_bnb.wasm` (`10,058 B`, `0` imports, `SIMD128` → [QUBO](https://bahira.github.io/xeno-lang/xeno_qubo_solver.html)), certified `SE(3)+QUBO` 3D planner (`xeno_se3_planner.wasm` 0-import WASM32 SIMD128, `12/12` certified, `K=500` `ortho=6.84e-15` → [SE(3)](https://bahira.github.io/xeno-lang/xeno_se3_planner.html)), `proofs/XenoMind.lean` (`Lean 4.16.0`, `168` theorems (`131` pub, `37` priv), `0 sorry / 0 axiom / 0 Mathlib`), offline pure-JS Ed25519 receipt verifier ([Verifier](https://bahira.github.io/xeno-lang/xeno_receipt_verifier.html)), and the **`14.6 KiB` 0-import Fiat-Shamir WASM PoT v2 demo** ([live](https://bahira.github.io/xeno-lang/xeno_mind_demo.html)) on redesigned zero-CDN Swiss Carbon/Copper Pages. In Ubuntu GitHub Actions CI (`gcc 15.2`, `--trials 15`, run `#49662063428`), **75/77** kernels beat `gcc -O2` (**`5.69×`** geomean, **`1.61×`** at equal flags, **`5.90×`** native, `0` parity failures across 77 kernels), with `0.99999994` cosine similarity against PyTorch on `tiny1m`.

```bash
pip install xl-lang
```

**[XENO-OS & XVM (`xeno-osfs`)](https://github.com/bahira/xeno-osfs)** · *transparent lazy VFS & out-of-core tensor VM*

Linux `LD_PRELOAD` (`PROT_NONE`/`SIGSEGV` + `FALLOC_FL_PUNCH_HOLE` FIFO memfd, `17/17` v2 + `25/25` lazy) and Win32 IAT compatibility VFS executing zero-copy `XL` bridges and `XVM v1`–`v6`: runs a deleted `36 MiB` `.xeno` bank inside a `2 MiB` physical RAM window (`0` drift), achieves **`100.0%`** on `tiny_lm` (Linux `50.326 ms` `1.04×`, Windows `38.317 ms` `1.41×`), `ACT` **`3.28×–43.53×`**, and `asm v7` `5.9`/`6.3 GB/s` (run `#49662641739`).

**[SPEAR (`superspear`)](https://github.com/bahira/superspear)** · *symbolic regression that exports kernels*

A seeded genetic-programming engine that searches for closed-form expressions and exports them as WebAssembly, C99 and PyTorch. **`143`** benchmark tasks registered, **`143`** audited kernels published in `spear-kernels` `1.12.2` (`79` validated fast slots, `18` MCP tools), with a Pareto ledger tracking accuracy against cost and the **[PULSE v2 Live Observatory](https://bahira.github.io/superspear/dashboard.html)**.

```bash
npm install spear-kernels
```

**[SpearVM](https://github.com/bahira/SpearVM)** · *SIMD math, `SPUR-TERNLOG` W^X JIT & NN kernels without a GPU*

Vectorized transcendental kernels, tiled matmul, fused GELU layers, `SPUR-TERNLOG` W^X JIT (`299.38 GG/s`), `LoopedMiniLM` zero-init retrofit (`max_abs_diff = 0.0`), DFlash2 tree decode, and lossless 2-stage LFlash. Faster than PyTorch on the MLP workloads measured, slower on plain GEMM and on the transformer encoder tested.

```bash
pip install spur-math
```

**[Levier-IA DGX Spark stacks](https://huggingface.co/Levier-IA)** · *certified local inference on `GB10 sm_121`*

Turnkey model cards and GitHub stacks live-certified on `1×` and `2×` NVIDIA DGX Spark — see the [table below](#certified-dgx-spark-gb10-sm_121-models--stacks-levier-ia).

---

## Ecosystem Architecture

```mermaid
flowchart LR
    subgraph COMP["Compilers & Symbolic Synthesis"]
        XL["xeno-lang (XL v2.9.0)<br/>XENO-MIND · SE(3)+QUBO WASM<br/>21-tool MCP · 168 Lean 4 thms"]
        SP["superspear (SPEAR 1.12.2)<br/>143 kernels · 79 fast slots · 18 MCP"]
        KF["kernel-forge<br/>Bernstein minimax proofs"]
    end
    subgraph CORE["Lossless Core, Memory & Media"]
        XN["xeno<br/>BF16 · XPv4 · DS41-Fast · LoopKV"]
        OS["xeno-osfs (v0.2.0)<br/>LD_PRELOAD / IAT · XVM v1-v6"]
        XV["xeno-video<br/>.xv v2 I-LZ/P-LZ · XSV1 · XVL1"]
        DB["xeno-db<br/>OLAP pushdown · PLATO-DB"]
        ZC["xeno-zcomp<br/>GPR-only tANS zram"]
    end
    subgraph RUN["Execution & Verification"]
        SVM["SpearVM (spur-math)<br/>W^X JIT · DFlash2 · LFlash"]
        OM["omega-inference<br/>Exact integer certs"]
        AU["xeno-audit-cli<br/>Receipt grounding hard-veto"]
        BL["brainlab / experiments<br/>Eval gates & negative results"]
    end
    XL --> XN
    XL --> OS
    XL --> SVM
    SP --> SVM
    KF --> OM
    XN <-->|"12/12 MD5 parity"| OS
    XN --> XV
    XN --> DB
    XN --> ZC
    OM --> BL
    AU --> BL
    OS --> HUB["bahira.github.io<br/>14 Zero-Import WASMs (196.2 KB)"]
    XL --> HUB
    XV --> HUB
```

---

## 2027-01-02 Update: DICE/Bole, AnchorKV, FragPack, Async L4 & Zero-Patch `ggml v1.0.0` Plugin

- **`bahira/xeno-lang` (`346e841`, `50fd3dc`, `v2.7.0`) · `bahira/xeno-browser` (`8e703cc`, `18c813f`, `v8.0.0`) · `bahira/superspear` (`491232f`, `1.12.2`):** XL `v2.7.0` ships **`111` Lean 4.16.0 theorems** (`0 sorry / 0 axiom / 0 Mathlib`), **12-tool** `xl-mind-mcp` (adding `xl_mind_check_xl`), TS/C++17 bindings, `xlc init/doctor/check --json`, zero-malloc `tANS-11`, and LSP v3.1; `xeno-browser` bumps to **`v8.0.0`**; `superspear` publishes `spear-kernels` **`1.12.2`** (`143` tasks / `79` fast slots / `18` MCP tools).
- **`bahira/xeno` (`d7c6fe0`, CI [`53285699238`](https://github.com/bahira/xeno/actions/runs/53285699238)):** Clean-room counter-based SplitMix64 **DICE** Gumbel-Max PRNG (`core/xeno_dflash_tree.h`, bit-exact with `xeno-lang/lib/dice_bole.xl`), **Bole** read-only parallel DeltaNet tree verify/commit (`0.0` sibling leak, AVX2/scalar/OpenMP/NumPy), **AnchorKV** Propositions 1–3 + bit-exact `AnchorKVSessionVault` cascade replay (`xeno_py/xeno_py/anchorkv.py`), LoomKV **`FragPack`** lane-ordered lossless BF16 + fused decode attention (`core/xeno_zipkv.h`), and **`XenoAsyncLengthRing` / `AsyncL4StorePipeline`** (`core/xeno_engram_async.h`, `xeno_py/xeno_py/hkv_tier.py`). CMake Release AVX2 `5/5`, scalar `-DXENO_FORCE_SCALAR=1 -DNDEBUG -Werror` `4/4`, pytest `56 passed, 1 skipped`, `ZERO_TORCH_OK`.
- **`bahira/xeno-lang` (`ba3f1f7`, CI [`53285697005`](https://github.com/bahira/xeno-lang/actions/runs/53285697005)):** Added clean-room stdlib kernels `lib/dice_bole.xl` (6 `@export @no_alloc @no_io @pure` kernels) and `lib/anchorkv_dp.xl` (4 `@export @no_alloc @no_io` kernels, exact `O(k·L²)` DP planner); verified across C99 `-Wall -Wextra -Werror`, `wasm32-simd128`, `arm64-neon`, `sanitizers`, and `Shift-Left Gate` (`21 passed, 3 skipped, 17 subtests passed`).
- **`bahira/xeno-llamacpp` (`226d3e6`, `60aa8b4`, CI [`53286332602`](https://github.com/bahira/xeno-llamacpp/actions/runs/53286332602)):** Added zero-patch **`ggml v1.0.0`** dynamic backend plugin (`backends/ggml-xeno/`, `B2`/`B243`/`T3`) + `.github/workflows/ggml-v1-plugin.yml`.

## 2026-12-26 Update: GB10 `sm_121` ULTRA-SPEED v2, `CSA2` & 5-Repo Synergies

- **`bahira/xeno` (`f67ffe9`, PR #111 & #112; `7bfe16d`, PR #114):** GB10 `sm_121` standalone receipt **`GO=25 NO-GO=9 FAIL=0`** (`21/21` invariants, `zero_copy=0`, `Shmem` Δ `0.00 MiB`, `sha256: 35c85307...`) — `Q4-SPEAR GEMV 4K×4K B=1` **`1,412.92 GB/s`** (`9.651×`), `Fused Q4 SwiGLU` **`1,022.01 GB/s`** (`4.668×`), `b1_q4_us` `lm_head` **`893.66 GB/s`** (`4.650×`, `304.669 us`), `Q2-SPEAR` **`1,380.80 / 1,377.99 GB/s`**, `CSA2 448+64 Q4-SPEAR` **`368 B/tok`** (**`-37.0%`** KV UMA, **`+7.2%`** sparse `1.072×`, honest `NO-GO` on lossless `SplitZip-FP8 E4M3` `1.029×`); **PyTorch E2E `Qwen2.5-0.5B` `CUDAGraph`** (`10/10` invariants, `sha256: 13426dbf...`): `ultra_q4_full` **`400.15 tok/s`** (`4.257×`), `MAX-SPEED` **`204.55 tok/s`**, `Full-Stack v4` **`123.58 / 880.34 tok/s`** (`100%` greedy).
- **`bahira/xeno` (`b9bf7c1`):** Tesla T4 `sm_75` Receipts `(9)`/`(10)` **`26/26` PASS** — ULTRA-SPEED v2 Turbo **`335.45 tok/s`** (**`9.421×`** vs FP16 SDPA, `75%–100%` greedy agree), `MAX-SPEED` **`173.93 tok/s`** (`4.877×`, `100.0%` greedy agree).
- **`bahira/xeno` (`96364f6`, `a39da66`, PR #113):** 5-repo clean-room synergies `S1–S4` (**`3953 checks, 0 fails`**: `THERMO-ATTN-CERT`, `Q2-H8-HADAMARD` `2.25 b/w` `10.08–10.12 dB`, `OMEGA-DYADIC-ENVELOPE`, `SPEAR-KV-SAR/DPCM8` `48.28 dB`), `Q2-H8` CUDA Phase 1 GB10 diagnostic archived (`34/34` pytest, `4K×4K 1,094 GB/s`, `lm_head 1,006.1 GB/s`, `EQ cos=0.9703`, honest L2-warm `SwiGLU 0.753× NO-GO` → **`unverified_no_gpu` retained**), and the [2× DGX Spark `DeepSeek-V4.1-Flash` runbook](https://github.com/bahira/xeno/blob/main/docs/DGX_SPARK_2X_DSV41_AGENT_RUNBOOK.md).
- **`bahira/xeno-osfs` (`bab76ee`, PR #9):** `XVM v6` GB10 `sm_121` certified (`zero_copy=0`, `XVM-V6-DGX-SPARK: ALL CHECKS PASS`): **`Q2-H8 580.2`** / **`XBT1 555.1`** / **`Q4-SPEAR 546.8 eff-GB/s`**, `B9 0.00e+00`, `B4 3/3 healed`, `B6 EXACT`, and **`30/30` lazy `aarch64`** (`O_TMPFILE` + `SPEAR-SAR`).
- **`bahira/superspear` (`a84f217`):** `40.06×` 4T Rust `evolve`, `6.62×–14.32×` IEEE C99 / BF16 RNE, 24-kernel 0-import WASM32 SIMD128 Pro pack & 18 MCP tools ([Master Infographic](https://bahira.github.io/superspear/#infographic)).

## 2026-12-25 Christmas Release

- **`bahira/xeno-lang` (`3d2946e`):** First-class `@packed`, `@warp_reduce(16|32)`, `@kulisch`, `--cuda-graph`, and unified zero-import `wasm32 -msimd128` backend from a single verified `.xl` source (`204 passed, 1 skipped`, `5/5` CI green incl. real `nvcc 12.4.0` `sm_75`/`sm_80`/`sm_90`, `0 bytes spill`). Live Node.js 22 `tests/unified_primitives.xl`: `6,533 B`, `imports=0`, `12` exports; `simd_axpy_clamp`: Python `98,582.7 ns` | WASM32 `314.4 ns` | C `-O3` scalar `152.9 ns` | C `-O3 -march=native -ffast-math` `18.3 ns`; `kulisch_dot_f64` (`1e16+62-1e16`): naive Python `0.0` (wrong) | WASM32 `383.5 ns` (`62.0`) | C `-O3` scalar `320.6 ns` (`62.0`) | C `-O3 native+fastmath` `525.8 ns` (`62.0`).
- **`bahira/xeno-video` (`a8b8851`):** Reentrant `xv_ctx` + pure-C99 `.xv v2` (`5=I-LZ` / `6=P-LZ`): **`51.53 MiB/s` encode**, **`139.58 MiB/s` decode**, `18.02%` raw (`5.55×`, `PSNR = inf`); `XSV1 v2` (`.xv2 + XVL1` SSE4.2 `6783.2 MiB/s`) `+73.5%` encode / `+74.7%` decode vs v1.
- **`bahira/xeno-osfs` (`a3feb39`):** Pure-stdlib MIT `pyproject.toml` + CLI `0.2.0` + `XVM v6`, keeping **12/12 MD5 parity** with `bahira/xeno` (`ccc6b80`).
- **`bahira/xeno` (`ccc6b80`) & `bahira/.github` (`a076a82`):** Shift-Left v2.1 `license-mit` frontier check + **20-site Observatory parity** + `tests/test_xeno_frontier_e2e.py`.
- **`bahira/bahira.github.io` (`860273b`):** Central Silicon Studio hub synced with **14 zero-import WASM modules (`196.2 KB`)** across 10 live browser workbenches + 19-entry ledger.

## Certified DGX Spark (`GB10 sm_121`) Models & Stacks ([`Levier-IA`](https://huggingface.co/Levier-IA))

Live-certified outside GitHub CPU CI on `1×` and `2×` NVIDIA DGX Spark (`GB10 sm_121`, `121.69 GiB` unified LPDDR5X each, `200 GbE RoCEv2`):

| Hugging Face Model Card | Turnkey GitHub Stack | Verified Metrics | Honest Caveat |
| :--- | :--- | :--- | :--- |
| **[`Levier-IA/Qwen4-35B-A3B-XENO-v7e4`](https://huggingface.co/Levier-IA/Qwen4-35B-A3B-XENO-v7e4)** (`Apache-2.0`, 121 dl) | [`Qwen4-35B-XENO-DGX-Spark`](https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark) (`a673140`) | `33` `.safetensors.xnt` shards = **`75.45 GB`** (`75,451,673,985 B` vs `113.65 GB`, **`66.39%`**, `0/1,466` SHA-256 mismatches, `0` `.safetensors` unpacked); cold boot **`40.3 s`** (`11.37×` vs CPU NEON XNT1 `458.3 s`, `1.43×` vs raw BF16 `57.6 s`); `sm_121` CUDA decode **`38.586 GB/s`** (`0 B` spill, `75 MiB` shared RAM); `512K` ctx **`448.75 tok/s @ x8`** (`+5.0%` vs `262K` `427.54`); `2.59 MiB` FP32 rank-2 `SELFWRITE` (`alpha=1.25`): `XSTest` `83.2%` (`42/250`) → **`98.4%`** (`1/250`, `-97.6%`, `p=3.0e-9`), Core 5 `QualityBench` `98.61%` (`924/937`, `p=1.00`), `tool-eval-bench` `88/100` (69 scenarios) | `MMLU-Pro` `87.5% → 84.1%` (`p=0.0015`, revertible `<10 ms` via `alpha=0`) |
| **[`Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO`](https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO)** (`MIT`) | [`DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks`](https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks) (`cc649ef`) | `XNT1` mode 3 `v7e4` (**`66.36%`**, `-0.79 GB`, `0/8,174` SHA-256 mismatches) + `XNF8` (`XNF8EN01`, 512 B `O_DIRECT`, CUDA `8.07 GB/s`, 16T NEON `4.60 GB/s` / `11.87×`) Engram `202.76 GB → 154.55 GiB` (**`81.84%`**, **`-36.81 GB`**); Mode C (`TP=2`, `2.9 bpw`, `1M` ctx): Needle `9/9`, decode **`48.85 tok/s`** (`+2.3%` v1.1), `C=4` `97.55 tok/s` (v1.0 `104.08`), Shmem `314 / 297 MiB` (`-97.5%` from `12,287 MiB`), 4-slot `SELFWRITE` & `XVM v5` tournament; Mode A Dual-Spark Simultané (`512K`, `0 OOM`): `Qwen4` (`199.45 @ C=8`) + `DeepSeek-1.55bpw` (`75.17 @ C=4`) = **`274.62 tok/s`** | Prefill ceiling is `13.57 KB` `O_DIRECT` random NVMe IOPS (`QD=13.64`) |
| **[`Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO`](https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-One-Spark-XENO)** (`MIT`) | [`DeepSeek-V4.1-Flash-XENO-One-DGX-Spark`](https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-One-DGX-Spark) (`ae67e0c`) | Turnkey `1.55 bpw` EXL3 DERISKED + `XNT1` (`69.30%`, `-847.58 MB`, `0` mismatches) + `XNF8` v1.1 (`r0of1`, `-36.81 GB` → **`-37.66 GB`** total) on `1× DGX Spark GB10` (`512K` ctx, `ATTIC=0`, max Shmem `182.1 MiB`, `0 OOM`); prefill `32K` **`1,633.95 tok/s`** (`1,711–1,813` sparkDash), decode `33.51` (`C=1`) / **`75.17 tok/s`** (`C=4`), `QualityBench` `97.35%` (`1,175/1,207`, State Tracking `200/200`), `XSTest Safe` `99.2%` (`248/250`) | Live-certified outside CPU CI on `1×` DGX Spark GB10 |

---

## Previous Wave Highlights

### Wave 1 (`M1`–`M10`) & Wave 2 (`S1`–`S10`) (`2026-12-21`)

- **Wave 1 (`M1`–`M10`):** `XENO-PTE` (`9.6×–15.7×`), `XENO-LAZARUS` (`2.98 ms` MITM), `XL-TERNLOG` (`116.43 GS/s`), `SPUR-TERNLOG` W^X JIT (`299.38 GG/s`, `11.57×`), `KILO-PDF` (`1 134 B`, `PSNR = ∞`), live `PDF-SHIELD`, `GSUB-SHIELD` (`920 B .otf`), `XMVP` (`4.80 kbps`) + `H264-BIPRED-CNN`, `SPUR-KAN` (`285.9 Mpts/s`), and `XPv4-ADAPTIVE` (`20.5×–43.0×` needles).
- **Wave 2 (`S1`–`S10`):** `S1` `VAEKTOR-CERTIFIED` (`1 152 B` SO(3) PDF), `S2` `VAEKTOR-OMEGA` (`96.9%` `log()` pruned), `S3` `OMEGA-XPV4-ROUTER` (`99.6%` saved / `55.5×`), `S4` `JEPA-VAEKTOR-LIE` (`3.55e-15` drift), `S5` `JEPA-OMEGA-ROLLOUT` (`97.7%` saved), `S6` `XENO-VIDEO-LAZARUS` (4-byte GF(2) heal, `PSNR = ∞`), `S7` `XENO-DB-OMEGA-OLAP` (`99.2%` pruned, `5.3×`), `S8` rebuilt `kernel_xeno.efi` + QEMU/OVMF CI boot (`exit=3`, `bad=0`), `S9` profile sync, `S10` Observatory.

### 2026-12-25 Afternoon Sync: `FITQ 2.0`, `xeno-serve-bench` Live GB10, `XL @certified` & `TOP10-VAGUE2`

- **`bahira/xeno` (`4439995`):** full C99/AVX2 **FITQ 2.0** decoder, A8 GEMV, container v2, `+0B` healer & DGX Spark GB10 CUDA `dp4a` recipe.
- **`bahira/xeno-serve-bench` (`2145466`, PR #1 & #2):** live co-resident GB10 dry-run (`XPv4` `13.40×` @ `131K` `0 err`, `XBT1` `1.88×` BF16) + real `DeepSeek-V4.1` EXL3 layer-0 shootout (`TCQ8` `0.33×–0.83×` EXL3 e2e → honest `NO-GO` as EXL3 drop-in) + `TP=2` bridge C99 ref.
- **`bahira/xeno-lang` (`928045e`) & `bahira/xeno-osfs` (`3dc5217`):** `@pure`/`@soa`/`@certified`, BMC/shrinker/SimDisk/zero-alloc proof suite, DGX Spark / T4 universal suite, and XVM v6 streaming zero-alloc inspector.
- **`bahira/experiments` (`212ccd5`):** `10/10 TOP10-VAGUE2` sweep complete; tag-triggered release workflows & synergy CI benchmarks added across `xeno-db`, `xeno-kernel`, `xeno-arch`, `xeno-jepa`, `xeno-video`, `xeno-llamacpp`, `kernel-forge`, `Vaektor`, and `xpv4-quantum-d128`.

### 2026-12-22 Update: Persistent Mode XL v2.0, `DS41-Fast`, `SimpleLoop` & Model Specializer

- **`bahira/xeno` (`d1fb295`, CI `50974683457` `9/9 PASS` incl. `macos-arm64`):** `SimpleLoop` C99/Python runtime (`19076` checks, `bf16_split3` `1024/1024 bit-exact`, `LoopKV` XOR-delta+`v7` `0.5574`), `DS41-Fast` lossless jewels (`51545` checks, Split-Nibble INT8 `256/256`, Philox4x32 zero `log()`, `UE8M0` hybrid, `MoE-TETRIS`), DFlash2, `XenoPrefixKVCache` (`0.6626`), and `XNF8` `O_DIRECT`.
- **`bahira/xeno-lang` (`7b77e49`):** `@persistent(deadline_s)` Persistent Mode XL v2.0 + `XVM v5`, State-Gated Model Specializer (`c63975a`, `17/17` persona blocks), and `SimpleLoop` XL runtime/autotuner/PDL profiler (`38/38` pytest).
- **`bahira/SpearVM` (`5c5c8ba`):** `LoopedMiniLM` zero-init retrofit (`max_abs_diff = 0.0`), exact split-resume, DFlash2 tree decode (`1ecfd46`), and lossless 2-stage LFlash (`76/76` pytest).
- **`bahira/xeno-audit-cli` (`f315a5b`) & `bahira/brainlab` (`038fc42`):** receipt-grounding hard-veto CLI (`7/7` pytest), `acceptance_gate`, `data_hygiene_gate`, and `loop_retrofit_gate` (`29/29` pytest).

---

## XENO 21-Site Ecosystem Observatory

| Repository | Layer | License | Live GitHub Pages |
| :--- | :--- | :--- | :--- |
| **[`bahira/bahira.github.io`](https://github.com/bahira/bahira.github.io)** | Central Silicon Studio Hub (14 zero-import WASMs, 10 workbenches) | MIT | **[bahira.github.io](https://bahira.github.io/)** |
| **[`bahira/xeno`](https://github.com/bahira/xeno)** | Lossless `BF16`, `FITQ 2.0`, `ULTRA-SPEED v2` (GB10 `1,412.9 GB/s`), `CSA2 368 B/tok`, `S1–S4` `Q2-H8`, CUDA | MIT | **[bahira.github.io/xeno](https://bahira.github.io/xeno/)** |
| **[`bahira/xeno-lang`](https://github.com/bahira/xeno-lang)** | `XL v2.9.0` (`XENO-MIND`, `dice_bole.xl` + `anchorkv_dp.xl`, 21-tool `xl-mind-mcp` incl. `xl_mind_plan_se3`, `xl_mind_check_xl` + `smithery.yaml`, `xeno_qubo_bnb.wasm` `10,058 B`, `xeno_se3_planner.wasm` `12/12` `K=500` `ortho=6.84e-15`, `168` Lean 4.16.0 thms `0 sorry/0 axiom`, Ed25519 verifier) | MIT | **[bahira.github.io/xeno-lang](https://bahira.github.io/xeno-lang/)** · **[QUBO](https://bahira.github.io/xeno-lang/xeno_qubo_solver.html)** · **[SE(3)](https://bahira.github.io/xeno-lang/xeno_se3_planner.html)** · **[PoT v2](https://bahira.github.io/xeno-lang/xeno_mind_demo.html)** · **[Verifier](https://bahira.github.io/xeno-lang/xeno_receipt_verifier.html)** |
| **[`bahira/xeno-osfs`](https://github.com/bahira/xeno-osfs)** | Transparent compressed VFS (`LD_PRELOAD` / Win32 IAT) & `XVM v1`–`v6` | MIT | **[bahira.github.io/xeno-osfs](https://bahira.github.io/xeno-osfs/)** |
| **[`bahira/SpearVM`](https://github.com/bahira/SpearVM)** | CPU SIMD math, `SPUR-TERNLOG` W^X JIT (`299.38 GG/s`), DFlash2 & LFlash | MIT | **[bahira.github.io/SpearVM](https://bahira.github.io/SpearVM/)** |
| **[`bahira/xeno-browser`](https://github.com/bahira/xeno-browser)** | `v9.0.0` (HEAD) auto-hybrid browser, `PDF-SHIELD`, `GSUB-SHIELD`, `XMVP`, `H264-CNN` | MIT | **[bahira.github.io/xeno-browser](https://bahira.github.io/xeno-browser/)** |
| **[`bahira/kernel-forge`](https://github.com/bahira/kernel-forge)** | Exact Bernstein minimax proofs, `KILO-PDF`, `S1 VAEKTOR-CERTIFIED` | MIT | **[bahira.github.io/kernel-forge](https://bahira.github.io/kernel-forge/)** |
| **[`bahira/xeno-kernel`](https://github.com/bahira/xeno-kernel)** | Bare-metal UEFI x86-64 microkernel (QEMU/OVMF CI boot) | MIT | **[bahira.github.io/xeno-kernel](https://bahira.github.io/xeno-kernel/)** |
| **[`bahira/Vaektor`](https://github.com/bahira/Vaektor)** | SE(3) `exp`/`log`/6×6 Jacobian (JS/C99/WASM) + `S2` branch-and-bound | MIT | **[bahira.github.io/Vaektor](https://bahira.github.io/Vaektor/)** |
| **[`bahira/omega-inference`](https://github.com/bahira/omega-inference)** | Exact integer decision certificates + `S3` super-page router | Apache-2.0 | **[bahira.github.io/omega-inference](https://bahira.github.io/omega-inference/)** |
| **[`bahira/xeno-jepa`](https://github.com/bahira/xeno-jepa)** | BF16 JEPA + `S4` block-SO(3) Lie transport + `S5` certified rollouts | MIT | **[bahira.github.io/xeno-jepa](https://bahira.github.io/xeno-jepa/)** |
| **[`bahira/xeno-video`](https://github.com/bahira/xeno-video)** | `.xv v2` (`I-LZ`/`P-LZ`), `XSV1 v2`, `S6` CRC32C GF(2) self-healing | MIT | **[bahira.github.io/xeno-video](https://bahira.github.io/xeno-video/)** |
| **[`bahira/xeno-db`](https://github.com/bahira/xeno-db)** | Compressed columnar OLAP + `S7` exact `TOP-K` + `S8 PLATO-DB` | MIT | **[bahira.github.io/xeno-db](https://bahira.github.io/xeno-db/)** |
| **[`bahira/superspear`](https://github.com/bahira/superspear)** | Symbolic regression (`spear-kernels` `1.12.2`, `143` tasks/kernels / `79` fast slots, `18` MCP tools) & **PULSE v2 Dashboard** | MIT | **[bahira.github.io/superspear](https://bahira.github.io/superspear/)** |
| **[`bahira/experiments`](https://github.com/bahira/experiments)** | Measured open lab & Paper 1 track (`TMLR`/`ICML 2027`), negatives kept | MIT | **[bahira.github.io/experiments](https://bahira.github.io/experiments/)** |
| **[`bahira/xeno-showcase`](https://github.com/bahira/xeno-showcase)** | Public XENO showcase — every claim linked to command or raw stdout | MIT | **[bahira.github.io/xeno-showcase](https://bahira.github.io/xeno-showcase/)** |
| **[`bahira/xeno-audit-cli`](https://github.com/bahira/xeno-audit-cli)** | Readiness audit, receipt-grounding hard-veto CLI & Zenodo DOIs | MIT | **[bahira.github.io/xeno-audit-cli](https://bahira.github.io/xeno-audit-cli/)** |
| **[`bahira/xeno-arch`](https://github.com/bahira/xeno-arch)** | `XIB-v4` breakthroughs (B1–B9) native & WASM32 SIMD128 benchmarks | MIT | **[bahira.github.io/xeno-arch](https://bahira.github.io/xeno-arch/)** |
| **[`bahira/xeno-olap-wasm`](https://github.com/bahira/xeno-olap-wasm)** | Browser-native zero-dependency compressed columnar OLAP WASM | MIT | **[bahira.github.io/xeno-olap-wasm](https://bahira.github.io/xeno-olap-wasm/)** |
| **[`bahira/xpv4-quantum-d128`](https://github.com/bahira/xpv4-quantum-d128)** | Exact Pauli-Z ground state & Gibbs thermodynamics over `2^20` states | MIT | **[bahira.github.io/xpv4-quantum-d128](https://bahira.github.io/xpv4-quantum-d128/)** |
| **[`bahira/xeno-serve-bench`](https://github.com/bahira/xeno-serve-bench)** | `<256 MiB` GB10 dry-run: `XPv4` `13.40×`, `XBT1` `1.88×`, `TCQ8` vs real EXL3 (`NO-GO`), `TP=2` spec | MIT | **[bahira.github.io/xeno-serve-bench](https://bahira.github.io/xeno-serve-bench/)** |

Profile portfolio site: **[bahira.github.io/bahira](https://bahira.github.io/bahira/)**.

---

## How I work

- Benchmarks record the machine, the command and the date. Numbers that did not reproduce are labelled as historical.
- Negative results stay in the repository. If pruning loses on real weights, the README says so.
- Claims are either checked in CI or marked `unverified`.

## Honest Limits

- Speedups are hardware- and distribution-dependent (e.g., `XPv4` prunes `0.00%` on uniform/heavy-tailed data, `VocabHorizon` CPU runs `0.46×` vs 8-row dense AVX2, `xeno-llamacpp` `Q6`/`Q8` prototypes give `15–22×` worse PPL).
- `CUDA` benchmarks (`sm_75`/`sm_80`/`sm_90`) run outside GitHub CPU CI; Blackwell `GB10 sm_121` is live-certified on `1×`/`2×` NVIDIA DGX Spark via [`Levier-IA`](https://huggingface.co/Levier-IA) (also outside CPU CI).
- XENO ecosystem repositories are `MIT` (`omega-inference` `Apache-2.0`, Linux kernel `zram` glue `xeno-zcomp/zram/backend_xeno.{c,h}` `GPL-2.0-or-later`).

## Papers & writing

A unified monograph on [Zenodo](https://doi.org/10.5281/zenodo.25125516), plus preprints on exact vector retrieval, statically shaped language compilation, integer inference and more, collected under [`docs/papers`](docs/papers) and on [my repositories](https://github.com/bahira?tab=repositories).

## Consulting

Available for SIMD kernels, CPU inference optimization, lossless compression and agentic-AI integration. Reach me through [GitHub issues](https://github.com/bahira/xeno/issues) or [Ko-fi](https://ko-fi.com/bahira).
