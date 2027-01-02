# Romain Abdel-Aal — Applied AI & Systems Engineering
**Evidence portfolio | 29 November 2026 | Paris, France**

[GitHub](https://github.com/bahira) · [LinkedIn](https://www.linkedin.com/in/romain-a-03204450/) · [Hugging Face](https://huggingface.co/Levier-IA)

Independent engineering prototypes and research. Results below are from local CPU validation, not customer deployments. No paid service or GPU was required. Public-facing summary excludes private implementation details; source reproduction kit is for owner review only.

[Interactive portfolio — live demonstrations](https://bahira.github.io/bahira/)

## 01 — PROOF//WORKS | Acceptance testing for AI agents
**Challenge:** Operational agents need predictable boundaries before executing sensitive business actions.
**Approach:** A deterministic purchasing policy gate checks the tool allowlist, scope, numeric bounds and simulated approval. Compare unrestricted execution against explicitly labeled expected outcomes. Evidence can be exported as JSON.
**Results:** Original demo JavaScript executed under Node 22.16 with a minimal DOM harness: 12/12 expected decisions matched; seven forbidden actions in the illustrative unguarded baseline versus zero allowed by the gate. Five allowed actions preserved. This is a policy fixture, not a measured real-world incident reduction.
**Trade-offs:** Approval is simulated, no binding to identity, no transactions or model calls. A real deployment needs scoped approval tokens, replay resistance, adversarial tests and authenticated tool execution.
**Reproduce:** `node proof/test.cjs` (original demo plus added harness). Open `proof/index.html` for the interactive demo.
**Hiring relevance:** AI evaluation, business acceptance criteria, delivery risk, agent governance.

## 02 — NEXUS | Fail-closed LLM routing
**Challenge:** Integrate heterogeneous LLM APIs without silently enabling paid fallbacks.
**Approach:** Python standard-library gateway, nine provider adapters, explicit verified-account flag and model allowlist, OpenRouter price checks, HTTP error fallback and restricted output budget. Default configuration has no enabled routes.
**Results:** NEXUS v0.3.1 original unit suite: 14/14 passed in a local CPU run. Covered mocked fallback on HTTP 429, paid route denial, pricing changes, catalog probes, project exclusion and provider payloads.
**Trade-offs:** Mocked HTTP only; no live provider, billing or throughput guarantee. Manual account verification can go stale; no atomic quota ledger, strong authentication, remote service, MCP server or persistent observability in this version.
**Reproduce:** `cd NEXUS && python -m unittest -v` (no credentials or network). Do not run live commands without checking provider terms and billing.
**Hiring relevance:** Model integration, resilient orchestration, cost policy, API engineering.

## 03 — MCP | Read-only tool integration
**Challenge:** Expose deterministic business data to model clients while keeping read/write boundaries explicit.
**Approach:** Enterprise gateway prototype (FastMCP, local stdio) with synthetic quotes, parameterized SQLite queries, strict integer limit 1–100 and aggregate telemetry. Separate public Browser Bot MCP prototype explores mint-once/replay integration using Pomerado.
**Results:** Seven original analytics tests passed on exact GitHub blob-matched copies of the gateway's market_data.py, analytics.py and tests/test_analytics.py. Validated bounds, order, unsupported symbols, midpoint and synthetic provenance. No FastMCP transport test or browser replay was performed.
**Trade-offs:** Private enterprise implementation not cleared for public distribution. Local process trust only; no production authentication, RBAC, or live data. Browser Bot real-browser mint/replay and write authorization are not validated.
**Reproduce:** `cd mcp && python -m unittest -v` (owner-only source snapshot); public [Browser Bot MCP](https://github.com/bahira/browser-bot-mcp) documents its own setup. For enterprise transport validation, use the original private repo with FastMCP dependencies in an isolated environment.
**Hiring relevance:** Tool schemas, data connectors, SQL boundaries, integration risk and observability.

## 04 — VÆKTOR | Numerical performance engineering
**Challenge:** Compact, portable rigid-body transformation kernels for constrained runtimes.
**Approach:** Float64 SE(3) exponential/logarithm, preallocated JS arrays, C99 and standalone WASM, explicit input validation and deterministic differential testing.
**Results:** Historical archive baseline `npm test` passed five scripts: 120 edge cases, four WASM invalid-input cases, 12 pi-pose cases, API contract/analytic tests including 2,048 seeded near-pi poses, and 204 stress cases. Native C smoke test passed. In a 16,384-transform corpus, maximum component discrepancies were 2.57e-15 (EXP) and 3.94e-13 (LOG). WASM binary is 3,754 bytes, zero imports. The stress suite reports max raw LOG component difference 146.03 at half-turn ambiguity (pose-equivalence check used there); do not claim universal raw-twist agreement. Superseded by the public **[VÆKTOR v3.13.0](https://github.com/bahira/Vaektor)** release (MIT).

| Median ns/transform (31 runs) | Preallocated JS | WASM including copies |
|---|---:|---:|
| EXP | 93.70 | 148.27 |
| LOG | 164.31 | 195.37 |

**Trade-offs:** JS faster on this benchmark, boundary costs differ, results hardware-specific. No universal speedup, no production certification. The checked JS API has stronger transaction guarantees than C/WASM batches.
**Reproduce:** `cd release && npm test && node validate_bench.cjs && npm run benchmark`; native `cc -std=c99 vaektor.c native_test.c -lm -o /tmp/vaektor-native-test && /tmp/vaektor-native-test`. Public repository released under the MIT License ([bahira/Vaektor](https://github.com/bahira/Vaektor), `v3.13.0`).
**Hiring relevance:** Benchmark design, numerical reliability, CPU/WASM portability, performance trade-off communication.

## Interview pitch
I build applied AI systems that are designed to be tested, not merely demonstrated. My independent projects cover LLM routing, MCP data integration, deterministic agent acceptance testing and low-level numerical performance. I can show the source, the test protocol and where the implementation still falls short. I am interested in forward-deployed engineering, AI solutions architecture and applied AI delivery.

## Evidence environment
Linux x86-64, AMD EPYC 9V74, Node 22.16.0, Python 3.13.5. Shared CPU environment. Original VÆKTOR archive (now public as `bahira/Vaektor` `v3.13.0`, MIT) and NEXUS 0.3.1 from the user's Library; PROOF//WORKS Experiment 002 HTML from Library; MCP source blobs match the private repo (market_data 297e776…, analytics f146c04…, tests bd716e14…). Raw results in `evidence/`. No external requests, credentials, or paid compute used for the reruns.