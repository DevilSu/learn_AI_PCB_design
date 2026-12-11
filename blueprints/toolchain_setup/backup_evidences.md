# <span style="color: #88C0D0;">**Stage 1 (`toolchain_setup`): Empirical Verification & Backup Evidences**</span>

### <span style="color: #81A1C1;">**Filename:** `backup_evidences.md`</span>

| <span style="color: #EBCB8B;">**Field**</span> | <span style="color: #EBCB8B;">**Details**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**Rule ID**</span> | `RULE-EVID-001` |
| <span style="color: #EBCB8B;">**Subproject**</span> | `toolchain_setup` ([overall.md](overall.md)) |
| <span style="color: #EBCB8B;">**Created**</span> | 2026-12-09 19:48 PST |
| <span style="color: #EBCB8B;">**Modified**</span> | 2026-12-10 17:31 PST |
| <span style="color: #EBCB8B;">**Status**</span> | <span style="color: #A3BE8C;">**Completed & Verified (6/6 Steps Passed — 2026-12-10 17:30:18)**</span> |

---

## <span style="color: #88C0D0;">**Table of Contents**</span>
- [<span style="color: #88C0D0;">**Step 1.1: Native KiCad 10 PPA, 3D STEP Models & CLI Helpers (`apt`)**</span>](#step-11)
- [<span style="color: #88C0D0;">**Step 1.2: Shared Workspace Python `.venv` (`sw/common/setup_env.sh`)**</span>](#step-12)
- [<span style="color: #88C0D0;">**Step 1.3: Headless `Freerouting` CLI Autorouter (`freerouting.jar`)**</span>](#step-13)
- [<span style="color: #88C0D0;">**Step 1.4: Global `aklofas/kicad-happy` Physics & EMC Skills**</span>](#step-14)
- [<span style="color: #88C0D0;">**Step 1.5: Global `pcbparts.dev` & `KiCAD-MCP-Server` Configuration**</span>](#step-15)
- [<span style="color: #88C0D0;">**Step 1.6: Shared JLCPCB PCBA Baseline & End-to-End Smoke Board**</span>](#step-16)

---

<a id="step-11"></a>
## <span style="color: #88C0D0;">**Step 1.1: Native KiCad 10 PPA, 3D STEP Models & CLI Helpers (`apt`)**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:26:18)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `bash sw/subprojects/toolchain_setup/verify_step_1_1_host_apt.sh`
- <span style="color: #EBCB8B;">**Empirical Output Log:**</span>
  ```text
  === [Step 1.1] Checking Host APT Binaries & KiCad 10 Libraries ===
  kicad-cli version: 10.0.8
  Initializing ~/.config/kicad/10.0 global library tables (idempotent)...
  Symbol libraries (.kicad_sym): 223
  Footprint libraries (.pretty): 155
  3D model libraries (.3dshapes): 105
  rsvg-convert: rsvg-convert version 2.61.3
  java: openjdk version "25.0.5.1" 2026-11-17
  === [Step 1.1] PASSED ===
  ```

---

<a id="step-12"></a>
## <span style="color: #88C0D0;">**Step 1.2: Shared Workspace Python `.venv` (`sw/common/setup_env.sh`)**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:26:20)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/verify_step_1_2_python_env.py`
- <span style="color: #EBCB8B;">**Empirical Output Log:**</span>
  ```text
  === [Step 1.2] Verifying sw/common/.venv Python Bridge ===
  pcbnew.Version(): 10.0.8
  In-memory pcbnew.BOARD + PCB_TRACK allocation: OK
  kipy module:          .../sw/common/.venv/lib/python3.14/site-packages/kipy/__init__.py
  kiutils version:      OK (1.4.8)
  skidl version:        3.0.0
  easyeda2kicad module: .../sw/common/.venv/lib/python3.14/site-packages/easyeda2kicad/__init__.py
  kibot CLI:            KiBot 1.9.1 - Copyright 2018-2026, Salvador E. Tropea/INTI/John Beard - License: AGPL v3
  easyeda2kicad CLI:    OK
  === [Step 1.2] PASSED ===
  ```

---

<a id="step-13"></a>
## <span style="color: #88C0D0;">**Step 1.3: Headless `Freerouting` CLI Autorouter (`freerouting.jar`)**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:27:15)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/verify_step_1_3_freerouting.py`
- <span style="color: #EBCB8B;">**Empirical Output Log:**</span>
  ```text
  === [Step 1.3] Verifying Headless Freerouting DSN -> SES Round-Trip ===
  Freerouting JAR: /home/devilsu/.local/share/freerouting/freerouting.jar (63.2 MB)
  Exported Specctra DSN: 2280 bytes
  Generated Specctra SES: 962 bytes
  Imported copper track/via segments: 6
  === [Step 1.3] PASSED ===
  ```

---

<a id="step-14"></a>
## <span style="color: #88C0D0;">**Step 1.4: Global `aklofas/kicad-happy` Physics & EMC Skills**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-09 19:53:13)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `bash sw/subprojects/toolchain_setup/verify_step_1_4_kicad_happy.sh`
- <span style="color: #EBCB8B;">**Empirical Output Log:**</span>
  ```text
  Cloning plugin from https://github.com/aklofas/kicad-happy.git...
    [ok]    kicad-happy
            skills      : 11 installed (bom, datasheets, digikey, element14, emc, jlcpcb, kicad, lcsc, mouser, pcbway, spice)
            Installed to /home/devilsu/.gemini/config/plugins/kicad-happy

  === [Step 1.4] Verifying Global aklofas/kicad-happy Plugin & Analyzers ===
  Verified all 11 global kicad-happy skills under /home/devilsu/.gemini/config/plugins/kicad-happy/skills/
  Running kicad-happy KiCad 10 top-level sheet & regulator divider physics tests...
  Ran 9 tests in 0.100s — OK (test_top_level_sheets_kicad10.py)
  Ran 5 tests in 0.356s — OK (test_what_if_regulator_vout.py)
  Ran 25 tests in 0.020s — OK (test_switching_loop_pads.py)
  analyze_schematic.py JSON keys: ['analyzer_type', 'annotation_issues', 'assessments', 'audience_summary', 'bom', 'bom_lock', 'bus_topology', 'capability_mode_ref']
  === [Step 1.4] PASSED ===
  ```

---

<a id="step-15"></a>
## <span style="color: #88C0D0;">**Step 1.5: Global `pcbparts.dev` & `KiCAD-MCP-Server` Configuration**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-09 19:53:16)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `python3 sw/subprojects/toolchain_setup/verify_step_1_5_mcp_servers.py`
- <span style="color: #EBCB8B;">**Empirical Output Log:**</span>
  ```text
  === [Step 1.5] Verifying Global ~/.gemini/config/mcp_config.json & MCP Handshakes ===
  --- Testing remote Streamable HTTP MCP: https://pcbparts.dev/mcp ---
  pcbparts initialize OK: {'name': 'pcbparts', 'version': '0.10.22'}
  pcbparts tools/list count: 17 (jlc_stock_check, jlc_search, jlc_search_help, jlc_stock_history, jlc_get_part, jlc_get_parts...)
  pcbparts jlc_search sample (1k 0603 no_fee): {"results":[{"lcsc":"C21190","model":"0603WAF1001T5E","manufacturer":"UNI-ROYAL(Uniroyal Elec)","package":"0603"...
  --- Testing local stdio MCP: KiCAD-MCP-Server ---
  kicad MCP initialize OK: {'name': 'kicad-mcp-server', 'version': '2.10.0', 'description': 'MCP server for KiCAD PCB design operations'}
  kicad MCP core tools/list count: 260 (e.g. list_tool_categories, get_category_tools, search_tools, create_project, open_project, open_board)
  === [Step 1.5] PASSED ===
  ```

---

<a id="step-16"></a>
## <span style="color: #88C0D0;">**Step 1.6: Shared JLCPCB PCBA Baseline & End-to-End Smoke Board**</span>

- <span style="color: #EBCB8B;">**Verdict:**</span> <span style="color: #A3BE8C;">**PASSED (2026-12-10 17:29:58)**</span>
- <span style="color: #EBCB8B;">**Reproducibility Command:**</span> `sw/common/.venv/bin/python sw/subprojects/toolchain_setup/run_e2e_smoke_pipeline.py`
- <span style="color: #EBCB8B;">**Empirical Output Log (`kicad-cli`, `Freerouting`, `KiBot`, and `kicad-happy`):**</span>
  ```text
  === [Step 1.6] Running End-to-End Headless KiCad 10 JLCPCB Smoke Pipeline ===
  ERC error violations: 0
  DRC error violations: 0, unconnected: 0, parity issues: 0
  2D PNG rendered: .../smoke_board/fab_release/2d_top.png (19324 bytes)
  3D PNG rendered: .../smoke_board/fab_release/3d_top.png (12817 bytes, raytracing 0.263 s)
  3D STEP exported: .../smoke_board/fab_release/smoke_board.step (211247 bytes)
  KiBot artifact verified: gerbers.zip (13464 bytes, 13 Protel Gerber + Excellon drill files)
  KiBot artifact verified: bom_jlcpcb.csv (192 bytes)
  KiBot artifact verified: cpl_jlcpcb.csv (108 bytes)
  KiBot artifact verified: ibom.html (169340 bytes)
  === [Step 1.6] PASSED ===

  --- bom_jlcpcb.csv ---
  "Comment","Designator","Footprint","LCSC Part #"
  "LED_Green","D1","LED_0603_1608Metric","C2286"
  "5V_IN","J1","PinHeader_1x02_P2.54mm_Vertical","C492401"
  "1k","R1","R_0603_1608Metric","C21190"

  --- cpl_jlcpcb.csv ---
  Designator,Mid X,Mid Y,Layer,Rotation
  "D1",119.0000,-112.0000,top,0.0000
  "R1",113.0000,-107.0000,top,0.0000

  --- kicad-happy analyze_pcb.py ---
  {'analyzer_type': 'pcb', 'kicad_version': '10.0',
   'statistics': {'footprint_count': 3, 'smd_count': 2, 'tht_count': 1,
                  'copper_layers_used': 2, 'track_segments': 7, 'via_count': 1,
                  'zone_count': 1, 'total_track_length_mm': 33.63,
                  'board_width_mm': 25.0, 'board_height_mm': 20.0,
                  'routing_complete': True, 'unrouted_net_count': 0}}
  ```
- <span style="color: #EBCB8B;">**Multimodal Visual Audit Summary:**</span> Inspected rendered `3d_top.png` and `2d_top.png` directly—confirmed populated 3D `PinHeader_1x02`, `0603` resistor, and `0603` green LED bodies, `45 deg` routed traces, `0.3/0.6 mm` `GND` return via, and zero silkscreen-on-pad overlaps.
