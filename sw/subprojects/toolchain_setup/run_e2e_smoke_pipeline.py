#!/usr/bin/env python3
"""Step 1.6 Verification: End-to-End Headless KiCad 10 -> Freerouting -> ERC/DRC -> 3D/2D -> KiBot JLCPCB Smoke Pipeline."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
SMOKE_DIR = REPO_ROOT / "hw" / "subprojects" / "toolchain_setup" / "smoke_board"
FAB_DIR = SMOKE_DIR / "fab_release"
KIBOT_CFG = REPO_ROOT / "hw" / "common" / "jlcpcb_pcba.kibot.yaml"
VENV_BIN = REPO_ROOT / "sw" / "common" / ".venv" / "bin"

UUID_ROOT = "10000000-0000-4000-8000-000000000000"
UUID_J1 = "10000000-0000-4000-8000-000000000001"
UUID_R1 = "10000000-0000-4000-8000-000000000002"
UUID_D1 = "10000000-0000-4000-8000-000000000003"


def build_smoke_project_files() -> tuple[Path, Path]:
    """Generate a self-contained, parity-clean KiCad 10 schematic + project for J1 + R1 + D1."""
    SMOKE_DIR.mkdir(parents=True, exist_ok=True)
    if FAB_DIR.exists():
        shutil.rmtree(FAB_DIR)
    FAB_DIR.mkdir(parents=True, exist_ok=True)

    pro_path = SMOKE_DIR / "smoke_board.kicad_pro"
    sch_path = SMOKE_DIR / "smoke_board.kicad_sch"
    pcb_path = SMOKE_DIR / "smoke_board.kicad_pcb"

    # JLCPCB Standard PCBA conservative design rules in .kicad_pro
    pro_data = {
        "board": {
            "design_settings": {
                "defaults": {"board_outline_line_width": 0.1},
                "rules": {
                    "min_clearance": 0.15,
                    "min_track_width": 0.15,
                    "min_via_annular_width": 0.13,
                    "min_via_diameter": 0.6,
                    "min_through_hole_diameter": 0.3,
                    "min_copper_edge_clearance": 0.3,
                },
            }
        },
        "meta": {"filename": "smoke_board.kicad_pro", "version": 1},
    }
    pro_path.write_text(json.dumps(pro_data, indent=2) + "\n")

    # Self-contained KiCad schematic with embedded 2-pin passive lib_symbols so pin coords & ERC types are exact
    sch_text = f"""(kicad_sch
  (version 20250114)
  (generator "eeschema")
  (generator_version "10.0")
  (uuid "{UUID_ROOT}")
  (paper "A4")
  (lib_symbols
    (symbol "Smoke:Conn_01x02"
      (pin_names (offset 1.016))
      (exclude_from_sim no)
      (in_bom yes)
      (on_board yes)
      (property "Reference" "J" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Conn_01x02" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Conn_01x02_1_1"
        (rectangle (start -1.27 1.27) (end 1.27 -3.81) (stroke (width 0.254) (type default)) (fill (type background)))
        (pin passive line (at -3.81 0 0) (length 2.54) (name "Pin_1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at -3.81 -2.54 0) (length 2.54) (name "Pin_2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Smoke:R_0603"
      (pin_numbers hide)
      (pin_names (offset 0))
      (exclude_from_sim no)
      (in_bom yes)
      (on_board yes)
      (property "Reference" "R" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "1k" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "R_0603_1_1"
        (rectangle (start -2.032 0.889) (end 2.032 -0.889) (stroke (width 0.254) (type default)) (fill (type none)))
        (pin passive line (at -3.81 0 0) (length 1.778) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 1.778) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
    (symbol "Smoke:LED_0603"
      (pin_numbers hide)
      (pin_names (offset 1.016) hide)
      (exclude_from_sim no)
      (in_bom yes)
      (on_board yes)
      (property "Reference" "D" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (property "Value" "LED_Green" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "LED_0603_1_1"
        (polyline (pts (xy -1.27 -1.27) (xy -1.27 1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 1.27 -1.27) (xy 1.27 1.27) (xy -1.27 0) (xy 1.27 -1.27)) (stroke (width 0.254) (type default)) (fill (type none)))
        (pin passive line (at -3.81 0 0) (length 2.54) (name "K" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 0 180) (length 2.54) (name "A" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
      )
    )
  )
  (symbol
    (lib_id "Smoke:Conn_01x02")
    (at 80.01 80.01 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (uuid "{UUID_J1}")
    (property "Reference" "J1" (at 80.01 76.2 0) (effects (font (size 1.27 1.27))))
    (property "Value" "5V_IN" (at 80.01 86.36 0) (effects (font (size 1.27 1.27))))
    (property "Footprint" "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical" (at 80.01 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at 80.01 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "LCSC" "C492401" (at 80.01 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (pin "1" (uuid "20000000-0000-4000-8000-000000000011"))
    (pin "2" (uuid "20000000-0000-4000-8000-000000000012"))
    (instances (project "smoke_board" (path "/{UUID_ROOT}" (reference "J1") (unit 1))))
  )
  (symbol
    (lib_id "Smoke:R_0603")
    (at 100.33 80.01 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (uuid "{UUID_R1}")
    (property "Reference" "R1" (at 100.33 76.2 0) (effects (font (size 1.27 1.27))))
    (property "Value" "1k" (at 100.33 83.82 0) (effects (font (size 1.27 1.27))))
    (property "Footprint" "Resistor_SMD:R_0603_1608Metric" (at 100.33 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at 100.33 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "LCSC" "C21190" (at 100.33 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (pin "1" (uuid "20000000-0000-4000-8000-000000000021"))
    (pin "2" (uuid "20000000-0000-4000-8000-000000000022"))
    (instances (project "smoke_board" (path "/{UUID_ROOT}" (reference "R1") (unit 1))))
  )
  (symbol
    (lib_id "Smoke:LED_0603")
    (at 120.65 80.01 180)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (uuid "{UUID_D1}")
    (property "Reference" "D1" (at 120.65 76.2 0) (effects (font (size 1.27 1.27))))
    (property "Value" "LED_Green" (at 120.65 83.82 0) (effects (font (size 1.27 1.27))))
    (property "Footprint" "LED_SMD:LED_0603_1608Metric" (at 120.65 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "~" (at 120.65 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (property "LCSC" "C2286" (at 120.65 80.01 0) (effects (font (size 1.27 1.27)) hide))
    (pin "1" (uuid "20000000-0000-4000-8000-000000000031"))
    (pin "2" (uuid "20000000-0000-4000-8000-000000000032"))
    (instances (project "smoke_board" (path "/{UUID_ROOT}" (reference "D1") (unit 1))))
  )
  (wire (pts (xy 76.2 80.01) (xy 76.2 71.12)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000001"))
  (wire (pts (xy 76.2 71.12) (xy 96.52 71.12)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000002"))
  (wire (pts (xy 96.52 71.12) (xy 96.52 80.01)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000003"))
  (wire (pts (xy 104.14 80.01) (xy 116.84 80.01)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000004"))
  (wire (pts (xy 124.46 80.01) (xy 124.46 88.9)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000005"))
  (wire (pts (xy 124.46 88.9) (xy 76.2 88.9)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000006"))
  (wire (pts (xy 76.2 88.9) (xy 76.2 82.55)) (stroke (width 0) (type default)) (uuid "30000000-0000-4000-8000-000000000007"))
  (label "VCC_5V" (at 86.36 71.12 0) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "40000000-0000-4000-8000-000000000001"))
  (label "LED_ANODE" (at 110.49 80.01 0) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "40000000-0000-4000-8000-000000000002"))
  (label "GND" (at 100.33 88.9 0) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "40000000-0000-4000-8000-000000000003"))
  (sheet_instances
    (path "/" (page "1"))
  )
)
"""
    sch_path.write_text(sch_text)
    return sch_path, pcb_path


def build_and_route_pcb(pcb_path: Path) -> None:
    import pcbnew

    board = pcbnew.BOARD()
    # Set 25 mm x 20 mm Edge.Cuts rectangle at (100, 100) to (125, 120)
    x0, y0, w, h = 100.0, 100.0, 25.0, 20.0
    pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    for i in range(4):
        seg = pcbnew.PCB_SHAPE(board)
        seg.SetShape(pcbnew.SHAPE_T_SEGMENT)
        seg.SetLayer(pcbnew.Edge_Cuts)
        seg.SetWidth(pcbnew.FromMM(0.15))
        seg.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(pts[i][0]), pcbnew.FromMM(pts[i][1])))
        seg.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(pts[(i + 1) % 4][0]), pcbnew.FromMM(pts[(i + 1) % 4][1])))
        board.Add(seg)

    net_vcc = pcbnew.NETINFO_ITEM(board, "VCC_5V")
    net_anode = pcbnew.NETINFO_ITEM(board, "LED_ANODE")
    net_gnd = pcbnew.NETINFO_ITEM(board, "GND")
    for n in (net_vcc, net_anode, net_gnd):
        board.Add(n)

    fp_root = Path("/usr/share/kicad/footprints")
    specs = [
        (
            "J1",
            "5V_IN",
            "C492401",
            UUID_J1,
            fp_root / "Connector_PinHeader_2.54mm.pretty",
            "PinHeader_1x02_P2.54mm_Vertical",
            (105.0, 110.0),
            {"1": net_vcc, "2": net_gnd},
        ),
        (
            "R1",
            "1k",
            "C21190",
            UUID_R1,
            fp_root / "Resistor_SMD.pretty",
            "R_0603_1608Metric",
            (113.0, 107.0),
            {"1": net_vcc, "2": net_anode},
        ),
        (
            "D1",
            "LED_Green",
            "C2286",
            UUID_D1,
            fp_root / "LED_SMD.pretty",
            "LED_0603_1608Metric",
            (119.0, 112.0),
            {"2": net_anode, "1": net_gnd},
        ),
    ]

    for ref, val, lcsc, sym_uuid, lib_dir, fp_name, (px, py), pad_nets in specs:
        fp = pcbnew.FootprintLoad(str(lib_dir), fp_name)
        fp.SetReference(ref)
        fp.SetValue(val)
        fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(px), pcbnew.FromMM(py)))
        fp.SetPath(pcbnew.KIID_PATH(f"/{sym_uuid}"))
        # Move Reference text outside pads to ensure zero silkscreen-over-pad DRC warnings
        fp.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(px), pcbnew.FromMM(py - 2.6)))
        # Add LCSC field for BOM generation
        lcsc_field = pcbnew.PCB_FIELD(fp, len(fp.GetFields()), "LCSC")
        lcsc_field.SetText(lcsc)
        lcsc_field.SetVisible(False)
        fp.Add(lcsc_field)
        board.Add(fp)
        for pad in fp.Pads():
            if pad.GetNumber() in pad_nets:
                pad.SetNet(pad_nets[pad.GetNumber()])

    pcbnew.SaveBoard(str(pcb_path), board)

    # Export Specctra DSN -> run headless Freerouting -> Import SES
    dsn_path = SMOKE_DIR / "smoke_board.dsn"
    ses_path = SMOKE_DIR / "smoke_board.ses"
    jar_path = Path.home() / ".local" / "share" / "freerouting" / "freerouting.jar"

    assert pcbnew.ExportSpecctraDSN(board, str(dsn_path)), "ExportSpecctraDSN failed"
    subprocess.run(
        [
            "java",
            "-Djava.awt.headless=true",
            "-jar",
            str(jar_path),
            "-de",
            str(dsn_path),
            "-do",
            str(ses_path),
            "-mp",
            "15",
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=90,
    )
    assert pcbnew.ImportSpecctraSES(board, str(ses_path)), "ImportSpecctraSES failed"

    # Add a 0.3/0.6 mm GND return stitching via beside D1's GND pad (120.5, 114.0)
    # and a short F.Cu tie to D1 pad 1 so B.Cu GND plane carries a true 2-point return path
    d1_fp = next(fp for fp in board.GetFootprints() if fp.GetReference() == "D1")
    d1_gnd_pad = next(p for p in d1_fp.Pads() if p.GetNumber() == "1")
    via_pos = pcbnew.VECTOR2I(pcbnew.FromMM(121.0), pcbnew.FromMM(114.5))
    via = pcbnew.PCB_VIA(board)
    via.SetPosition(via_pos)
    via.SetWidth(pcbnew.FromMM(0.6))
    via.SetDrill(pcbnew.FromMM(0.3))
    via.SetNet(net_gnd)
    board.Add(via)

    tie = pcbnew.PCB_TRACK(board)
    tie.SetLayer(pcbnew.F_Cu)
    tie.SetWidth(pcbnew.FromMM(0.25))
    tie.SetStart(d1_gnd_pad.GetPosition())
    tie.SetEnd(via_pos)
    tie.SetNet(net_gnd)
    board.Add(tie)

    # Pour B.Cu solid GND plane inside a 0.5 mm inset polygon
    zone = pcbnew.ZONE(board)
    zone.SetLayer(pcbnew.B_Cu)
    zone.SetNet(net_gnd)
    zone.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    zone.SetLocalClearance(pcbnew.FromMM(0.25))
    zone.SetMinThickness(pcbnew.FromMM(0.2))
    outline = zone.Outline()
    outline.NewOutline()
    for zx, zy in [(x0 + 0.5, y0 + 0.5), (x0 + w - 0.5, y0 + 0.5), (x0 + w - 0.5, y0 + h - 0.5), (x0 + 0.5, y0 + h - 0.5)]:
        outline.Append(pcbnew.FromMM(zx), pcbnew.FromMM(zy))
    board.Add(zone)
    filler = pcbnew.ZONE_FILLER(board)
    zones = pcbnew.ZONES()
    zones.append(zone)
    filler.Fill(zones)

    pcbnew.SaveBoard(str(pcb_path), board)
    dsn_path.unlink(missing_ok=True)
    ses_path.unlink(missing_ok=True)


def run_cli_verifications_and_exports(sch_path: Path, pcb_path: Path) -> None:
    erc_json = FAB_DIR / "erc.json"
    drc_json = FAB_DIR / "drc.json"
    svg_dir = FAB_DIR / "svg_layers"
    png_2d = FAB_DIR / "2d_top.png"
    png_3d = FAB_DIR / "3d_top.png"
    step_out = FAB_DIR / "smoke_board.step"

    subprocess.run(
        ["kicad-cli", "sch", "erc", "--format", "json", "--severity-error", "-o", str(erc_json), str(sch_path)],
        check=True,
    )
    erc_data = json.loads(erc_json.read_text())
    erc_errs = sum(len(s.get("violations", [])) for s in erc_data.get("sheets", []))
    print(f"ERC error violations: {erc_errs}")
    assert erc_errs == 0, f"ERC errors found: {json.dumps(erc_data, indent=2)}"

    subprocess.run(
        [
            "kicad-cli",
            "pcb",
            "drc",
            "--format",
            "json",
            "--severity-error",
            "--schematic-parity",
            "-o",
            str(drc_json),
            str(pcb_path),
        ],
        check=True,
    )
    drc_data = json.loads(drc_json.read_text())
    drc_errs = len(drc_data.get("violations", []))
    unconnected = len(drc_data.get("unconnected_items", []))
    parity = len(drc_data.get("schematic_parity", []))
    print(f"DRC error violations: {drc_errs}, unconnected: {unconnected}, parity issues: {parity}")
    assert drc_errs == 0 and unconnected == 0 and parity == 0, f"DRC issues: {json.dumps(drc_data, indent=2)}"

    # Export 2D SVG -> PNG
    svg_dir.mkdir(exist_ok=True)
    subprocess.run(
        [
            "kicad-cli",
            "pcb",
            "export",
            "svg",
            "--layers",
            "F.Cu,B.Cu,F.Silkscreen,Edge.Cuts",
            "--mode-single",
            "--page-size-mode",
            "2",
            "-o",
            str(svg_dir / "board_2d.svg"),
            str(pcb_path),
        ],
        check=True,
    )
    subprocess.run(["rsvg-convert", "-w", "1200", str(svg_dir / "board_2d.svg"), "-o", str(png_2d)], check=True)
    assert png_2d.is_file() and png_2d.stat().st_size > 1000, "2D PNG render missing/empty"
    print(f"2D PNG rendered: {png_2d} ({png_2d.stat().st_size} bytes)")

    # Export 3D PNG + STEP
    subprocess.run(
        ["kicad-cli", "pcb", "render", "-w", "1200", "-h", "900", "-o", str(png_3d), str(pcb_path)],
        check=True,
    )
    assert png_3d.is_file() and png_3d.stat().st_size > 1000, "3D PNG render missing/empty"
    print(f"3D PNG rendered: {png_3d} ({png_3d.stat().st_size} bytes)")

    subprocess.run(["kicad-cli", "pcb", "export", "step", "--subst-models", "-o", str(step_out), str(pcb_path)], check=True)
    assert step_out.is_file() and step_out.stat().st_size > 1000, "STEP export missing/empty"
    print(f"3D STEP exported: {step_out} ({step_out.stat().st_size} bytes)")

    # Run KiBot JLCPCB PCBA Packaging
    kibot_bin = VENV_BIN / "kibot"
    subprocess.run(
        [
            str(kibot_bin),
            "-c",
            str(KIBOT_CFG),
            "-e",
            str(sch_path),
            "-b",
            str(pcb_path),
            "-d",
            str(FAB_DIR),
        ],
        check=True,
    )

    for fname in ("gerbers.zip", "bom_jlcpcb.csv", "cpl_jlcpcb.csv", "ibom.html"):
        fpath = FAB_DIR / fname
        assert fpath.is_file() and fpath.stat().st_size > 0, f"Missing KiBot output: {fpath}"
        print(f"KiBot artifact verified: {fname} ({fpath.stat().st_size} bytes)")


def main() -> int:
    print("=== [Step 1.6] Running End-to-End Headless KiCad 10 JLCPCB Smoke Pipeline ===")
    sch_path, pcb_path = build_smoke_project_files()
    build_and_route_pcb(pcb_path)
    run_cli_verifications_and_exports(sch_path, pcb_path)
    print("=== [Step 1.6] PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
