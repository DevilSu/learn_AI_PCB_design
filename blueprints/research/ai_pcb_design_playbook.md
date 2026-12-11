# <span style="color: #88C0D0;">**End-to-End AI PCB Design Playbook: Prompts, Gates & Vendor Handoff**</span>

### <span style="color: #81A1C1;">**Filename:** `ai_pcb_design_playbook.md`</span>

| <span style="color: #EBCB8B;">**Field**</span> | <span style="color: #EBCB8B;">**Details**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**Author**</span> | devilsu |
| <span style="color: #EBCB8B;">**Created**</span> | 2026-11-19 17:33 PST |
| <span style="color: #EBCB8B;">**Modified**</span> | 2026-12-09 19:41 PST |
| <span style="color: #EBCB8B;">**Version**</span> | v2.0.0 |
| <span style="color: #EBCB8B;">**Status**</span> | <span style="color: #A3BE8C;">**Locked Dec 2026 Workflow Playbook**</span> |
| <span style="color: #EBCB8B;">**Target Toolchain**</span> | KiCad 10.0.x (`kicad-cli`, `pcbnew`/`kipy`) + `pcbparts.dev` MCP + `KiCAD-MCP-Server` + `aklofas/kicad-happy` + `Freerouting` + `KiBot` |
| <span style="color: #EBCB8B;">**Default Fab Baseline**</span> | JLCPCB Standard PCBA (`0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias, `JLC04161H-7628` 4L stackup, Basic/Preferred BOM+CPL) |
| <span style="color: #EBCB8B;">**Verification Gates**</span> | 3 Mandatory Human Sign-Off Gates (BOM/Pinout, 3D Mechanical, Vendor Portal) |

---

## <span style="color: #88C0D0;">**Table of Contents**</span>
- [<span style="color: #88C0D0;">**1. Core Principle & 7-Stage Pipeline Overview**</span>](#1-core-principle--7-stage-pipeline-overview)
  - [<span style="color: #81A1C1;">1.1 Gated Multi-Stage Prompting Rule</span>](#11-gated-multi-stage-prompting-rule)
  - [<span style="color: #81A1C1;">1.2 End-to-End Workflow Diagram</span>](#12-end-to-end-workflow-diagram)
- [<span style="color: #88C0D0;">**2. Stage 1: Planning & Architecture (`ARCHITECTURE.md`)**</span>](#2-stage-1-planning--architecture-architecturemd)
  - [<span style="color: #81A1C1;">2.1 Engineering Actions & Scope</span>](#21-engineering-actions--scope)
  - [<span style="color: #81A1C1;">2.2 Stage 1 Practitioner Prompt</span>](#22-stage-1-practitioner-prompt)
- [<span style="color: #88C0D0;">**3. Stage 2: Part Selection & Datasheet Pinout Gate (`BOM_CONNECTIONS.md`)**</span>](#3-stage-2-part-selection--datasheet-pinout-gate-bom_connectionsmd)
  - [<span style="color: #81A1C1;">3.1 Anti-Hallucination Sourcing via `pcbparts.dev` MCP & Pin Matrix</span>](#31-anti-hallucination-sourcing-via-pcbpartsdev-mcp--pin-matrix)
  - [<span style="color: #81A1C1;">3.2 Stage 2 Practitioner Prompt & Human Gate 1</span>](#32-stage-2-practitioner-prompt--human-gate-1)
- [<span style="color: #88C0D0;">**4. Stage 3: Hybrid Schematic Capture & Headless ERC (`.kicad_sch`)**</span>](#4-stage-3-hybrid-schematic-capture--headless-erc-kicad_sch)
  - [<span style="color: #81A1C1;">4.1 `KiCAD-MCP-Server` + Python Synthesis</span>](#41-kicad-mcp-server--python-synthesis)
  - [<span style="color: #81A1C1;">4.2 Stage 3 Practitioner Prompt</span>](#42-stage-3-practitioner-prompt)
- [<span style="color: #88C0D0;">**5. Stage 4: Board Layout, Placement, Routing & Planes (`.kicad_pcb`)**</span>](#5-stage-4-board-layout-placement-routing--planes-kicad_pcb)
  - [<span style="color: #81A1C1;">5.1 Deterministic Four-Step Layout Sequence</span>](#51-deterministic-four-step-layout-sequence)
  - [<span style="color: #81A1C1;">5.2 Stage 4 Practitioner Prompt</span>](#52-stage-4-practitioner-prompt)
- [<span style="color: #88C0D0;">**6. Stage 5: 3D Render & Mechanical Audit (`PNG` & `.step`)**</span>](#6-stage-5-3d-render--mechanical-audit-png--step)
  - [<span style="color: #81A1C1;">6.1 Physical Clearance & Silkscreen Inspection</span>](#61-physical-clearance--silkscreen-inspection)
  - [<span style="color: #81A1C1;">6.2 Stage 5 Practitioner Prompt & Human Gate 2</span>](#62-stage-5-practitioner-prompt--human-gate-2)
- [<span style="color: #88C0D0;">**7. Stage 6: Pre-Flight Physics, Thermal & DFM Audit (`AUDIT.md`)**</span>](#7-stage-6-pre-flight-physics-thermal--dfm-audit-auditmd)
  - [<span style="color: #81A1C1;">7.1 `aklofas/kicad-happy` Physics & EMC Skills + Divider Math</span>](#71-aklofaskicad-happy-physics--emc-skills--divider-math)
  - [<span style="color: #81A1C1;">7.2 Stage 6 Practitioner Prompt</span>](#72-stage-6-practitioner-prompt)
- [<span style="color: #88C0D0;">**8. Stage 7: Turnkey Vendor Export & Portal Sign-Off**</span>](#8-stage-7-turnkey-vendor-export--portal-sign-off)
  - [<span style="color: #81A1C1;">8.1 Production Package & SMT Rotation Offsets</span>](#81-production-package--smt-rotation-offsets)
  - [<span style="color: #81A1C1;">8.2 Stage 7 Practitioner Prompt & Human Gate 3</span>](#82-stage-7-practitioner-prompt--human-gate-3)

---

## <span style="color: #88C0D0;">**1. Core Principle & 7-Stage Pipeline Overview**</span>

### <span style="color: #81A1C1;">**1.1 Gated Multi-Stage Prompting Rule**</span>

> [!IMPORTANT]
> **The #1 Rule Used by Successful Practitioners: Gated Multi-Stage Prompting**
> Experienced hardware engineers **never** issue a single prompt like *"Design me a 16-channel microphone array PCB and export Gerbers."* One-shot prompting leads to hallucinated IC pin numbers, out-of-stock parts, missing boot/strapping resistors, and rotated SMT footprints. Instead, practitioners run a **7-stage gated pipeline** where the AI writes explicit intermediate markdown specs (`ARCHITECTURE.md`, `BOM_CONNECTIONS.md`, `AUDIT.md`) and pauses at **three mandatory human verification gates**.

### <span style="color: #81A1C1;">**1.2 End-to-End Workflow Diagram**</span>

```mermaid
flowchart TD
    S1["Stage 1: Architecture, Power Tree & Stackup Spec (ARCHITECTURE.md)"]
    S2["Stage 2: pcbparts.dev MCP Sourcing & PDF Pin-Matrix Lock (BOM_CONNECTIONS.md)"]
    G1{"Human Gate 1: Approve BOM & Pinouts?"}
    S3["Stage 3: Hybrid Schematic Capture (KiCAD-MCP-Server) & Headless ERC (.kicad_sch)"]
    S4["Stage 4: JLCPCB DRC Rules, Python pcbnew/kipy Placement & Freerouting (.kicad_pcb)"]
    S5["Stage 5: KiCad 10 3D Raytraced Render & STEP Mechanical Audit (PNG + .step)"]
    G2{"Human Gate 2: Approve Layout & 3D Fit?"}
    S6["Stage 6: Deep Physics & EMC Audit (kicad-happy + kicad-cli DRC)"]
    S7["Stage 7: Turnkey Vendor Export (KiBot Gerbers + JLCPCB BOM + Rotated CPL)"]
    G3{"Human Gate 3: Vendor Portal 2D/3D Sign-Off"}

    S1 --> S2 --> G1
    G1 -->|"Fix Parts / Pins"| S2
    G1 -->|"Approved"| S3 --> S4 --> S5 --> G2
    G2 -->|"Adjust Placement / Keepouts"| S4
    G2 -->|"Approved"| S6 --> S7 --> G3
```

---

## <span style="color: #88C0D0;">**2. Stage 1: Planning & Architecture (`ARCHITECTURE.md`)**</span>

### <span style="color: #81A1C1;">**2.1 Engineering Actions & Scope**</span>

Before picking exact footprints or touching KiCad 10, the engineer prompts the AI to nail down functional blocks, the power budget, signal integrity constraints, mechanical dimensions, and the PCB layer stackup (e.g., 2-layer vs. 4-layer JLCPCB `JLC04161H-7628` `Sig - GND - PWR - Sig`).

### <span style="color: #81A1C1;">**2.2 Stage 1 Practitioner Prompt**</span>

```text
We are designing a 4-layer circular 8-channel digital PDM MEMS microphone array board (80 mm diameter, M3 mounting holes) that connects to an FPGA host over a 2x10 2.54 mm IDC header, powered from 5V on the header with an ultra-low-noise 3.3V LDO on-board.

Do NOT create any KiCad files yet. Query `pcbparts.dev` (`get_design_rules` / `board_search`) if helpful and write `ARCHITECTURE.md` covering:
1. Functional block diagram and signal grouping (4 stereo PDM pairs sharing buffered PDM_CLK).
2. Power tree, current budget, LDO dropout/thermal margin, and per-IC decoupling strategy.
3. Clock fanout & signal-integrity plan (series termination resistors on PDM_CLK/DATA, solid internal GND reference plane).
4. Recommended 4-layer JLCPCB stackup (`JLC04161H-7628`, `0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias) and mechanical keepouts (bottom-port vs. top-port mic acoustic holes).
Stop for my review once `ARCHITECTURE.md` is written.
```

---

## <span style="color: #88C0D0;">**3. Stage 2: Part Selection & Datasheet Pinout Gate (`BOM_CONNECTIONS.md`)**</span>

### <span style="color: #81A1C1;">**3.1 Anti-Hallucination Sourcing via `pcbparts.dev` MCP & Pin Matrix**</span>

This is the <span style="color: #EBCB8B;">**most critical anti-hallucination step**</span>. Practitioners instruct the AI to use the global `pcbparts.dev` MCP server + PDF datasheets to:

1. Search live JLCPCB/LCSC stock (`jlc_search` with `library_type="no_fee"`, verified via `jlc_stock_check` and `part_lifecycle`), prioritizing <span style="color: #EBCB8B;">**JLCPCB Basic & Preferred parts**</span> (zero feeder setup fee) over <span style="color: #EBCB8B;">**Extended parts**</span> (which incur a \$3 feeder loading fee per unique part type) and rejecting `NRND`/`Obsolete` ICs.
2. Check reference designs (`board_search` across ~470 open-source boards) plus actual manufacturer PDF datasheets for every IC/sensor/connector, and transcribe an explicit <span style="color: #EBCB8B;">**pin-by-pin table**</span> (`Pin #`, `Datasheet Name`, `Electrical Type`, `Connected Net`) into `BOM_CONNECTIONS.md`.
3. Fetch missing KiCad symbols, footprints, and 3D STEP models via `pcbparts.dev` (`cse_get_kicad` / `jlc_get_pinout`) or local `easyeda2kicad --full --lcsc_id=Cxxxx`.

### <span style="color: #81A1C1;">**3.2 Stage 2 Practitioner Prompt & Human Gate 1**</span>

```text
`ARCHITECTURE.md` is approved. Now perform part selection and pinout verification using `pcbparts.dev` MCP:
1. Use `jlc_search` (`library_type="no_fee"`), `jlc_stock_check`, and `part_lifecycle` to select active, in-stock MPNs and LCSC part numbers (`Cxxxx`), flagging any Extended parts.
2. Read the PDF datasheets (and cross-check `jlc_get_pinout` / `board_search`) for the MEMS microphone, clock buffer, and LDO. Verify supply voltage ranges, L/R channel-select strapping pins, and acoustic port location (top vs. bottom port).
3. Write `BOM_CONNECTIONS.md` containing the full BOM table and an explicit pin-by-pin net assignment table for every IC and the 2x10 FPGA header.
Do NOT generate schematic files until I approve `BOM_CONNECTIONS.md`.
```

> [!WARNING]
> **Human Gate 1 (Datasheet Cross-Check):** Practitioners spend 3–5 minutes checking IC pin numbers, `L/R` strapping pins, connector pinout mirroring (male vs. female header orientation), and active-low enable/reset pins in `BOM_CONNECTIONS.md` against PDF datasheets. Fixing a swapped pin here takes 5 seconds; missing it ruins the fabricated board.

---

## <span style="color: #88C0D0;">**4. Stage 3: Hybrid Schematic Capture & Headless ERC (`.kicad_sch`)**</span>

### <span style="color: #81A1C1;">**4.1 `KiCAD-MCP-Server` + Python Synthesis**</span>

Once `BOM_CONNECTIONS.md` is locked, the AI builds clean `.kicad_sch` sheets in KiCad 10 using **`mixelpixx/KiCAD-MCP-Server`** (including its built-in schematic legibility checks and KiCad 10 assembly variant support) supplemented by deterministic Python scripts (`kiutils` / `SKiDL`) when instantiating high-channel-count repetitive blocks, then renders sheets to PNG (`kicad-cli sch export svg` + `rsvg-convert`) and iterates until headless `kicad-cli sch erc` passes with zero errors.

### <span style="color: #81A1C1;">**4.2 Stage 3 Practitioner Prompt**</span>

```text
`BOM_CONNECTIONS.md` is approved.
1. Pull any missing custom symbols/footprints/3D STEP models into the subproject library (`cse_get_kicad` or `easyeda2kicad`) and configure project-local `sym-lib-table` and `fp-lib-table`.
2. Using `KiCAD-MCP-Server` (and Python generators where repetitive), create clean, legible KiCad 10 schematic sheets (Power & LDO, Clock Buffer & Header, and 8x MEMS Mic Channels with local 100 nF + 1 uF decoupling). Populate each symbol's `LCSC` and `MPN` fields.
3. Run `kicad-cli sch erc --format json --severity-error`, export schematic sheets to PNG via `kicad-cli sch export svg` + `rsvg-convert`, inspect the PNGs visually for readability/overlaps, and resolve all ERC errors/warnings.
```

---

## <span style="color: #88C0D0;">**5. Stage 4: Board Layout, Placement, Routing & Planes (`.kicad_pcb`)**</span>

### <span style="color: #81A1C1;">**5.1 Deterministic Four-Step Layout Sequence**</span>

Practitioners never let an LLM guess raw trace coordinates by hand. Instead, they split physical board design into four deterministic sub-steps:

1. <span style="color: #EBCB8B;">**Load JLCPCB Standard PCBA DRC Constraints First:**</span> Configure `.kicad_pro` with conservative JLCPCB margins (`0.15 mm` / `6 mil` min track/clearance, `0.3 mm` drill / `0.6 mm` pad vias, `0.3 mm` edge clearance, `JLC04161H-7628` 4-layer stackup when 4L) so every subsequent step is policed by real fab limits.
2. <span style="color: #EBCB8B;">**Board Outline & Parametric Placement (`pcbnew` / `kipy`):**</span> Use deterministic Python trigonometry to draw `Edge.Cuts`, place M3 mounting holes, position array elements (LEDs, PTH breadboard pads, or 8–64 mics at exact polar/Cartesian coordinates), place each `100 nF` decoupling cap within `< 1.5 mm` of its IC `VDD` pin, and place ESD diodes right at connector pads.
3. <span style="color: #EBCB8B;">**Trace Routing (`pcbnew` + `Freerouting`):**</span> Route critical nets first (clock trunks, buck switching hot loops, wide power rails), then export Specctra `.dsn` to headless `Freerouting` (`~/.local/share/freerouting/freerouting.jar`) to route remaining signals and import `.ses`.
4. <span style="color: #EBCB8B;">**Planes & Stitching Vias:**</span> Pour continuous `GND` and power copper zones via `pcbnew.ZONE_FILLER` and add perimeter and return-path ground stitching vias.

### <span style="color: #81A1C1;">**5.2 Stage 4 Practitioner Prompt**</span>

```text
Proceed to 4-layer PCB layout (`JLC04161H-7628` stackup — `F.Cu`: Signals/Components, `In1.Cu`: Solid GND, `In2.Cu`: 3V3 Power, `B.Cu`: Bottom Signals + GND pour):
1. Configure JLCPCB Standard PCBA DRC rules (`0.15 mm` min trace/space, `0.5 mm` power traces, `0.3/0.6 mm` vias).
2. Write a deterministic Python `pcbnew`/`kipy` placement script in `sw/subprojects/<board>/` for `Edge.Cuts` (80 mm circle), 4x M3 mounting holes, acoustic port keepouts if bottom-ported, and exact polar placement for the 8 mics (`R = 35 mm`, every 45 degrees) with tight local decoupling (`< 2 mm` from VDD).
3. Route critical clock/power nets, run headless `Freerouting` (`.dsn` -> `.ses`) to 0 unrouted nets, refill all copper zones, and add GND stitching vias.
4. Export per-layer copper/silkscreen PNGs and run `kicad-cli pcb drc --format json` until 0 DRC violations and 0 unconnected nets remain.
```

---

## <span style="color: #88C0D0;">**6. Stage 5: 3D Render & Mechanical Audit (`PNG` & `.step`)**</span>

### <span style="color: #81A1C1;">**6.1 Physical Clearance & Silkscreen Inspection**</span>

Passing 2D DRC does <span style="color: #EBCB8B;">**not**</span> catch mechanical mistakes—such as a USB-C receptacle recessed too far inland so a cable plug hits the board edge, silkscreen labels printed over exposed solder pads or acoustic holes, or tall caps colliding with a mating connector. With KiCad 10's official STEP 3D libraries (`kicad-packages3d`), practitioners generate multi-angle raytraced 3D PNGs (`kicad-cli pcb render`) and a full `.step` assembly (`kicad-cli pcb export step`, ready for `build123d` enclosure checks).

### <span style="color: #81A1C1;">**6.2 Stage 5 Practitioner Prompt & Human Gate 2**</span>

```text
Generate top, bottom, and 45-degree isometric 3D raytraced renders using `kicad-cli pcb render --quality high` along with a full 3D `.step` mechanical model:
1. Visually inspect all 3D PNGs to verify connector overhang/orientation, silkscreen legibility, Pin-1 dot visibility next to every IC, and zero silkscreen overlapping pads or mic ports.
2. Share the rendered images so I can review the layout and 3D mechanical fit before final sign-off.
```

> [!NOTE]
> **Human Gate 2 (Interactive GUI / 3D Inspection):** At this gate, engineers open the `.kicad_pcb` in the KiCad 10 GUI for 5 minutes—spinning the 3D viewer (`Alt+3`) and optionally tweaking 1–2 critical clock or switching-loop traces with KiCad's interactive push-and-shove router.

---

## <span style="color: #88C0D0;">**7. Stage 6: Pre-Flight Physics, Thermal & DFM Audit (`AUDIT.md`)**</span>

### <span style="color: #81A1C1;">**7.1 `aklofas/kicad-happy` Physics & EMC Skills + Divider Math**</span>

Because KiCad's built-in DRC only checks geometric spacing and netlist connectivity—not *whether your circuit physics actually works*—practitioners invoke **`aklofas/kicad-happy`** skills alongside `kicad-cli` to run deterministic electrical parsers: tracing power trees, computing buck/LDO feedback-divider voltages, checking RC filter cutoffs, auditing connector signal-to-ground/ESD ratios, running EMC pre-compliance rules, and executing `ngspice` checks. For adjustable regulators, `kicad-happy` verifies feedback divider output tolerances directly against datasheet reference voltages:

$$
V_{\text{out}} = V_{\text{ref}} \left(1 + \frac{R_{\text{top}}}{R_{\text{bot}}}\right)
$$

### <span style="color: #81A1C1;">**7.2 Stage 6 Practitioner Prompt**</span>

```text
Run a full pre-flight engineering audit on `.kicad_sch` and `.kicad_pcb` using `aklofas/kicad-happy` skills and `kicad-cli`, and write `AUDIT.md`:
1. Run `kicad-cli sch erc` and `kicad-cli pcb drc --schematic-parity` to confirm 100% schematic-to-PCB parity, 0 unconnected pads, and 0 DRC violations.
2. Execute `kicad-happy` power-tree, regulator divider math, RC cutoff, ESD coverage, and EMC pre-compliance audits; confirm stereo PDM mic pairs have opposite `L/R` strapping levels on each shared data line and verify power trace widths against peak current (IPC-2221).
3. Check DFM hazards: isolated copper islands, vias inside SMT pads without VIPPO specification, silkscreen-on-pad, and minimum annular rings.
```

---

## <span style="color: #88C0D0;">**8. Stage 7: Turnkey Vendor Export & Portal Sign-Off**</span>

### <span style="color: #81A1C1;">**8.1 Production Package & SMT Rotation Offsets**</span>

To order assembled boards (JLCPCB Standard PCBA), three synchronized deliverables are generated from a shared `KiBot` profile:

1. <span style="color: #EBCB8B;">**`gerbers.zip`:**</span> Copper layers, solder mask, silkscreen, paste, `Edge.Cuts`, and Excellon `.drl` PTH/NPTH drill files.
2. <span style="color: #EBCB8B;">**`bom_jlcpcb.csv`:**</span> Exact columns `Comment, Designator, Footprint, LCSC Part #` (cross-checked live via `pcbparts.dev` `jlc_stock_check`).
3. <span style="color: #EBCB8B;">**`cpl_jlcpcb.csv` (Pick-and-Place):**</span> Exact columns `Designator, Mid X, Mid Y, Layer, Rotation` with `KiBot`'s built-in `JLC-rotations` corrections applied automatically for SOT-23, QFN, diode, and MEMS footprints, plus `ibom.html` (`InteractiveHtmlBom`).

### <span style="color: #81A1C1;">**8.2 Stage 7 Practitioner Prompt & Human Gate 3**</span>

```text
`AUDIT.md` looks clean. Generate the turnkey JLCPCB Standard PCBA release package using `KiBot`:
1. Export `gerbers.zip` (Gerber X2 + Excellon drills), `bom_jlcpcb.csv`, rotation-corrected `cpl_jlcpcb.csv`, `board.step`, and `ibom.html`.
2. Run a final live `jlc_stock_check` via `pcbparts.dev` across `bom_jlcpcb.csv` to verify live stock and summarize Basic/Preferred vs. Extended part counts, flagging any footprints requiring Pin-1 rotation attention in JLCPCB's previewer.
```

> [!CAUTION]
> **Human Gate 3 (Mandatory Vendor Portal 3D Placement Preview):** Never skip JLCPCB's interactive online PCBA placement viewer after uploading `gerbers.zip`, `bom_jlcpcb.csv`, and `cpl_jlcpcb.csv`. Visually confirm **Pin-1 dots, diode cathode bars, connector orientations, and MEMS mic acoustic port alignment** in JLCPCB's live 2D/3D render—clicking `"Rotate 90°"` in their web UI if any IC is rotated—before paying for fabrication.
