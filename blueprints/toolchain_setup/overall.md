# <span style="color: #88C0D0;">**Stage 1: AI-Driven KiCad 10 Toolchain Setup & End-to-End Smoke Verification**</span>

### <span style="color: #81A1C1;">**Filename:** `overall.md`</span>

| <span style="color: #EBCB8B;">**Field**</span> | <span style="color: #EBCB8B;">**Details**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**Author**</span> | devilsu |
| <span style="color: #EBCB8B;">**Created**</span> | 2026-12-09 19:43 PST |
| <span style="color: #EBCB8B;">**Modified**</span> | 2026-12-10 17:31 PST |
| <span style="color: #EBCB8B;">**Version**</span> | v1.1.0 |
| <span style="color: #EBCB8B;">**Status**</span> | <span style="color: #A3BE8C;">**Completed 2026-12-10 17:30:18**</span> |

---

## <span style="color: #88C0D0;">**Table of Contents**</span>
- [<span style="color: #88C0D0;">**1. Overview & ELI5**</span>](#1-overview--eli5)
  - [<span style="color: #81A1C1;">1.1 TL;DR</span>](#11-tldr)
  - [<span style="color: #81A1C1;">1.2 ELI5 (The Simple Analogy)</span>](#12-eli5-the-simple-analogy)
  - [<span style="color: #81A1C1;">1.3 Sources</span>](#13-sources)
- [<span style="color: #88C0D0;">**2. High-Level Architecture & Flowchart**</span>](#2-high-level-architecture--flowchart)
- [<span style="color: #88C0D0;">**3. Assumptions & Prerequisites**</span>](#3-assumptions--prerequisites)
  - [<span style="color: #81A1C1;">3.1 Environment & Dependencies</span>](#31-environment--dependencies)
  - [<span style="color: #81A1C1;">3.2 Architectural Assumptions</span>](#32-architectural-assumptions)
- [<span style="color: #88C0D0;">**4. Detailed Flow & Component Breakdown**</span>](#4-detailed-flow--component-breakdown)
  - [<span style="color: #81A1C1;">4.1 Component Roles & Responsibilities</span>](#41-component-roles--responsibilities)
  - [<span style="color: #81A1C1;">4.2 End-to-End Data Lifecycle</span>](#42-end-to-end-data-lifecycle)
- [<span style="color: #88C0D0;">**5. Implementation Roadmap & Verification Specifications**</span>](#5-implementation-roadmap--verification-specifications)
  - [<span style="color: #81A1C1;">5.1 Step 1.1: Native KiCad 10 PPA, 3D STEP Models & CLI Helpers (`apt`)</span>](#51-step-11-native-kicad-10-ppa-3d-step-models--cli-helpers-apt)
  - [<span style="color: #81A1C1;">5.2 Step 1.2: Shared Workspace Python `.venv` (`sw/common/setup_env.sh`)</span>](#52-step-12-shared-workspace-python-venv-swcommonsetup_envsh)
  - [<span style="color: #81A1C1;">5.3 Step 1.3: Headless `Freerouting` CLI Autorouter (`freerouting.jar`)</span>](#53-step-13-headless-freerouting-cli-autorouter-freeroutingjar)
  - [<span style="color: #81A1C1;">5.4 Step 1.4: Global `aklofas/kicad-happy` Physics & EMC Skills</span>](#54-step-14-global-aklofaskicad-happy-physics--emc-skills)
  - [<span style="color: #81A1C1;">5.5 Step 1.5: Global `pcbparts.dev` & `KiCAD-MCP-Server` Configuration</span>](#55-step-15-global-pcbpartsdev--kicad-mcp-server-configuration)
  - [<span style="color: #81A1C1;">5.6 Step 1.6: Shared JLCPCB PCBA Baseline & End-to-End Smoke Board</span>](#56-step-16-shared-jlcpcb-pcba-baseline--end-to-end-smoke-board)
- [<span style="color: #88C0D0;">**6. Verification & Sign-Off Checklist (1-to-1 Mapping to Section 5)**</span>](#6-verification--sign-off-checklist-1-to-1-mapping-to-section-5)
- [<span style="color: #88C0D0;">**7. Risks, Trade-offs & Mitigation**</span>](#7-risks-trade-offs--mitigation)
- [<span style="color: #88C0D0;">**8. Post-Execution Retrospective & Delta Analysis**</span>](#8-post-execution-retrospective--delta-analysis)

---

## <span style="color: #88C0D0;">**1. Overview & ELI5**</span>

### <span style="color: #81A1C1;">**1.1 TL;DR**</span>
- Stage 1 provisions and validates the <span style="color: #EBCB8B;">**6-layer open-source AI PCB design toolchain**</span> on Ubuntu 26.04 LTS (`Python 3.14.4`, `Node.js v22.22.1`), centered on native <span style="color: #EBCB8B;">**KiCad 10.0.x**</span> (`ppa:kicad/kicad-10.0-releases`) with full `kicad-packages3d` STEP 3D libraries (`~5.5 GB` unpacked out of `245 GB` free).

- It installs global user-space AI integrations reusable across both `learn_AI_PCB_design` and `mic_arr_v2`—specifically <span style="color: #EBCB8B;">**`pcbparts.dev` HTTP MCP**</span> (`17` live sourcing/lifecycle tools), <span style="color: #EBCB8B;">**`mixelpixx/KiCAD-MCP-Server`**</span> (`~/.local/share/kicad-mcp-server`), <span style="color: #EBCB8B;">**`aklofas/kicad-happy`**</span> physics/EMC audit skills, and headless <span style="color: #EBCB8B;">**`Freerouting`**</span> (`~/.local/share/freerouting/freerouting.jar`).
  - Workspace Python automation is standardized in `sw/common/setup_env.sh` (`python3 -m venv --system-site-packages .venv`) bridging system `pcbnew` with `kipy`, `kiutils`, `skidl`, `easyeda2kicad`, `kibot`, and `InteractiveHtmlBom`.

- Stage 1 concludes only after a <span style="color: #EBCB8B;">**closed-loop smoke pipeline**</span> (`Step 1.6`) generates a synthetic 2-component (`R1` + `LED1`) board, auto-routes it to `0` airwires, passes JSON `ERC` (`0` errors) and `DRC` (`0` violations) against <span style="color: #EBCB8B;">**JLCPCB Standard PCBA**</span> rules (`0.15 mm` / `6 mil`, `0.3/0.6 mm` vias), renders 2D/3D PNGs + `.step`, and exports a turnkey `KiBot` Gerber/BOM/CPL package.

### <span style="color: #81A1C1;">**1.2 ELI5 (The Simple Analogy)**</span>
> <span style="color: #B48EAD;">**The Simple Analogy:**</span>
>
> Before a automated machine shop cuts real aluminum parts, the machinist bolts every tool onto the bench, calibrates the gauges, and runs a tiny test block from raw stock all the way through inspection. If the drill chuck wobbles or the micrometer reads off by half a millimeter, you want to catch it on the scrap test block rather than on a real multi-part assembly.
>
> <br>
>
> Stage 1 is that shop calibration for PCB design. We install the drafting table (`KiCad 10`), the live parts catalog (`pcbparts.dev`), the schematic and layout hands (`KiCAD-MCP-Server` and Python `pcbnew`), the trace maze-solver (`Freerouting`), the electrical inspector (`kicad-happy`), and the shipping clerk (`KiBot`), then run one tiny resistor-and-LED test circuit end-to-end to prove every single handoff works cleanly before Stage 2 (`pcb_breadboard`).

### <span style="color: #81A1C1;">**1.3 Sources**</span>
- [ai_pcb_pipeline_evaluation.md](../research/ai_pcb_pipeline_evaluation.md)

- [kicad_setup_guide.md](../research/kicad_setup_guide.md)

- [ai_pcb_design_playbook.md](../research/ai_pcb_design_playbook.md)

---

## <span style="color: #88C0D0;">**2. High-Level Architecture & Flowchart**</span>

```text
+----------------------------------------------------------------------------------------------------+
|                         GLOBAL ANTIGRAVITY AI & MCP INTEGRATION LAYER                              |
|                                                                                                    |
|   +-------------------------------+   HTTPS MCP    +-------------------------------------------+   |
|   |  pcbparts.dev MCP (Global)    |<-------------->|  ~/.gemini/config/mcp_config.json         |   |
|   |  - JLCPCB Basic/Preferred     |                |  - Exposes 17 sourcing & lifecycle tools  |   |
|   |  - Mouser/DigiKey & 470 Refs  |                +---------------------|---------------------+   |
|   +-------------------------------+                                      | stdio MCP               |
|                                                                          v                         |
|   +-------------------------------+                +-------------------------------------------+   |
|   |  aklofas/kicad-happy (Global) |                |  mixelpixx/KiCAD-MCP-Server               |   |
|   |  - Installed via agy plugin   |                |  - ~/.local/share/kicad-mcp-server        |   |
|   |  - Divider, Power, ESD & EMC  |                |  - Node v22 + .venv (--system-site-pkgs)  |   |
|   +---------------|---------------+                +---------------------|---------------------+   |
+-------------------|------------------------------------------------------|-------------------------+
                    | Physics Audit                                        | Schematic & Board API
                    v                                                      v
+----------------------------------------------------------------------------------------------------+
|                      WORKSPACE PYTHON & NATIVE KICAD 10 CORE LAYER                                 |
|                                                                                                    |
|   +-------------------------------+   pcbnew/kipy  +-------------------------------------------+   |
|   |  sw/common/.venv              |--------------->|  Native KiCad 10.0.x (Official PPA)       |   |
|   |  - setup_env.sh + reqs.txt    |                |  - .kicad_pro / .kicad_sch / .kicad_pcb   |   |
|   |  - kiutils, skidl, kibot      |                |  - kicad-libraries + kicad-packages3d     |   |
|   +---------------|---------------+                +----------|---------------------|----------+   |
+-------------------|-------------------------------------------|---------------------|--------------+
                    | KiBot YAML                                | Specctra DSN/SES    | kicad-cli
                    v                                           v                     v
+----------------------------------------------------------------------------------------------------+
|                        ROUTING, VISUAL AUDIT & JLCPCB FAB PACKAGING LAYER                          |
|                                                                                                    |
|   +-------------------------------+   +-------------------------------+   +--------------------+   |
|   |  hw/common/jlcpcb_pcba.kibot  |   |  Freerouting Headless CLI     |   |  Headless Audits   |   |
|   |  - gerbers.zip + board.step   |   |  - ~/.local/share/freerouting |   |  - JSON ERC & DRC  |   |
|   |  - bom_jlcpcb + rotated cpl   |   |  - OpenJDK 25 (-de / -do)     |   |  - 3D PNG + SVG    |   |
|   +-------------------------------+   +-------------------------------+   +--------------------+   |
+----------------------------------------------------------------------------------------------------+
```

---

## <span style="color: #88C0D0;">**3. Assumptions & Prerequisites**</span>

### <span style="color: #81A1C1;">**3.1 Environment & Dependencies**</span>

| <span style="color: #EBCB8B;">**Component**</span> | <span style="color: #EBCB8B;">**Version / Source**</span> | <span style="color: #EBCB8B;">**Install Scope**</span> | <span style="color: #EBCB8B;">**Role in Pipeline**</span> |
| :--- | :--- | :--- | :--- |
| <span style="color: #EBCB8B;">**Host OS**</span> | Ubuntu 26.04.1 LTS (`resolute`, `x86_64`) | Pre-installed | Base workstation (`245 GB` free on `/dev/nvme1n1p1`) |
| <span style="color: #EBCB8B;">**System Python & Venv**</span> | `Python 3.14.4` + `python3.14-venv` | Pre-installed | Matches `apt` C++ `pcbnew` SWIG/IPC linkage |
| <span style="color: #EBCB8B;">**Node.js & Antigravity CLI**</span> | `Node.js v22.22.1`, `npm 9.2.0`, `agy` | Pre-installed | Builds `KiCAD-MCP-Server` & installs `kicad-happy` plugin |
| <span style="color: #EBCB8B;">**KiCad 10 Suite**</span> | `kicad 10.0.x`, `kicad-libraries`, `kicad-packages3d` | System `apt` (`ppa:kicad/kicad-10.0-releases`) | Core EDA, `kicad-cli`, `pcbnew`, 2D footprints & 3D STEP bodies |
| <span style="color: #EBCB8B;">**Rasterizer & Java JRE**</span> | `librsvg2-bin`, `default-jre-headless` (`OpenJDK 25`) | System `apt` | `rsvg-convert` SVG->PNG conversion & `Freerouting` JVM |
| <span style="color: #EBCB8B;">**`Freerouting` CLI**</span> | Latest GitHub release `freerouting.jar` | `~/.local/share/freerouting/` | Headless Specctra `.dsn` -> `.ses` trace autorouter |
| <span style="color: #EBCB8B;">**Global MCPs & Skills**</span> | `pcbparts.dev`, `KiCAD-MCP-Server`, `kicad-happy` | `~/.gemini/` & `~/.local/share/` | Live LCSC/Mouser sourcing, schematic/PCB MCP, physics/EMC checks |
| <span style="color: #EBCB8B;">**Workspace CAD Packages**</span> | `kicad-python`, `kiutils`, `skidl`, `easyeda2kicad`, `kibot`, `InteractiveHtmlBom` | `sw/common/.venv` | Parametric Python layout, LCSC fallback, turnkey JLCPCB packaging |

### <span style="color: #81A1C1;">**3.2 Architectural Assumptions**</span>
- <span style="color: #EBCB8B;">**Interactive `sudo` Boundary:**</span> Adding `ppa:kicad/kicad-10.0-releases` and installing `apt` packages (`Step 1.1`) requires `sudo`; if non-interactive `sudo -n` is unavailable inside Antigravity's sandbox, the exact 3-line `sudo` command block is handed to DVS to execute once in a host terminal, after which `verify_step_1_1_host_apt.sh` audits the result automatically.
- <span style="color: #EBCB8B;">**Strict Stock KiCad 10 Schema:**</span> No `10.99` nightly fork (`Backplane_KiCad`) touches repository files, guaranteeing 100% compatibility across `kicad-cli`, `KiBot`, `KiCAD-MCP-Server`, and `kicad-happy`.
- <span style="color: #EBCB8B;">**Conservative JLCPCB Standard PCBA Baseline:**</span> Shared design rules in `hw/common/` enforce `0.15 mm` (`6 mil`) minimum trace/clearance, `0.5 mm` power traces, `0.3 mm` hole / `0.6 mm` diameter vias, and the `JLC04161H-7628` 4-layer stackup.

---

## <span style="color: #88C0D0;">**4. Detailed Flow & Component Breakdown**</span>

### <span style="color: #81A1C1;">**4.1 Component Roles & Responsibilities**</span>
- <span style="color: #EBCB8B;">**`hw/common/` Shared Hardware Assets:**</span> Stores reusable JLCPCB Standard PCBA design-rule templates (`jlcpcb_standard_rules.json`) and a parameterized `jlcpcb_pcba.kibot.yaml` workflow that emits `gerbers.zip`, `bom_jlcpcb.csv`, rotation-normalized `cpl_jlcpcb.csv`, `board.step`, and `ibom.html`.
- <span style="color: #EBCB8B;">**`sw/common/` Shared Python Toolchain:**</span> Houses `setup_env.sh` and `requirements.txt` creating `sw/common/.venv` (`--system-site-packages`), shared across all subprojects (`toolchain_setup`, `pcb_breadboard`, `led_array`, `buck_12v_to_5v`).
- <span style="color: #EBCB8B;">**`sw/subprojects/toolchain_setup/` Verification Suite:**</span> Contains six atomic verification runners (`verify_step_1_1` through `run_e2e_smoke_pipeline.py`) validating every installed binary, Python import, autorouter pass, skill file, MCP handshake, and `KiBot` fabrication archive.
- <span style="color: #EBCB8B;">**`hw/subprojects/toolchain_setup/smoke_board/` Smoke Fixture:**</span> Minimal 2-layer `25 mm x 20 mm` test PCB (`R1` `0603` + `LED1` `0603` + `J1` `1x02` header) generated, auto-routed, rendered in 2D/3D, audited, and packaged into JLCPCB release files during `Step 1.6`.

### <span style="color: #81A1C1;">**4.2 End-to-End Data Lifecycle**</span>

<span style="color: #EBCB8B;">**Step 1 - Host Binary & Library Provisioning**</span>
- Install `KiCad 10.0.x`, `kicad-libraries`, `kicad-packages3d`, `librsvg2-bin`, and `default-jre-headless` via `apt`, then copy global `sym-lib-table` and `fp-lib-table` into `~/.config/kicad/10.0/`.

<span style="color: #EBCB8B;">**Step 2 - Python & Autorouter Runtime Bridge**</span>
- Execute `sw/common/setup_env.sh` to bridge `/usr/lib/python3/dist-packages/pcbnew.py` into `sw/common/.venv` alongside `kipy`, `kiutils`, `skidl`, `easyeda2kicad`, and `kibot`, and install `~/.local/share/freerouting/freerouting.jar`.

<span style="color: #EBCB8B;">**Step 3 - Global Antigravity Skills & MCP Registration**</span>
- Install `aklofas/kicad-happy` via `agy plugin install`, build `mixelpixx/KiCAD-MCP-Server` into `~/.local/share/kicad-mcp-server/dist/index.js`, register `pcbparts` and `kicad` in `~/.gemini/config/mcp_config.json`, and verify live JSON-RPC `tools/list` responses.

<span style="color: #EBCB8B;">**Step 4 - Closed-Loop Smoke Board Synthesis & Sign-Off**</span>
- Generate `hw/subprojects/toolchain_setup/smoke_board/`, route via `Freerouting`, assert `0` ERC/DRC errors via `kicad-cli`, render 2D copper SVGs/PNGs + 3D raytraced PNG + `.step`, package JLCPCB outputs via `KiBot`, and log empirical metrics into `blueprints/toolchain_setup/backup_evidences.md`.

---

## <span style="color: #88C0D0;">**5. Implementation Roadmap & Verification Specifications**</span>

### <span style="color: #81A1C1;">**5.1 Step 1.1: Native KiCad 10 PPA, 3D STEP Models & CLI Helpers (`apt`)**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Add `ppa:kicad/kicad-10.0-releases` and install `kicad`, `kicad-libraries`, `kicad-packages3d`, `librsvg2-bin`, and `default-jre-headless`.
   - Populate `~/.config/kicad/10.0/sym-lib-table` and `~/.config/kicad/10.0/fp-lib-table` from `/usr/share/kicad/template/`.
   - Create verification script `sw/subprojects/toolchain_setup/verify_step_1_1_host_apt.sh`.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: Native `kicad-cli` 10.0.x binary, global symbol/footprint/3D STEP directories, `rsvg-convert`, and `java` runtime.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `bash sw/subprojects/toolchain_setup/verify_step_1_1_host_apt.sh`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: CLI `--version` queries and filesystem checks against `/usr/share/kicad/` and `~/.config/kicad/10.0/`.
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: `kicad-cli` major version, count of `.kicad_sym`, `.pretty`, and `.3dshapes` directories, and exit codes of `rsvg-convert` and `java`.
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: Verify `kicad-cli` reports `10.0.x`; verify `> 100` stock symbol/footprint libraries and non-empty `3dmodels`; verify `sym-lib-table` and `fp-lib-table` exist in `~/.config/kicad/10.0/`.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-10 17:26:18**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `kicad-cli 10.0.8`, `223` symbol libraries, `155` footprint libraries, `105` `.3dshapes` STEP directories, `rsvg-convert 2.61.3`, `OpenJDK 25.0.5.1`, global `~/.config/kicad/10.0/` library tables initialized.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: Executed host `sudo add-apt-repository` / `sudo apt install` in interactive host terminal due to Antigravity CLI sandbox `no new privileges` flag, then verified headlessly.
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-11](backup_evidences.md#step-11)

<br>

### <span style="color: #81A1C1;">**5.2 Step 1.2: Shared Workspace Python `.venv` (`sw/common/setup_env.sh`)**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Author `sw/common/requirements.txt` (`kicad-python`, `kiutils`, `skidl`, `easyeda2kicad`, `kibot`, `InteractiveHtmlBom`) and `sw/common/setup_env.sh` (`python3 -m venv --system-site-packages`).
   - Author `sw/subprojects/toolchain_setup/verify_step_1_2_python_env.py` testing C++ `pcbnew` board instantiation alongside all pure-Python packages and `kibot --version`.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: `sw/common/.venv` Python `3.14` environment bridged to system `pcbnew`.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `bash sw/common/setup_env.sh && sw/common/.venv/bin/python sw/subprojects/toolchain_setup/verify_step_1_2_python_env.py`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: Module imports (`pcbnew`, `kipy`, `kiutils`, `skidl`, `easyeda2kicad`), `pcbnew.NewBoard()` in-memory object creation, and CLI invocations (`kibot --version`, `easyeda2kicad --help`).
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: `pcbnew.Version()` string matching `10.0.x`, imported package versions, and `0` ABI/import errors.
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: Happy-path module imports; programmatic `pcbnew.BOARD` track/footprint memory allocation; CLI entry-point verification inside `.venv/bin/`.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-10 17:26:20**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `pcbnew 10.0.8` imported cleanly in `Python 3.14.4` `.venv` with `0` ABI errors; `kipy 0.9.3`, `kiutils 1.4.8`, `skidl 3.0.0`, `easyeda2kicad 1.0.1`, `KiBot 1.9.1`, and `InteractiveHtmlBom 2.12.0` verified.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: Installed `InteractiveHtmlBom` via `pip install --no-deps` inside `setup_env.sh` so `.venv` consumes Ubuntu `apt`'s pre-compiled `python3-wxgtk4.0` (installed by `kicad`) instead of compiling a `65.9 MB` `wxPython` C++ source tarball on `Python 3.14`.
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-12](backup_evidences.md#step-12)

<br>

### <span style="color: #81A1C1;">**5.3 Step 1.3: Headless `Freerouting` CLI Autorouter (`freerouting.jar`)**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Download the latest official `freerouting.jar` release into `~/.local/share/freerouting/freerouting.jar`.
   - Author `sw/subprojects/toolchain_setup/verify_step_1_3_freerouting.py` testing a round-trip `pcbnew.ExportSpecctraDSN()` -> headless `java -Djava.awt.headless=true -jar freerouting.jar` -> `pcbnew.ImportSpecctraSES()` pass in a scratch temp directory.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: `~/.local/share/freerouting/freerouting.jar` + `pcbnew` Specctra DSN/SES bridge.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/verify_step_1_3_freerouting.py`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: Minimal 2-footprint unrouted `.dsn` board with `2` nets inside a `20 mm x 15 mm` `Edge.Cuts` boundary.
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: Generated `.ses` file size, imported copper `PCB_TRACK` count (`>= 2`), and remaining unrouted net count (`0`).
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: Headless JVM launch with no X11/Wayland display attachment; clean `.dsn` export, multi-pass routing completion, and `.ses` re-import into `pcbnew.BOARD`.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-10 17:27:15**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `freerouting-2.6.0.jar` (`63.2 MB`) routed `2280 B` `.dsn` -> `962 B` `.ses` headlessly on `OpenJDK 25.0.5.1`; `6` copper track segments imported cleanly.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: Updated Specctra session import method from `pcbnew.ImportSpecctraSESSION` to KiCad 10's exact SWIG symbol `pcbnew.ImportSpecctraSES`.
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-13](backup_evidences.md#step-13)

<br>

### <span style="color: #81A1C1;">**5.4 Step 1.4: Global `aklofas/kicad-happy` Physics & EMC Skills**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Install `aklofas/kicad-happy` globally via `agy plugin install https://github.com/aklofas/kicad-happy.git` (or global skills directory if required by `agy`).
   - Author `sw/subprojects/toolchain_setup/verify_step_1_4_kicad_happy.sh` validating installed `SKILL.md` definitions and helper analysis scripts.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: Global `aklofas/kicad-happy` Antigravity skill/plugin installation and bundled KiCad/SPICE analyzer scripts.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `bash sw/subprojects/toolchain_setup/verify_step_1_4_kicad_happy.sh`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: Plugin discovery check under `~/.gemini/` and execution of `kicad-happy`'s schematic/BOM analyzer against a test schematic fixture.
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: Presence of `kicad-happy` skill manifests (`kicad`, `spice`, `bom`/review skills) and `0` execution errors on analyzer invocation.
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: Verify global skill discovery outside a single repo; verify analyzer parses KiCad 10 `.kicad_sch` format cleanly.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-09 19:53:13**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `11/11` skills installed under `~/.gemini/config/plugins/kicad-happy/skills/`; `39/39` unit tests passed (`0.476 s`); `analyze_schematic.py` parsed KiCad 10 `.kicad_sch` with `0` errors.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: Switched `python3 -m unittest` invocation in `verify_step_1_4_kicad_happy.sh` to `unittest discover -s tools/tests` inside `PLUGIN_DIR` because Python `3.14`'s `unittest` module loader rejects absolute paths containing hidden dot-directories (`.gemini`).
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-14](backup_evidences.md#step-14)

<br>

### <span style="color: #81A1C1;">**5.5 Step 1.5: Global `pcbparts.dev` & `KiCAD-MCP-Server` Configuration**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Clone and build `mixelpixx/KiCAD-MCP-Server` into `~/.local/share/kicad-mcp-server` (`python3 -m venv --system-site-packages .venv`, `npm install`, `npm run build`).
   - Populate `~/.gemini/config/mcp_config.json` with `pcbparts` (`https://pcbparts.dev/mcp`) and `kicad` (`node ~/.local/share/kicad-mcp-server/dist/index.js`).
   - Author `sw/subprojects/toolchain_setup/verify_step_1_5_mcp_servers.py` performing real MCP JSON-RPC `initialize` + `tools/list` (and a live `jlc_search` query for a `1 kOhm 0603` Basic resistor) against both configured servers.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: Global `~/.gemini/config/mcp_config.json`, remote `https://pcbparts.dev/mcp`, and local `~/.local/share/kicad-mcp-server/dist/index.js`.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/verify_step_1_5_mcp_servers.py`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: MCP protocol `initialize` and `tools/list` requests to both endpoints, plus one `tools/call` (`jlc_search` for `1k 0603 resistor`, `library_type="no_fee"`).
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: Registered tool counts (`>= 17` on `pcbparts`, `>= 30` core tools on `kicad`), valid LCSC Basic `Cxxxx` result payload, and `0` transport/Python bridge errors.
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: Parse `~/.gemini/config/mcp_config.json`; verify Streamable HTTP MCP handshake to `pcbparts.dev`; verify local stdio MCP handshake and `pcbnew` backend detection in `KiCAD-MCP-Server`.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-09 19:53:16**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `pcbparts v0.10.22` returned `17` tools and resolved Basic resistor `C21190` (`0603WAF1001T5E`); `kicad-mcp-server v2.10.0` built cleanly with `0` TypeScript errors and exposed `260` tools over stdio JSON-RPC.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: Added SSE `data: {...}` framing support and `Mcp-Session-Id` header propagation in `verify_step_1_5_mcp_servers.py` to match `pcbparts.dev`'s Streamable HTTP MCP transport.
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-15](backup_evidences.md#step-15)

<br>

### <span style="color: #81A1C1;">**5.6 Step 1.6: Shared JLCPCB PCBA Baseline & End-to-End Smoke Board**</span>

1. <span style="color: #EBCB8B;">**Implementation Scope**</span>:
   - Create shared JLCPCB Standard PCBA rules and `KiBot` template in `hw/common/jlcpcb_pcba.kibot.yaml` (`0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias, `JLC-rotations` CPL correction, `gerbers.zip`, `bom_jlcpcb.csv`, `cpl_jlcpcb.csv`, `ibom.html`).
   - Author `sw/subprojects/toolchain_setup/run_e2e_smoke_pipeline.py` building `hw/subprojects/toolchain_setup/smoke_board/` (`J1` `1x02` header + `R1` `1 kOhm 0603` + `LED1` `0603` with real LCSC Basic part numbers), routing via `Freerouting`, pouring `GND`, running headless `ERC`/`DRC`, rendering 2D layer PNGs + 3D raytraced PNG + `.step`, and packaging JLCPCB PCBA deliverables via `KiBot`.

2. <span style="color: #EBCB8B;">**Verification Specification**</span>:
   - <span style="color: #EBCB8B;">**SUT (System Under Test)**</span>: Full 6-layer KiCad 10 -> `Freerouting` -> `kicad-cli` -> `KiBot` JLCPCB PCBA pipeline.
   - <span style="color: #EBCB8B;">**Testbench & Runner**</span>: `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/run_e2e_smoke_pipeline.py`
   - <span style="color: #EBCB8B;">**Input Stimulus**</span>: Programmatic 3-component LED indicator circuit (`VCC` -> `R1` -> `LED1` -> `GND`) on a `25 mm x 20 mm` 2-layer board with JLCPCB DRC rules.
   - <span style="color: #EBCB8B;">**Monitored Outputs**</span>: `erc.json` error count (`0`), `drc.json` violation & unconnected count (`0`), non-empty `3d_top.png`, `2d_top.png`, `smoke_board.step`, `gerbers.zip`, `bom_jlcpcb.csv` (with `LCSC Part #` column), `cpl_jlcpcb.csv` (with `Rotation` column), and `ibom.html`.
   - <span style="color: #EBCB8B;">**Test Scenarios**</span>: End-to-end headless synthesis from zero existing `.kicad_*` files; DRC schematic-to-PCB parity check (`--schematic-parity`); multimodal visual audit of rendered 2D/3D PNGs.

3. <span style="color: #EBCB8B;">**Execution Results & Evolution**</span>:
   - <span style="color: #EBCB8B;">**Verdict**</span>: <span style="color: #A3BE8C;">**PASSED 2026-12-10 17:29:58**</span>
   - <span style="color: #EBCB8B;">**Key Metrics**</span>: `0` ERC errors, `0` DRC errors, `0` unconnected nets, `0` schematic-to-PCB parity errors; `3d_top.png` raytraced in `0.263 s` (`12.8 KB`); `smoke_board.step` exported (`211.2 KB`); `KiBot 1.9.1` emitted `gerbers.zip` (`13` files, `13.5 KB`), `bom_jlcpcb.csv` (`3` rows with LCSC IDs), `cpl_jlcpcb.csv` (`2` SMD rows), and `ibom.html` (`169.3 KB`); `kicad-happy` `analyze_pcb.py` confirmed `routing_complete=True`.
   - <span style="color: #EBCB8B;">**Changes Made to Pass**</span>: (1) Added a `0.3/0.6 mm` `GND` return stitching via beside `D1` after `kicad-cli pcb drc` caught a real `starved_thermal` single-point `B.Cu` zone connection; (2) reinstalled `kibot` with `pip install --no-compile` (required by `kibot.macros` AST import transform) and added `lxml` to `sw/common/requirements.txt`; (3) added `--page-size-mode 2` to `kicad-cli pcb export svg` after visual PNG review showed full-A4 sheet padding.
   - <span style="color: #EBCB8B;">**Evidence Anchor**</span>: [backup_evidences.md#step-16](backup_evidences.md#step-16)

---

## <span style="color: #88C0D0;">**6. Verification & Sign-Off Checklist (1-to-1 Mapping to Section 5)**</span>

| <span style="color: #EBCB8B;">**Step #**</span> | <span style="color: #EBCB8B;">**Subsystem / Task**</span> | <span style="color: #EBCB8B;">**Implementation Scope**</span> | <span style="color: #EBCB8B;">**Primary Verification SUT & Runner**</span> | <span style="color: #EBCB8B;">**Key Pass Criteria**</span> | <span style="color: #EBCB8B;">**Status**</span> |
| :---: | :--- | :--- | :--- | :--- | :---: |
| `Step 1.1` | <span style="color: #EBCB8B;">**Host KiCad 10 & CLI Helpers**</span> | Install `KiCad 10.0.x` PPA, 2D/3D STEP libraries, `librsvg2-bin`, `default-jre-headless`, and `~/.config/kicad/10.0/` tables. | `kicad-cli` & system libs via `verify_step_1_1_host_apt.sh` | `kicad-cli` `10.0.x`, `>100` sym/fp libs, non-empty 3D STEP dir, `rsvg-convert` & `java` exit `0` | <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:26:18)**</span> ([Evidence](backup_evidences.md#step-11)) |
| `Step 1.2` | <span style="color: #EBCB8B;">**Shared Python `.venv` Bridge**</span> | Create `sw/common/setup_env.sh` & `requirements.txt` (`--system-site-packages`) bridging `pcbnew` with `kipy`, `kiutils`, `skidl`, `easyeda2kicad`, and `kibot`. | `sw/common/.venv` via `verify_step_1_2_python_env.py` | `pcbnew.Version()` `10.0.x`, all 6 Python CAD modules import cleanly, `kibot --version` exits `0` | <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:26:20)**</span> ([Evidence](backup_evidences.md#step-12)) |
| `Step 1.3` | <span style="color: #EBCB8B;">**Headless `Freerouting` CLI**</span> | Download `~/.local/share/freerouting/freerouting.jar` and validate `pcbnew` `.dsn` -> `.ses` round-trip autorouting. | `freerouting.jar` via `verify_step_1_3_freerouting.py` | Headless `.dsn` -> `.ses` completes with `>=2` routed tracks and `0` unrouted nets | <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:27:15)**</span> ([Evidence](backup_evidences.md#step-13)) |
| `Step 1.4` | <span style="color: #EBCB8B;">**Global `kicad-happy` Skills**</span> | Install `aklofas/kicad-happy` globally via `agy plugin install` for physics, divider, ESD, EMC, and SPICE audits. | `kicad-happy` skills via `verify_step_1_4_kicad_happy.sh` | Skill manifests present globally and schematic/BOM analyzer exits `0` on KiCad 10 fixture | <span style="color: #A3BE8C;">**PASSED (2026-12-09 19:53:13)**</span> ([Evidence](backup_evidences.md#step-14)) |
| `Step 1.5` | <span style="color: #EBCB8B;">**Global MCP Servers (`pcbparts` & `kicad`)**</span> | Build `KiCAD-MCP-Server` in `~/.local/share/kicad-mcp-server` and register both MCPs in `~/.gemini/config/mcp_config.json`. | Both MCP endpoints via `verify_step_1_5_mcp_servers.py` | Live JSON-RPC `tools/list` returns `>=17` `pcbparts` tools & `>=30` `kicad` tools; sample `jlc_search` returns Basic `Cxxxx` | <span style="color: #A3BE8C;">**PASSED (2026-12-09 19:53:16)**</span> ([Evidence](backup_evidences.md#step-15)) |
| `Step 1.6` | <span style="color: #EBCB8B;">**JLCPCB Baseline & E2E Smoke Board**</span> | Create `hw/common/jlcpcb_pcba.kibot.yaml` and run full synthesis -> route -> ERC/DRC -> 3D PNG/STEP -> `KiBot` release on `smoke_board`. | Full 6-layer pipeline via `run_e2e_smoke_pipeline.py` | `0` ERC errors, `0` DRC/parity errors, valid 2D/3D PNGs + `.step` + `gerbers.zip` + `bom_jlcpcb.csv` + `cpl_jlcpcb.csv` | <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:29:58)**</span> ([Evidence](backup_evidences.md#step-16)) |

---

## <span style="color: #88C0D0;">**7. Risks, Trade-offs & Mitigation**</span>

| <span style="color: #EBCB8B;">**Risk / Bottleneck**</span> | <span style="color: #EBCB8B;">**Severity**</span> | <span style="color: #EBCB8B;">**Mitigation Strategy**</span> |
| :--- | :---: | :--- |
| <span style="color: #EBCB8B;">**Interactive `sudo` prompt inside CLI sandbox (`Step 1.1`)**</span> | Low | Provide the exact 3-line `sudo add-apt-repository` / `sudo apt install` command for one-shot host terminal execution if `sudo -n` is unavailable, then run `verify_step_1_1_host_apt.sh` automatically. |
| <span style="color: #EBCB8B;">**`Python 3.14` C-extension wheel gaps in PyPI dependencies**</span> | Medium | `pcbnew` comes pre-compiled for `Python 3.14` from the Ubuntu `resolute` PPA; pure-Python CAD dependencies (`kipy`, `kiutils`, `skidl`, `kibot`) avoid custom C++ builds, and any pinned wheel issue is isolated inside `sw/common/.venv`. |
| <span style="color: #EBCB8B;">**MCP reload timing in active Antigravity session**</span> | Low | `Step 1.5` tests both MCP servers directly over HTTP/stdio JSON-RPC from Python immediately without waiting for an IDE restart, while updating `~/.gemini/config/mcp_config.json` makes native MCP tool calls active on reload. |
| <span style="color: #EBCB8B;">**`KiBot` KiCad 10 CLI flag updates**</span> | Medium | Verify `KiBot` against `kicad-cli` `10.0.x` during `Step 1.6`; provide a deterministic `kicad-cli` + Python JLCPCB BOM/CPL fallback wrapper in `sw/common/` if any `KiBot` preflight flag lags a minor KiCad 10 point release. |

---

## <span style="color: #88C0D0;">**8. Post-Execution Retrospective & Delta Analysis**</span>

- <span style="color: #EBCB8B;">**What Was Missing in Original Plan:**</span>
  1. `InteractiveHtmlBom` declares `wxpython>=4.0` in its PyPI metadata, causing `pip` to compile a `65.9 MB` `wxPython` C++ source tarball on `Python 3.14` if installed with dependencies—even though `apt`'s `kicad` package already installs `python3-wxgtk4.0` into `/usr/lib/python3/dist-packages`. Installing `InteractiveHtmlBom` via `--no-deps` avoided all source compilation.
  2. `KiBot 1.9.1` relies on AST import-time macro expansion (`kibot.macros`) and `lxml`; installing via `pip install --no-compile` + adding `lxml` (`cp314` wheel) eliminated the pre-compiled `.pyc` macro import error.
  3. KiCad 10's Python `pcbnew` module exposes `pcbnew.ImportSpecctraSES()` rather than `ImportSpecctraSESSION()`.
  4. KiCad 10's stricter `starved_thermal` DRC rule flags copper ground zones connected to only a single PTH ground pin when SMT ground pads on the opposite layer lack a return stitching via.

- <span style="color: #EBCB8B;">**Extra Additions & Enhancements:**</span>
  - Added `--page-size-mode 2` to `kicad-cli pcb export svg` after inspecting `2d_top.png` so 2D layer plots crop tightly to the board outline rather than a full A4 frame.
  - Cross-verified `smoke_board.kicad_pcb` with `aklofas/kicad-happy`'s `analyze_pcb.py` (`routing_complete=True`, `unrouted_net_count=0`).

- <span style="color: #EBCB8B;">**Impact on Next Steps (`Stage 2: pcb_breadboard`):**</span>
  - All future subprojects (`pcb_breadboard`, `led_array`, `buck_12v_to_5v`) can reuse `sw/common/.venv` and `hw/common/jlcpcb_pcba.kibot.yaml` directly without per-board environment setup, and every SMT ground pad over an internal/bottom ground plane should receive a dedicated `0.3/0.6 mm` return stitching via by default.
