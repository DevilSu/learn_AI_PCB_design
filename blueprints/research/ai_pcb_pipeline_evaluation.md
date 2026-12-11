# <span style="color: #88C0D0;">**AI-Driven PCB Design Pipeline Evaluation (Dec 2026)**</span>

### <span style="color: #81A1C1;">**Filename:** `ai_pcb_pipeline_evaluation.md`</span>

| <span style="color: #EBCB8B;">**Field**</span> | <span style="color: #EBCB8B;">**Details**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**Author**</span> | devilsu |
| <span style="color: #EBCB8B;">**Created**</span> | 2026-12-08 19:12 PST |
| <span style="color: #EBCB8B;">**Modified**</span> | 2026-12-09 19:39 PST |
| <span style="color: #EBCB8B;">**Version**</span> | v1.1.0 |
| <span style="color: #EBCB8B;">**Status**</span> | <span style="color: #A3BE8C;">**Completed & Decisions Locked (2026-12-09)**</span> |
| <span style="color: #EBCB8B;">**Subject Under Review**</span> | `KiCad` + [`BackplaneWorks/Backplane`](https://github.com/BackplaneWorks/Backplane) + [`pcbparts.dev`](https://pcbparts.dev/) MCP |
| <span style="color: #EBCB8B;">**Baseline Compared Against**</span> | Local [open_source_ai_pcb_comparison.md](open_source_ai_pcb_comparison.md) (Nov 2026) & upcoming `mic_arr_v2` (`8-mic` arm / `64-mic` `3.84 MHz` PDM array) |
| <span style="color: #EBCB8B;">**Evidence Basis**</span> | Live GitHub API metrics, upstream READMEs/release assets, Ubuntu 26.04 `apt`/PPA check (`ppa:kicad/kicad-10.0-releases` live for `resolute`), and Dec 2026 ecosystem survey |

---

## <span style="color: #88C0D0;">**Table of Contents**</span>
- [<span style="color: #88C0D0;">**1. Executive Verdict: Is `KiCad + Backplane + pcbparts.dev` the Best Combo?**</span>](#1-executive-verdict-is-kicad--backplane--pcbpartsdev-the-best-combo)
- [<span style="color: #88C0D0;">**2. Deep-Dive Audit of the Recommended Trio**</span>](#2-deep-dive-audit-of-the-recommended-trio)
  - [<span style="color: #81A1C1;">2.1 `BackplaneWorks/Backplane` + `Backplane_KiCad` + `KiStack`</span>](#21-backplaneworksbackplane--backplane_kicad--kistack)
  - [<span style="color: #81A1C1;">2.2 `pcbparts.dev` (`Averyy/pcbparts-mcp`)</span>](#22-pcbpartsdev-averyypcbparts-mcp)
  - [<span style="color: #81A1C1;">2.3 KiCad 9 vs. KiCad 10 on Ubuntu 26.04</span>](#23-kicad-9-vs-kicad-10-on-ubuntu-2604)
- [<span style="color: #88C0D0;">**3. Late-2026 AI PCB Ecosystem Comparison Matrix**</span>](#3-late-2026-ai-pcb-ecosystem-comparison-matrix)
- [<span style="color: #88C0D0;">**4. What Is Actually the Best Pipeline Today?**</span>](#4-what-is-actually-the-best-pipeline-today)
  - [<span style="color: #81A1C1;">4.1 The Best-in-Class 6-Layer Open-Source Agentic Pipeline</span>](#41-the-best-in-class-6-layer-open-source-agentic-pipeline)
  - [<span style="color: #81A1C1;">4.2 Best Pipeline by Use Case</span>](#42-best-pipeline-by-use-case)
- [<span style="color: #88C0D0;">**5. Direct Delta vs. Initial Nov 2026 `learn_AI_PCB_design` Plan**</span>](#5-direct-delta-vs-initial-nov-2026-learn_ai_pcb_design-plan)
- [<span style="color: #88C0D0;">**6. Action Plan & Locked Architectural Decisions**</span>](#6-action-plan--locked-architectural-decisions)
  - [<span style="color: #81A1C1;">6.1 Recommended Rollout Sequence</span>](#61-recommended-rollout-sequence)
  - [<span style="color: #81A1C1;">6.2 Locked Architectural Sign-Off (`2026-12-09`)</span>](#62-locked-architectural-sign-off-2026-12-09)

---

## <span style="color: #88C0D0;">**1. Executive Verdict: Is `KiCad + Backplane + pcbparts.dev` the Best Combo?**</span>

<span style="color: #EBCB8B;">**Short answer: The recommendation is about 75% right — it spots two genuinely top-tier tools — but misses two critical nuances.**</span>

1. <span style="color: #EBCB8B;">**`pcbparts.dev` MCP (`Averyy/pcbparts-mcp`) is an immediate `9.5/10` must-adopt**</span> with zero lock-in. It natively supports <span style="color: #EBCB8B;">**Google Antigravity**</span>, requires zero API keys, is MIT-licensed and self-hostable, and directly solves the single worst LLM failure mode in PCB design (hallucinated, out-of-stock, or high-fee parts).
2. <span style="color: #EBCB8B;">**`BackplaneWorks/Backplane` is currently the strongest open-source visual human-in-the-loop review workspace for KiCad**</span>, and its `Backplane_KiCad` fork cleverly unlocks <span style="color: #EBCB8B;">**schematic + board IPC APIs**</span> ahead of KiCad 11. However, it is a fast-moving, 3-month-old outer-shell desktop app running a <span style="color: #EBCB8B;">**`KiCad 10.99` nightly fork**</span> — great for interactive one-off boards, <span style="color: #EBCB8B;">**not**</span> the cleanest sole authoring engine for mathematically repetitive arrays (like a `64-mic` acoustic array) and <span style="color: #EBCB8B;">**not**</span> a replacement for automated electrical review or algorithmic routing.
3. <span style="color: #EBCB8B;">**The list omits the single highest-value late-2026 open-source addition for board reliability: [`aklofas/kicad-happy`](https://github.com/aklofas/kicad-happy)**</span> (`1,955` stars, MIT, native Antigravity support), which performs real electrical physics audits (power-tree tracing, buck/LDO feedback-divider voltage math, RC cutoffs, ESD connector coverage, EMC pre-compliance, and SPICE checks) that geometric DRC (`kicad-cli`) never catches.

| <span style="color: #EBCB8B;">**Component in Recommended Trio**</span> | <span style="color: #EBCB8B;">**Score**</span> | <span style="color: #EBCB8B;">**Verdict**</span> | <span style="color: #EBCB8B;">**Bottom Line**</span> |
| :--- | :---: | :--- | :--- |
| <span style="color: #EBCB8B;">**KiCad (`10.x` or `9.0.8`)**</span> | `9.5/10` | <span style="color: #A3BE8C;">**Mandatory Core**</span> | Undisputed open-source EDA foundation; plain-text S-expressions, `kicad-cli`, IPC API, STEP 3D export. |
| <span style="color: #EBCB8B;">**`pcbparts.dev` MCP**</span> | `9.5/10` | <span style="color: #A3BE8C;">**Adopt Immediately**</span> | Zero-lock-in HTTP MCP for JLCPCB Basic/Preferred parts, live Mouser/DigiKey stock, lifecycle, footprints, ~470 reference boards, and 46 design-rule files. |
| <span style="color: #EBCB8B;">**`Backplane` (`+ Backplane_KiCad + KiStack`)**</span> | `7.5/10` | <span style="color: #EBCB8B;">**Conditional Visual Workspace**</span> | Unmatched interactive 2D/3D/schematic viewer + click-to-pin review + schematic IPC; watch `10.99` file-format lock, 3-month-old churn, and outer-IDE overlap with Antigravity. |

> [!IMPORTANT]
> **Core Engineering Reality in Late 2026:** No single tool owns the entire PCB lifecycle cleanly. The best real-world pipeline is **layered**:
> - **Parts & Datasheets:** `pcbparts.dev` MCP + PDF datasheet Human Gate 1
> - **Authoring:** Code-first parametric generation (for arrays/repetitive hardware) **or** IPC/MCP/Backplane (for interactive one-off boards)
> - **Routing:** Human critical clocks/power/GND planes + algorithmic autorouting (`Freerouting` CPU / `OrthoRoute` CUDA GPU / `DeepPCB`)
> - **Verification:** `kicad-cli` ERC/DRC + **`aklofas/kicad-happy`** physics/EMC review + 3D/2D visual audit + `KiBot` JLCPCB packaging

---

## <span style="color: #88C0D0;">**2. Deep-Dive Audit of the Recommended Trio**</span>

### <span style="color: #81A1C1;">**2.1 `BackplaneWorks/Backplane` + `Backplane_KiCad` + `KiStack`**</span>

<span style="color: #EBCB8B;">**Verified GitHub snapshot (`2026-12-08`):**</span>

| <span style="color: #EBCB8B;">**Repository**</span> | <span style="color: #EBCB8B;">**Stars**</span> | <span style="color: #EBCB8B;">**Forks**</span> | <span style="color: #EBCB8B;">**Open Issues**</span> | <span style="color: #EBCB8B;">**Language**</span> | <span style="color: #EBCB8B;">**License**</span> | <span style="color: #EBCB8B;">**Created**</span> | <span style="color: #EBCB8B;">**Last Push**</span> |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: | :---: |
| [`BackplaneWorks/Backplane`](https://github.com/BackplaneWorks/Backplane) | `1,382` | `116` | `76` | Rust (+ Bun hub / GPUI) | MIT | `2026-09-06` | `2026-12-09` |
| [`BackplaneWorks/Backplane_KiCad`](https://github.com/BackplaneWorks/Backplane_KiCad) | `20` | `11` | `20` | C++ (KiCad fork) | GPL-3.0 | `2026-09-08` | `2026-12-08` |
| [`BackplaneWorks/kistack`](https://github.com/BackplaneWorks/kistack) | `437` | `30` | `3` | Python (Agent Skills) | Custom / NOASSERTION | `2026-08-24` | `2026-12-02` |
| [`BackplaneWorks/Backplane_KiCad_Library`](https://github.com/BackplaneWorks/Backplane_KiCad_Library) | `10` | `1` | `0` | Python | None | `2026-10-26` | `2026-11-17` |

#### <span style="color: #8FBCBB;">**2.1.1 What Backplane Actually Does Well**</span>

- <span style="color: #EBCB8B;">**Solves KiCad 9/10's #1 API Gap:**</span> Upstream KiCad 9 and KiCad 10 shipped the new Protobuf/NNG IPC API primarily for the <span style="color: #EBCB8B;">**GUI PCB Editor**</span>, deferring headless and schematic IPC support (`kicad-cli api-server`) toward <span style="color: #EBCB8B;">**KiCad 11**</span>. `Backplane_KiCad` backports/implements <span style="color: #EBCB8B;">**both board and schematic IPC APIs**</span>, letting agents edit schematics and PCBs through KiCad's own engine instead of fragile raw S-expression regex edits.
- <span style="color: #EBCB8B;">**No Source Compile Required on Linux:**</span> Contrary to common fears about KiCad forks, `Backplane_KiCad` publishes pre-built Linux `x86_64` release tarballs (latest: `backplane-kicad-v10.99.0-bp.13.5`, published `2026-11-21`, alongside KiCad `10.0.6` libraries) and Backplane installs cleanly into `~/.local/share/backplane` without clobbering system `apt` KiCad.
- <span style="color: #EBCB8B;">**Best-in-Class Human-in-the-Loop Visual Review:**</span> As agents edit files, Backplane renders live synced <span style="color: #EBCB8B;">**schematic, PCB, 3D WebGL, and mechanical (`STEP` via native OpenCASCADE `step2glb`, FreeCAD, SolidCraft)**</span> views. You can cross-probe a pad/net, compare design checkpoints by sheet and layer, and click directly on a part to pin a review comment for the agent.
- <span style="color: #EBCB8B;">**Multi-Agent Orchestration (Includes Antigravity):**</span> Supports spawning Claude Code, Codex, Grok, OpenCode, and <span style="color: #EBCB8B;">**Google Antigravity**</span> inside threads, with Git worktrees, bundled `KiStack` skills (schematic, layout, footprints, BOM, Gerber checks), and phone/browser pairing over Tailscale.

#### <span style="color: #8FBCBB;">**2.1.2 Real Risks & Trade-Offs**</span>

1. <span style="color: #EBCB8B;">**KiCad `10.99` Fork File-Format Risk:**</span> `Backplane_KiCad` is built on `v10.99.0` (the KiCad 11 development branch). Any `.kicad_sch` or `.kicad_pcb` saved by `10.99` can introduce schema tokens that <span style="color: #EBCB8B;">**will not open in stock `KiCad 9.0.8` or `KiCad 10.0.x`**</span>. Once upstream KiCad 11 ships native headless + schematic IPC, this fork becomes technical debt to migrate off.
2. <span style="color: #EBCB8B;">**Outer-Shell Harness Overlap with Antigravity:**</span> Backplane is a heavy desktop super-app (Rust GPUI desktop client + embedded Chromium CEF runtime + Bun daemon + `systemd-run --user --scope` sandboxing + mobile apps). Instead of plugging *into* Antigravity as a lightweight MCP server, Backplane wants to <span style="color: #EBCB8B;">**replace your workspace shell**</span> and launch Antigravity/Claude inside Backplane. *(Standalone `--mcp-serve` and `--mcp-bridge` modes are under development in open PRs `#2248` and `#2251`.)*
3. <span style="color: #EBCB8B;">**Bleeding-Edge Churn (3 Months Old):**</span> Created in September 2026 with `76` open issues and rapid breaking jumps (`0.14` -> `0.15` -> `0.16`), including Linux browser unix-socket permission quirks (`#2228`), systemd `OOMPolicy` edge cases, and MCP session drops (`#2240`, `#2243`).
4. <span style="color: #EBCB8B;">**Sequential Agent IPC Is Weak for Large Parametric Arrays:**</span> Calling IPC tools sequentially to place `64` MEMS mics, `64` acoustic port keepouts, and `128` decoupling capacitors at polar/Cartesian coordinates is token-heavy, slow, and prone to drift compared to a 40-line deterministic Python (`pcbnew`/`kipy`) script.
5. <span style="color: #EBCB8B;">**No Built-In Autorouter:**</span> Backplane does not solve high-density trace routing itself; you still rely on `Freerouting`, `OrthoRoute`, or manual KiCad push-and-shove routing.

### <span style="color: #81A1C1;">**2.2 `pcbparts.dev` (`Averyy/pcbparts-mcp`)**</span>

<span style="color: #EBCB8B;">**Verified GitHub snapshot (`2026-12-08`):**</span> `164` stars, `16` forks, `0` open issues, Python, <span style="color: #EBCB8B;">**MIT license**</span>, created `2026-01-24`, pushed `2026-12-08`.

`pcbparts.dev` hits the exact sweet spot of an MCP server: <span style="color: #EBCB8B;">**narrow domain, high leverage, zero lock-in, open source.**</span> It exposes <span style="color: #EBCB8B;">**17 targeted tools**</span> over stateless Streamable HTTP (`https://pcbparts.dev/mcp`) with <span style="color: #EBCB8B;">**no API key required**</span>:

| <span style="color: #EBCB8B;">**Category**</span> | <span style="color: #EBCB8B;">**Tools**</span> | <span style="color: #EBCB8B;">**Concrete Value for Your Projects**</span> |
| :--- | :--- | :--- |
| <span style="color: #EBCB8B;">**JLCPCB / LCSC Parametric & Stock**</span> | `jlc_search`, `jlc_stock_check`, `jlc_stock_history`, `jlc_get_part`, `jlc_get_parts`, `jlc_find_alternatives`, `jlc_search_help` | Natural-language spec search over `650K+` daily snapshot parts + `7M+` live catalog; ranks <span style="color: #EBCB8B;">**JLCPCB Basic & Preferred**</span> parts first (`library_type="no_fee"` avoids the ~\$3/part extended feeder fee); batch-checks up to `50` BOM lines at once; flags chronic low-stock history. |
| <span style="color: #EBCB8B;">**Multi-Distributor & Lifecycle**</span> | `mouser_get_part`, `digikey_get_part`, `part_lifecycle` | Checks Mouser/DigiKey stock, pricing, datasheets, and screens up to `50` MPNs for `Active` / `NRND` / `Last Time Buy` / `Obsolete` status before you commit a footprint. |
| <span style="color: #EBCB8B;">**Pinouts & KiCad CAD**</span> | `jlc_get_pinout`, `cse_search`, `cse_get_kicad` | Returns EasyEDA symbol pinouts + footprint pads (`footprint=true`) and downloads SamacSys KiCad symbols/footprints directly. |
| <span style="color: #EBCB8B;">**Reference Designs & Rules**</span> | `board_search`, `board_get`, `sensor_recommend`, `get_design_rules` | Queries ~`470` real open-source boards (including Espressif DevKits) to see consensus decoupling/crystal/pull-up wiring for an IC, plus `1,600+` sensors and `46` curated EMC/power/interface design-rule docs. |

<span style="color: #EBCB8B;">**Native Google Antigravity Setup (`~/.gemini/config/mcp_config.json`):**</span>

```json
{
  "mcpServers": {
    "pcbparts": {
      "serverUrl": "https://pcbparts.dev/mcp"
    }
  }
}
```

> [!NOTE]
> **Operational Caveats for `pcbparts.dev`:** `jlc_search` queries a daily snapshot (`>= 10` in stock), so always run `jlc_stock_check` or `jlc_get_part(..., live=true)` right before ordering PCBA. Always retain Human Gate 1 PDF datasheet verification against mirrored/rotated EasyEDA footprints. Hosted `pcbparts.dev` allows `300 req/min` per IP (`300` Mouser/DigiKey lookups/day/IP) with 30-day private logs, and can be self-hosted via Docker/`uv` anytime if needed.

### <span style="color: #81A1C1;">**2.3 KiCad 9 vs. KiCad 10 on Ubuntu 26.04**</span>

A read-only check on this workstation confirmed <span style="color: #EBCB8B;">**KiCad is not installed yet**</span>, Ubuntu 26.04 `universe` carries `kicad 9.0.8+dfsg-1`, and the official <span style="color: #EBCB8B;">**KiCad 10**</span> PPA (`ppa:kicad/kicad-10.0-releases`, released March 2026, currently `10.0.6`) publishes native packages for Ubuntu 26.04 (`resolute`, verified `HTTP 200`), providing:

- <span style="color: #EBCB8B;">**Assembly variants**</span> (built-in DNP/field overrides — ideal for building `8-mic` test vs. `64-mic` populated variants from one design).
- <span style="color: #EBCB8B;">**Optimized STEP-only official 3D libraries**</span> (cleaner `.step` handoff to `build123d` mechanical enclosures).
- <span style="color: #EBCB8B;">**Direct compatibility with KiCad 10-era tools**</span> (`mixelpixx/KiCAD-MCP-Server` v2.10, `aklofas/kicad-happy`, `diodeinc/pcb` Zener).
- *(Desktop tip: on Ubuntu 26.04, prefer an X11 session over Wayland when running the interactive KiCad GUI to avoid canvas/toolbar focus bugs; headless `kicad-cli` runs identically on both.)*

---

## <span style="color: #88C0D0;">**3. Late-2026 AI PCB Ecosystem Comparison Matrix**</span>

Every GitHub metric below was queried live on `2026-12-08`.

| <span style="color: #EBCB8B;">**Tool / Stack**</span> | <span style="color: #EBCB8B;">**Verified Metrics (Dec 8, 2026)**</span> | <span style="color: #EBCB8B;">**License / Cost**</span> | <span style="color: #EBCB8B;">**KiCad Version**</span> | <span style="color: #EBCB8B;">**Core Superpower**</span> | <span style="color: #EBCB8B;">**Primary Weakness**</span> |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <span style="color: #EBCB8B;">**`Backplane` + `Backplane_KiCad` + `KiStack`**</span> | `1,382` stars (`Backplane`) / `437` stars (`kistack`), pushed `2026-12-09` | MIT (`Backplane`) / GPL-3.0 (fork) — Free | Bundled `10.99` fork | Live synced 2D/3D/schematic/STEP viewers, click-to-pin review, Git checkpoints, board + schematic IPC | Fork file-format drift vs. stock KiCad 9/10; heavy desktop shell overlaps Antigravity; 3-month-old churn |
| <span style="color: #EBCB8B;">**`pcbparts.dev` (`Averyy/pcbparts-mcp`)**</span> | `164` stars, `0` open issues, pushed `2026-12-08` | MIT — Free hosted or self-host | Any | Best parts/stock/lifecycle/reference-board MCP; native Antigravity config | Sourcing/rules only (does not edit schematics or PCBs); still verify PDF pinouts |
| <span style="color: #EBCB8B;">**`aklofas/kicad-happy`**</span> | `1,955` stars, pushed `2026-12-09` | MIT — Free | KiCad 8 / 9 / 10 | Deep automated electrical review: power trees, divider voltage math, RC filters, ESD ratios, EMC, SPICE; <span style="color: #EBCB8B;">**native Antigravity support**</span> | Review/audit skills only (does not author or route boards) |
| <span style="color: #EBCB8B;">**`mixelpixx/KiCAD-MCP-Server`**</span> | `3,851` stars, pushed `2026-12-07` | MIT — Free | Stock KiCad 9 & 10 | `263` MCP tools (lazy 37-tool core), schematic legibility check, variants, Freerouting, JLCPCB search — plugs directly into Antigravity | Chatty sequential MCP calls for `N`-channel arrays; SWIG + experimental IPC mix |
| <span style="color: #EBCB8B;">**`Orchis-ai-LLC/Konnect-EDA`**</span> | Successor to `mixelpixx/Konnect` (beta) | Closed source (Free hobby; paid business) | Stock KiCad 10 | Single Rust binary native KiCad 10 IPC plugin (`228` tools, local-only, no SWIG, no KiCad fork) | Closed source; requires live KiCad 10 GUI IPC; less suited for pure headless scripts |
| <span style="color: #EBCB8B;">**Python Parametric KiCad (`pcbnew`/`kipy` + `kiutils` + `KiBot`)**</span> | `KiBot` `768` stars (`2026-12-01`); `circuit-synth` `300` stars (Mar 2026); `kicad-sch-api` `58` stars (Dec 2025) | MIT / AGPL-3.0 — Free | Stock KiCad 9 & 10 | <span style="color: #EBCB8B;">**Unbeatable for parametric geometry**</span> (exact `mm`/polar mic spacing, acoustic port keepouts, stitching vias, deterministic `RULE-EVID-001` builds) | `kicad-sch-api` & `circuit-synth` maintenance slowed since early 2026; pair with `KiCAD-MCP-Server` for schematic sheets |
| <span style="color: #EBCB8B;">**`diodeinc/pcb` (Zener)**</span> | `543` stars, Rust, pushed `2026-12-06` | MIT — Free CLI | Stock KiCad 10 | Clean Starlark Hardware-as-Code (`.zen`) compiling directly to KiCad 10 layouts; backed by Diode Computers | Requires KiCad 10; code-first (skips traditional schematic sheets); smaller package registry than KiCad stock |
| <span style="color: #EBCB8B;">**`atopile/atopile`**</span> | `4,144` stars, pushed `2026-10-14` | MIT — Free | KiCad 9 / 10 | Mature `.ato` constraint solver (`V_out = 3.3V +/- 5%`), auto passive selection, clean Git diffs | Python version constraints can clash with Ubuntu 26.04 `Python 3.14`; skips human-readable `.kicad_sch` sheets |
| <span style="color: #EBCB8B;">**`tscircuit/tscircuit`**</span> | `3,151` stars, pushed `2026-12-07` | MIT — Free | Exports KiCad | TypeScript/React (`.tsx`) circuits with instant browser 2D/3D preview, WASM `ngspice`, built-in autorouter | Requires Node.js/TS stack; less natural integration with native KiCad `pcbnew` / `KiBot` engineering flows |
| <span style="color: #EBCB8B;">**Autorouters: `Freerouting` / `OrthoRoute` / `DeepPCB` / `Quilter`**</span> | `Freerouting` `2,342` stars (`2026-12-08`); `OrthoRoute` `437` stars (`2026-10-21`) | GPL/MIT (local) vs. Paid Cloud (`DeepPCB` / `Quilter`) | KiCad 9 / 10 | Offloads geometric maze-solving LLMs fail at: `Freerouting` (2–4L), `OrthoRoute` (NVIDIA CUDA GPU for dense buses/BGAs) | Never trust blind autorouting on clock trees, analog returns, or switching loops — route critical nets first |
| <span style="color: #EBCB8B;">**Browser Prompt-to-Board (`Flux.ai`, `Cherry Blossom`, `Trace`)**</span> | Commercial SaaS | Paid / Freemium | Partial export | Fastest zero-setup prompt -> prototype board for simple MCU breakouts | Vendor lock-in, weak parametric array precision, frequent decoupling/silkscreen/thermal oversights |

---

## <span style="color: #88C0D0;">**4. What Is Actually the Best Pipeline Today?**</span>

### <span style="color: #81A1C1;">**4.1 The Best-in-Class 6-Layer Open-Source Agentic Pipeline**</span>

Experienced hardware engineers split the pipeline into <span style="color: #EBCB8B;">**six cleanly decoupled layers**</span> so every layer uses the tool mathematically strongest at that job — with <span style="color: #EBCB8B;">**native KiCad 10 files as the universal single source of truth**</span>:

```mermaid
flowchart TD
    REQ["1. Blueprint & Constraints<br/>(ARCHITECTURE.md + Stackup + Mechanical Envelopes)"]

    subgraph L1 ["2. Parts, Stock & Datasheet Gate (Anti-Hallucination)"]
        MCP_PARTS["pcbparts.dev MCP<br/>(JLCPCB Basic/Preferred, Mouser/DigiKey Lifecycle, 470 Ref Boards)"]
        GATE1{"Human Gate 1:<br/>Verify PDF Pinout & Footprint"}
    end

    subgraph L2 ["3. Hybrid Authoring Engine"]
        MCP_SCH["KiCAD-MCP-Server<br/>(Readable .kicad_sch Sheets & Interactive Edits)"]
        CODE["Python pcbnew / kipy Scripts<br/>(Exact Parametric Array Geometry & Keepouts)"]
    end

    KICAD["Native KiCad 10 Project<br/>(.kicad_pro + .kicad_sch + .kicad_pcb)"]

    subgraph L3 ["4. Physical Routing & Copper Planes"]
        CRIT["Critical Nets First<br/>(PDM_CLK, LDO/Buck Loops, Solid GND Plane)"]
        AUTO["Algorithmic Autorouter<br/>(Freerouting CPU now / OrthoRoute CUDA GPU later)"]
    end

    subgraph L4 ["5. Automated Electrical, Mechanical & Visual Audit"]
        CLI["kicad-cli Headless<br/>(ERC JSON + DRC JSON + 3D PNG + STEP)"]
        HAPPY["aklofas/kicad-happy Skills<br/>(Power Tree, Divider Math, ESD, EMC, SPICE)"]
        GATE2{"Human Gate 2:<br/>3D Fit (build123d STEP) & Review"}
    end

    FAB["6. Turnkey Fab Packaging<br/>(KiBot: JLCPCB Gerbers + BOM + Rotated CPL + iBOM)"]

    REQ --> MCP_PARTS --> GATE1
    GATE1 -->|"Approved BOM_CONNECTIONS.md"| MCP_SCH
    GATE1 -->|"Approved BOM_CONNECTIONS.md"| CODE
    MCP_SCH --> KICAD
    CODE --> KICAD
    KICAD --> CRIT --> AUTO --> KICAD
    KICAD --> CLI
    KICAD --> HAPPY
    CLI --> GATE2
    HAPPY --> GATE2
    GATE2 -->|"Fix Layout / Rules"| KICAD
    GATE2 -->|"Sign-Off"| FAB
```

### <span style="color: #81A1C1;">**4.2 Best Pipeline by Use Case**</span>

- <span style="color: #EBCB8B;">**Use Case 1 (`mic_arr_v2` Stage 3: `8-mic` Test Arm -> `64-mic` Array + `build123d` CAD):**</span> Native <span style="color: #EBCB8B;">**KiCad 10**</span> (`ppa:kicad/kicad-10.0-releases`) + `pcbparts.dev` MCP + `KiCAD-MCP-Server` + Python parametric layout (`pcbnew`/`kipy`) + `Freerouting` (with CUDA `OrthoRoute` on standby for dense `64-mic` buses) + `aklofas/kicad-happy` + `KiBot`. Deterministic Python coordinates generate all `8` or `64` mic channels, acoustic port keepouts, and mounting holes in `< 2 s` while exporting an exact STEP/JSON geometry contract to `build123d`, and `pcbparts.dev` (`library_type="no_fee"`) avoids \$3/part extended feeder fees.
- <span style="color: #EBCB8B;">**Use Case 2 (`learn_AI_PCB_design`: `pcb_breadboard`, `led_array`, `buck_12v_to_5v`):**</span> Uses the exact same unified <span style="color: #EBCB8B;">**KiCad 10 + `KiCAD-MCP-Server` + Python `pcbnew`/`kipy` + `pcbparts.dev` + `kicad-happy` + `KiBot`**</span> stack without `10.99` fork schema drift—validating pure mechanical/PTH generation on `pcb_breadboard`, parametric placement + `Freerouting` + CPL rotation on `led_array`, and switching-loop layout + `kicad-happy` divider/thermal physics audits on `buck_12v_to_5v`.

---

## <span style="color: #88C0D0;">**5. Direct Delta vs. Initial Nov 2026 `learn_AI_PCB_design` Plan**</span>

The foundational 7-stage gated workflow in [ai_pcb_design_playbook.md](ai_pcb_design_playbook.md) and ecosystem taxonomy in [open_source_ai_pcb_comparison.md](open_source_ai_pcb_comparison.md) remain valid; four concrete upgrades refine [kicad_setup_guide.md](kicad_setup_guide.md):

| <span style="color: #EBCB8B;">**Area**</span> | <span style="color: #EBCB8B;">**Nov 2026 Plan**</span> | <span style="color: #EBCB8B;">**Locked Dec 2026 Upgrade**</span> | <span style="color: #EBCB8B;">**Why**</span> |
| :--- | :--- | :--- | :--- |
| <span style="color: #EBCB8B;">**1. KiCad Version**</span> | Ubuntu `apt` `KiCad 9.0.8` (`universe`) | <span style="color: #EBCB8B;">**KiCad 10.0.x**</span> via `ppa:kicad/kicad-10.0-releases` | Unlocks assembly variants, lean STEP-only 3D libraries, and full KiCad 10 ecosystem compatibility. |
| <span style="color: #EBCB8B;">**2. Part Sourcing**</span> | Manual search + `easyeda2kicad` CLI | <span style="color: #EBCB8B;">**Global `pcbparts.dev` MCP**</span> + `easyeda2kicad` fallback | Live JLCPCB Basic/Preferred ranking, batch 50-part BOM stock/lifecycle checks, and 470 reference boards inside Antigravity. |
| <span style="color: #EBCB8B;">**3. Automated Review**</span> | `kicad-cli` JSON ERC/DRC + manual Stage 6 prompt | <span style="color: #EBCB8B;">**Global `aklofas/kicad-happy` skills**</span> + `kicad-cli` | Deterministic parsers compute actual buck/LDO voltages, RC cutoffs, ESD coverage, EMC checks, and SPICE runs. |
| <span style="color: #EBCB8B;">**4. Authoring Engine**</span> | `circuit-synth` + `kicad-sch-api` | <span style="color: #EBCB8B;">**`mixelpixx/KiCAD-MCP-Server` + Python `pcbnew`/`kipy`**</span> | Replaces slower-moving libraries with actively maintained MCP schematic/board tools (`3,851` stars) plus exact Python parametric math. |

---

## <span style="color: #88C0D0;">**6. Action Plan & Locked Architectural Decisions**</span>

### <span style="color: #81A1C1;">**6.1 Recommended Rollout Sequence**</span>

1. <span style="color: #EBCB8B;">**Stage 0 Sync:**</span> Align all research guides ([kicad_setup_guide.md](kicad_setup_guide.md), [ai_pcb_design_playbook.md](ai_pcb_design_playbook.md), [ai_pcb_pipeline_evaluation.md](ai_pcb_pipeline_evaluation.md)) and root [readme.md](../../readme.md) with the locked KiCad 10 hybrid stack.
2. <span style="color: #EBCB8B;">**Stage 1 (`toolchain_setup`):**</span> Author and approve `blueprints/toolchain_setup/overall.md` per `DIR-PLAN-001`, configure global `pcbparts.dev` and `KiCAD-MCP-Server` in `~/.gemini/config/mcp_config.json`, install `KiCad 10` (`+ kicad-packages3d`), `kicad-happy`, `Freerouting`, and `sw/common/setup_env.sh` (`KiBot`), and log smoke-test evidence in `blueprints/toolchain_setup/backup_evidences.md`.
3. <span style="color: #EBCB8B;">**Stages 2–4 Progressive Hardware Validation:**</span> Execute `pcb_breadboard` -> `led_array` -> `buck_12v_to_5v` under the 7-stage playbook before launching `mic_arr_v2` PCB production.

### <span style="color: #81A1C1;">**6.2 Locked Architectural Sign-Off (`2026-12-09`)**</span>

All seven architectural decisions were resolved interactively via `/grill-me` on `2026-12-09`:

| <span style="color: #EBCB8B;">**Decision Area**</span> | <span style="color: #EBCB8B;">**Locked Choice**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**1. Core EDA Engine**</span> | <span style="color: #A3BE8C;">**KiCad 10.0.x via Official PPA (`ppa:kicad/kicad-10.0-releases`)**</span> (skip `Backplane` `10.99` fork) |
| <span style="color: #EBCB8B;">**2. Authoring Paradigm**</span> | <span style="color: #A3BE8C;">**Hybrid:**</span> `mixelpixx/KiCAD-MCP-Server` (schematics & interactive edits) + Python `pcbnew`/`kipy` scripts (parametric arrays) |
| <span style="color: #EBCB8B;">**3. Sourcing & Physics Audit**</span> | <span style="color: #A3BE8C;">**Global Hosted `pcbparts.dev` MCP**</span> (`~/.gemini/config/mcp_config.json`) + `aklofas/kicad-happy` + `KiBot` |
| <span style="color: #EBCB8B;">**4. 3D & Autorouting Tier**</span> | <span style="color: #A3BE8C;">**Full 3D STEP libraries (`kicad-packages3d`) + CPU `Freerouting`**</span> now; defer CUDA `OrthoRoute` until dense boards |
| <span style="color: #EBCB8B;">**5. Host Tool Placement**</span> | <span style="color: #A3BE8C;">**Global user directories**</span> (`~/.local/share/kicad-mcp-server`, `~/.local/share/freerouting`, global `agy` plugin for `kicad-happy`) |
| <span style="color: #EBCB8B;">**6. Fab & DRC Baseline**</span> | <span style="color: #A3BE8C;">**JLCPCB Standard PCBA**</span> (`0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias, `JLC04161H-7628` 4L stackup, Basic/Preferred BOM+CPL) |
| <span style="color: #EBCB8B;">**7. Rollout Governance**</span> | <span style="color: #A3BE8C;">**Strict `DIR-PLAN-001`:**</span> Sync Stage 0 docs & approve Stage 1 `toolchain_setup/overall.md` proposal prior to installing packages |
