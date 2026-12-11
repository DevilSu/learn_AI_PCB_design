# learn_AI_PCB_design

Open-source AI-assisted **KiCad 10** PCB design, physics/EMC verification, and **JLCPCB Standard PCBA** fabrication pipeline on **Ubuntu 26.04 LTS**—integrating `pcbparts.dev` MCP, `mixelpixx/KiCAD-MCP-Server`, deterministic Python `pcbnew`/`kipy` layout scripts, `Freerouting`, `aklofas/kicad-happy`, and `KiBot` across a progressive hardware testbed (`pcb_breadboard`, `led_array`, `buck_12v_to_5v`).

---

## 1. Repository Structure

The repository follows the standardized tripartite **Subproject-Driven Architecture** (`RULE-REPO-001`), separating architectural blueprints, KiCad 10 hardware designs, and Python generator/audit scripts into mirrored subprojects:

```text
learn_AI_PCB_design/
├── readme.md                                       # Master repository guide, Mermaid roadmap & status dashboard
├── .gitignore                                      # Python .venv, KiCad backups/locks & DSN/SES scratch rules
│
├── blueprints/                                     # Architectural blueprints, research & immutable project diary
│   ├── diary.md                                    # Append-only daily engineering journal (RULE-DIARY-001)
│   ├── research/                                   # Toolchain setup, practitioner playbook & ecosystem evaluations
│   │   ├── kicad_setup_guide.md                    # Locked KiCad 10 PPA + MCPs + kicad-happy + Freerouting + KiBot guide
│   │   ├── ai_pcb_design_playbook.md               # 7-stage gated prompting workflow & 3 human review gates (v2.0)
│   │   ├── open_source_ai_pcb_comparison.md        # Nov 2026 survey of HaC, MCP, agent harnesses & autorouters
│   │   └── ai_pcb_pipeline_evaluation.md           # Dec 2026 audit & locked 7-decision architectural sign-off
│   ├── toolchain_setup/                            # Stage 1 (Active): Host setup blueprint & smoke test evidence
│   │   ├── overall.md                              # Stage 1 master blueprint & atomic verification specs
│   │   └── backup_evidences.md                     # Cumulative CLI, MCP, DRC & smoke-board verification logs
│   ├── pcb_breadboard/                             # Stage 2 (Planned): 2-layer PTH proto breadboard & power rails
│   ├── led_array/                                  # Stage 3 (Planned): Parametric SMT LED matrix & JLCPCB CPL test
│   └── buck_12v_to_5v/                             # Stage 4 (Planned): 12V-to-5V buck regulator, pours & PCBA run
│
├── hw/                                             # KiCad 10 projects, shared libraries, footprints & fab outputs
│   ├── common/                                     # Shared JLCPCB DRC rules, KiBot templates & custom LCSC libs
│   └── subprojects/                                # Isolated per-board KiCad 10 designs mirroring blueprints/<board>/
│
└── sw/                                             # Python generators, ERC/DRC audit wrappers & .venv setups
    ├── common/                                     # Shared setup_env.sh (.venv: pcbnew/kipy, kiutils, skidl, kibot)
    └── subprojects/                                # Isolated per-board Python parametric generators & test suites
```

---

## 2. Multi-Stage Project Roadmap

```mermaid
graph LR
    classDef done fill:#4C566A,stroke:#A3BE8C,stroke-width:2px,color:#ECEFF4;
    classDef next fill:#88C0D0,stroke:#81A1C1,stroke-width:2px,color:#2E3440;
    classDef future fill:#3B4252,stroke:#4C566A,stroke-width:2px,color:#D8DEE9;

    S0["Stage 0: Ecosystem Research<br/>KiCad 10 Stack Locked (Dec 2026)"]:::done -->
    S1["Stage 1: Toolchain Setup<br/>KiCad 10.0.8, MCPs, kicad-happy & KiBot"]:::done -->
    S2["Stage 2: PCB Breadboard<br/>2-Layer PTH Grid & Power Rails"]:::next -->
    S3["Stage 3: LED Array<br/>Parametric SMT Placement & CPL"]:::future -->
    S4["Stage 4: 12V-to-5V Buck Board<br/>Switching Loop, Physics Audit & PCBA"]:::future
```

### Subproject Breakdown & Ecosystem Status

| Stage | Subproject | Description | Status | Primary Reference |
| :---: | :--- | :--- | :---: | :--- |
| **Stage 0** | **`research`** | Host inspection on Ubuntu 26.04 (`Python 3.14.4`), Nov/Dec 2026 open-source ecosystem audits, `/grill-me` 7-decision architectural lock, KiCad 10 setup guide, and 7-stage playbook. | <span style="color: #A3BE8C;">**Completed**</span> | [Setup](blueprints/research/kicad_setup_guide.md) / [Playbook](blueprints/research/ai_pcb_design_playbook.md) / [Comparison](blueprints/research/open_source_ai_pcb_comparison.md) / [Dec 2026 Eval](blueprints/research/ai_pcb_pipeline_evaluation.md) |
| **Stage 1** | **`toolchain_setup`** | Verified `KiCad 10.0.8` (`223` sym / `155` fp / `105` 3D STEP libs), global `pcbparts.dev` (`17` tools) & `KiCAD-MCP-Server v2.10.0` (`260` tools), global `aklofas/kicad-happy` (`11` skills), `Freerouting v2.6.0`, `KiBot 1.9.1`, and `0`-error E2E `smoke_board` release. | <span style="color: #A3BE8C;">**Completed & Verified**</span> | [Link](blueprints/toolchain_setup/overall.md) / [Evidence](blueprints/toolchain_setup/backup_evidences.md) |
| **Stage 2** | **`pcb_breadboard`** | First validation board: parametric 2.54 mm PTH prototyping grid with silkscreen labels, mounting holes, and power bus rails. Validates `pcbnew`/`kipy` + `kicad-cli` DRC + `KiBot` Gerbers. | <span style="color: #88C0D0;">**Starting Next**</span> | — |
| **Stage 3** | **`led_array`** | Second validation board: parametric SMT LED matrix with current-limiting passives, `pcbparts.dev` JLCPCB Basic parts, `KiCAD-MCP-Server` schematic, `Freerouting`, 3D PNG audit, and rotated CPL. | <span style="color: #4C566A;">**Planned**</span> | — |
| **Stage 4** | **`buck_12v_to_5v`** | Third validation board: switching 12V-to-5V DC-DC converter testing hot-loop placement, `kicad-happy` feedback-divider/thermal/EMC physics audits, stitching vias, and turnkey JLCPCB PCBA release. | <span style="color: #4C566A;">**Planned**</span> | — |

---

## 3. Core Design Workflow Summary

Every hardware subproject follows the **7-Stage Gated AI PCB Workflow** documented in [ai_pcb_design_playbook.md](blueprints/research/ai_pcb_design_playbook.md) using the **KiCad 10** toolchain configured via [kicad_setup_guide.md](blueprints/research/kicad_setup_guide.md):

1. **Architecture & Stackup (`ARCHITECTURE.md`)** -> **`pcbparts.dev` MCP Sourcing & PDF Datasheet Pin Matrix (`BOM_CONNECTIONS.md`)** -> **Human Gate 1 (Pinout Sign-Off)**.
2. **Hybrid Schematic (`KiCAD-MCP-Server` + Python) & ERC (`.kicad_sch`)** -> **JLCPCB DRC Rules, Parametric `pcbnew`/`kipy` Placement, `Freerouting` & Pours (`.kicad_pcb`)** -> **KiCad 10 3D Render & `.step` Inspection** -> **Human Gate 2 (3D Fit Sign-Off)**.
3. **`aklofas/kicad-happy` Physics/EMC + `kicad-cli` Pre-Flight Audit (`AUDIT.md`)** -> **Turnkey `KiBot` Gerber + JLCPCB BOM/CPL Package** -> **Human Gate 3 (Vendor Portal Preview Sign-Off)**.

Chronological decisions, dead ends, and breakthroughs are logged immutably in [diary.md](blueprints/diary.md), and toolchain trade-offs are archived in [open_source_ai_pcb_comparison.md](blueprints/research/open_source_ai_pcb_comparison.md) and [ai_pcb_pipeline_evaluation.md](blueprints/research/ai_pcb_pipeline_evaluation.md).
