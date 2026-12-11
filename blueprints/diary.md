# learn_AI_PCB_design: Project Diary & Engineering Narrative

> **Rule Reference**: `RULE-DIARY-001` (`dvs_skills/rules/project_diary.md`)  
> **Status**: **Append-Only & Strictly Immutable** (Historical Record)  
> **Target Media**: Source Material for the *Acquired*-Style Project Retrospective Podcast  

---

## Day 1 — 2026-11-20: Origins — Architecting the Open-Source AI PCB Pipeline & Progressive Testbed

### 1. The Goal & Hypothesis
The goal of `learn_AI_PCB_design` is to build a 100% local, open-source, script-reproducible AI-assisted PCB design and JLCPCB PCBA manufacturing pipeline centered on KiCad 9 on Ubuntu 26.04 LTS, then stress-test that pipeline progressively on real hardware boards—starting with a 2-layer `pcb_breadboard`, advancing to a parametric SMT `led_array`, and culminating in a mixed-signal/power `buck_12v_to_5v` converter board before applying the workflow to complex FPGA/sensor arrays.

Our working hypothesis is that an AI agent fails when asked to one-shot raw KiCad S-expressions or guess trace coordinates, but succeeds reliably when constrained behind deterministic Python schematic/layout generators (`kicad-sch-api`, `circuit-synth`, `pcbnew`), algorithmic routing (`Freerouting`), automated pre-flight validation (`kicad-cli` ERC/DRC + 3D PNG inspection + `KiBot`), and strict human verification gates for pinouts, 3D mechanical clearance, and vendor SMT placement previews.

### 2. Actions & Technical Decisions
* Audited the host workstation (`Ubuntu 26.04.1 LTS`, `Python 3.14.4`) and verified that `kicad 9.0.8+dfsg-1`, `kicad-libraries`, `kicad-packages3d`, `librsvg2-bin`, and `default-jre-headless` are all available in Ubuntu's native `universe` and `main` repositories without PPAs.
* Examined existing workspace Python conventions (`mic_arr_spatial`, `realtime_anc`, `mic_arr_v2`, `gentoo_llwvs`) and standardized on `setup_env.sh` + `python3 -m venv --system-site-packages .venv` + `requirements.txt` rather than Conda or `uv`.
* Surveyed active open-source AI PCB design tools on GitHub (`atopile`, `tscircuit`, `circuit-synth`, `kicad-sch-api`, `Konnect`, `kicad-copilot`, `kicad-agent`, `Freerouting`, `OrthoRoute`, `KiBot`) and compared them against our native KiCad 9 + `.venv` stack in [open_source_ai_pcb_comparison.md](research/open_source_ai_pcb_comparison.md).
* Selected `kicad-sch-api` + `circuit-synth` (clean orthogonal schematic generation), `kiutils` + `SKiDL` + `kicad-python` (layout scripting, Python ERC, and IPC API), `easyeda2kicad` (LCSC part import), `Freerouting` (headless Specctra routing), and `KiBot` + `InteractiveHtmlBom` (turnkey JLCPCB packaging), documented in [kicad_setup_guide.md](research/kicad_setup_guide.md).
* Codified a 7-stage gated practitioner workflow with concrete prompt templates and 3 mandatory human verification gates in [ai_pcb_design_playbook.md](research/ai_pcb_design_playbook.md).
* Scaffolded the tripartite repository structure (`blueprints/`, `hw/`, `sw/`) under `learn_AI_PCB_design` in compliance with `RULE-REPO-001`.

### 3. Failures, Anomalies & Rabbit Holes
* **The Sandboxed Package Trap**: Installing KiCad via Snap or Flatpak isolates the runtime filesystem and traps the compiled C++ `pcbnew` module away from external Python virtual environments.
* **The Conda ABI Mismatch**: Mixing `apt`-installed KiCad (`libpython3.14` + system `wxWidgets`) with a Conda Python binary causes ABI and symbol resolution failures; our native `--system-site-packages` `.venv` avoids this cleanly.
* **The Schematic Readability Gap**: Relying solely on `SKiDL` netlists and raw `kiutils` S-expression edits produces functional netlists but messy, unreadable schematic diagrams.
* **The JLCPCB SMT Rotation Trap**: Default KiCad footprint zero-rotation definitions frequently differ by 90 degrees or 180 degrees from JLCPCB SMT tape orientations, risking rotated QFN/SOT-23/diode assembly if raw `kicad-cli` position files are uploaded uncorrected.

### 4. Root Causes & Breakthrough Moments
* **Ecosystem Synthesis**: Adding `kicad-sch-api` / `circuit-synth` solves schematic readability with byte-preserving orthogonal routing, while adopting `KiBot` automates JLCPCB BOM column mapping and `JLC-rotations` pick-and-place correction in a single YAML pass.
* **Tier Storage Insight**: Breaking down installation footprints showed that `easyeda2kicad`, `KiBot`, and `Freerouting` total under 220 MB combined—nearly 85% of the ~5.75 GB Full Autonomous footprint comes solely from `kicad-packages3d` (~4.8 GB unpacked).

### 5. Daily Verdict & Key Metrics
* **Status**: Stage 0 (Ecosystem Research & Repository Scaffolding) completed; zero host packages installed yet (`Stage 1` next).
* **Artifacts Completed**: 3 Nord-formatted research blueprints ([kicad_setup_guide.md](research/kicad_setup_guide.md), [ai_pcb_design_playbook.md](research/ai_pcb_design_playbook.md), [open_source_ai_pcb_comparison.md](research/open_source_ai_pcb_comparison.md)), root [readme.md](../readme.md), `.gitignore`, and immutable project diary.
* **Target Testbed Roadmap**: `toolchain_setup` -> `pcb_breadboard` -> `led_array` -> `buck_12v_to_5v`.

---

## Day 2 — 2026-12-09: The Late-2026 Ecosystem Pivot — KiCad 10, MCP Sourcing & Physics-Level Audits

### 1. The Goal & Hypothesis
Before installing a single package on the host Ubuntu 26.04 workstation, we paused to stress-test our November 2026 stack against fast-moving late-2026 open-source releases—specifically evaluating the community-recommended `KiCad + BackplaneWorks/Backplane + pcbparts.dev` trio alongside `aklofas/kicad-happy`, `mixelpixx/KiCAD-MCP-Server`, and official `KiCad 10.0.x` packages. Our hypothesis was that locking the right layered abstractions *before* Stage 1 installation would prevent painful mid-project migrations (such as file-format incompatibilities or abandoned Python schematic wrappers) across both `learn_AI_PCB_design` and the upcoming `mic_arr_v2` 64-microphone PCB array.

### 2. Actions & Technical Decisions
* Completed a deep-dive technical evaluation in [ai_pcb_pipeline_evaluation.md](research/ai_pcb_pipeline_evaluation.md) and verified via HTTP check that `ppa:kicad/kicad-10.0-releases` actively publishes native Ubuntu 26.04 (`resolute`) packages, while `Node.js v22.22.1` and `agy` CLI are already present on the workstation.
* Conducted a 7-point `/grill-me` architectural decision review and locked the unified workstation stack:
  1. **Core EDA Engine**: Upgrade from Ubuntu `universe` `KiCad 9.0.8` to **KiCad 10.0.x** via `ppa:kicad/kicad-10.0-releases` (with full `kicad-packages3d` STEP 3D libraries), intentionally skipping `Backplane`'s `10.99` nightly fork to eliminate one-way file-schema lock-in.
  2. **Hybrid Authoring**: Replace slower-moving `circuit-synth` / `kicad-sch-api` with **`mixelpixx/KiCAD-MCP-Server`** (for readable `.kicad_sch` sheets and interactive edits) paired with deterministic Python **`pcbnew` / `kipy`** scripts (for sub-millimeter parametric arrays).
  3. **Sourcing & Physics Audit**: Register hosted **`pcbparts.dev` MCP** (`https://pcbparts.dev/mcp`) and `KiCAD-MCP-Server` globally in `~/.gemini/config/mcp_config.json`, and install **`aklofas/kicad-happy`** globally via `agy plugin install` for deterministic power-tree, feedback-divider, RC, ESD, EMC, and SPICE checks.
  4. **Routing & Fab Baseline**: Standardize on global headless **`Freerouting`** (`~/.local/share/freerouting/freerouting.jar`, deferring CUDA `OrthoRoute` until high-density multi-layer boards) and **JLCPCB Standard PCBA** (`0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias, `JLC04161H-7628` 4L stackup, `KiBot` rotation-corrected BOM/CPL).
* Upgraded [kicad_setup_guide.md](research/kicad_setup_guide.md) and [ai_pcb_design_playbook.md](research/ai_pcb_design_playbook.md) to `v2.0.0`, formatted [ai_pcb_pipeline_evaluation.md](research/ai_pcb_pipeline_evaluation.md) to the `dvs_skills` Nord + TOC standard, and synced root [readme.md](../readme.md).

### 3. Failures, Anomalies & Rabbit Holes
* **The `KiCad 10.99` Nightly Schema Trap**: While `Backplane_KiCad` backports schematic IPC ahead of KiCad 11, saving any `.kicad_sch` or `.kicad_pcb` under `10.99` risks writing unstable nightly tokens that stock `KiCad 9` or `KiCad 10` tools (`KiBot`, `kicad-cli`, collaborator workstations) refuse to parse.
* **The Maintenance Velocity Drift**: Checking commit histories showed `kicad-sch-api` and `circuit-synth` had slowed significantly compared to `mixelpixx/KiCAD-MCP-Server` (`3,851` stars) and `aklofas/kicad-happy` (`1,955` stars). Catching this before Stage 1 avoided building `sw/common/` around stagnant wrappers.

### 4. Root Causes & Breakthrough Moments
* **Geometric DRC vs. Circuit Physics**: Recognizing that `kicad-cli pcb drc` only verifies copper geometry—never whether a buck feedback divider outputs `5.0 V` instead of `12.0 V` or whether an LDO thermally saturates—made `aklofas/kicad-happy` an essential complement rather than a nice-to-have.
* **Zero-Key Live Sourcing**: `pcbparts.dev` exposes `650K+` snapshot / `7M+` live LCSC parts (`library_type="no_fee"`), Mouser/DigiKey lifecycle status, and ~470 open-source reference boards in 5 lines of Antigravity MCP JSON.

### 5. Daily Verdict & Key Metrics
* **Verdict**: Stage 0 (`research`) fully converged and locked across 4 Nord-formatted blueprints (`7/7` architectural decisions signed off); Stage 1 (`toolchain_setup`) proposal authored next under `DIR-PLAN-001`.
* **Host State**: `0` packages installed yet (strictly awaiting Stage 1 `overall.md` sign-off).

---

## Day 3 — 2026-12-10: Proving the 6-Layer KiCad 10.0.8 Pipeline End-to-End (`Stage 1` Complete)

### 1. The Goal & Hypothesis
With the architectural decisions locked, today's goal was to install, wire together, and empirically verify all six layers of our open-source PCB pipeline (`Stage 1: toolchain_setup`)—proving we can go from zero existing KiCad files to a routed, DRC/ERC-clean, 3D-raytraced, `KiBot`-packaged JLCPCB PCBA release entirely via deterministic scripts and headless CLIs.

### 2. Actions & Technical Decisions
* Provisioned `KiCad 10.0.8` (`223` symbol libraries, `155` footprint libraries, `105` `.3dshapes` STEP directories), `librsvg2-bin` (`rsvg-convert 2.61.3`), and `OpenJDK 25.0.5.1` via `ppa:kicad/kicad-10.0-releases`.
* Bootstrapped `sw/common/.venv` (`Python 3.14.4` with `--system-site-packages`) bridging C++ `pcbnew 10.0.8` and `python3-wxgtk4.0` with `kipy 0.9.3`, `kiutils 1.4.8`, `skidl 3.0.0`, `easyeda2kicad 1.0.1`, `lxml 6.2.1`, `KiBot 1.9.1`, and `InteractiveHtmlBom 2.12.0`.
* Installed `aklofas/kicad-happy` (`11` global skills) under `~/.gemini/config/plugins/kicad-happy`, built `mixelpixx/KiCAD-MCP-Server v2.10.0` (`260` tools) in `~/.local/share/kicad-mcp-server`, registered `pcbparts.dev` (`17` tools) and `kicad` globally in `~/.gemini/config/mcp_config.json`, and installed `Freerouting v2.6.0` (`~/.local/share/freerouting/freerouting.jar`).
* Authored `hw/common/jlcpcb_pcba.kibot.yaml` and executed `sw/subprojects/toolchain_setup/run_e2e_smoke_pipeline.py` to generate, route, pour, render, audit, and package `hw/subprojects/toolchain_setup/smoke_board/`.

### 3. Failures, Anomalies & Rabbit Holes
* **The `wxPython` 65 MB Source Compile Trap**: Installing `InteractiveHtmlBom` with standard `pip` triggered a source build of `wxpython-4.3.2.tar.gz` on `Python 3.14`. Switching to `pip install --no-deps InteractiveHtmlBom` let `.venv` inherit Ubuntu `apt`'s pre-compiled `python3-wxgtk4.0` instantly.
* **KiCad 10 SWIG Rename (`ImportSpecctraSES`)**: `pcbnew.ImportSpecctraSESSION()` was renamed to `pcbnew.ImportSpecctraSES()` in KiCad 10.
* **Real Return-Path Catch (`starved_thermal` DRC Violation)**: On the first smoke-board pass, `Freerouting` connected `J1.2` (`PTH`) and `D1.1` (`F.Cu` SMT) entirely on `F.Cu`, leaving the `B.Cu` `GND` copper zone attached only to `J1.2`. KiCad 10's `starved_thermal` check flagged the incomplete return path immediately.
* **`KiBot` AST Macro Bytecode Trap**: `KiBot 1.9.1` failed with `cannot import name 'macros' from 'kibot.macros'` until reinstalled with `pip install --no-compile` alongside `lxml`.

### 4. Root Causes & Breakthrough Moments
* Adding a `0.3 mm / 0.6 mm` `GND` return stitching via beside `D1.1` resolved `starved_thermal` cleanly—demonstrating that our headless `kicad-cli pcb drc` feedback loop catches real copper return-path mistakes automatically.
* Inspecting the `0.263 s` raytraced `3d_top.png` visually confirmed populated 3D `0603` resistor/LED and `1x02` header bodies, crisp silkscreen placement, and clean `45 deg` traces.

### 5. Daily Verdict & Key Metrics
* **Stage 1 (`toolchain_setup`) Verdict**: **100% Complete & Verified (`6/6` atomic checks `PASSED`)** — documented in [overall.md](toolchain_setup/overall.md) and [backup_evidences.md](toolchain_setup/backup_evidences.md).
* **Smoke Board Metrics**: `0` ERC errors, `0` DRC errors, `0` unconnected nets, `0` schematic-parity issues, `13`-file `gerbers.zip`, `bom_jlcpcb.csv` (`C2286`, `C492401`, `C21190`), `cpl_jlcpcb.csv`, `smoke_board.step` (`211 KB`), and `ibom.html` (`169 KB`).
