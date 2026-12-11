#!/usr/bin/env python3
"""Step 1.3 Verification: Headless Freerouting CLI Autorouter round-trip via pcbnew."""
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    print("=== [Step 1.3] Verifying Headless Freerouting DSN -> SES Round-Trip ===")
    import pcbnew

    jar_path = Path.home() / ".local" / "share" / "freerouting" / "freerouting.jar"
    if not jar_path.is_file():
        raise FileNotFoundError(f"Missing Freerouting JAR at {jar_path}")
    print(f"Freerouting JAR: {jar_path} ({jar_path.stat().st_size / (1024*1024):.1f} MB)")

    fp_dir = Path("/usr/share/kicad/footprints/Resistor_SMD.pretty")
    if not fp_dir.is_dir():
        raise FileNotFoundError(f"Missing stock footprint dir: {fp_dir}")

    with tempfile.TemporaryDirectory(prefix="freerouting_smoke_") as tmp:
        tmp_dir = Path(tmp)
        board = pcbnew.BOARD()

        # Draw 20 mm x 15 mm rectangular Edge.Cuts outline
        corners = [(0, 0), (20, 0), (20, 15), (0, 15)]
        for i in range(4):
            x1, y1 = corners[i]
            x2, y2 = corners[(i + 1) % 4]
            seg = pcbnew.PCB_SHAPE(board)
            seg.SetShape(pcbnew.SHAPE_T_SEGMENT)
            seg.SetLayer(pcbnew.Edge_Cuts)
            seg.SetWidth(pcbnew.FromMM(0.1))
            seg.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
            seg.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
            board.Add(seg)

        # Create 2 nets
        net_a = pcbnew.NETINFO_ITEM(board, "NET_A")
        net_b = pcbnew.NETINFO_ITEM(board, "NET_B")
        board.Add(net_a)
        board.Add(net_b)

        # Load two R_0603_1608Metric footprints
        fp1 = pcbnew.FootprintLoad(str(fp_dir), "R_0603_1608Metric")
        fp2 = pcbnew.FootprintLoad(str(fp_dir), "R_0603_1608Metric")
        fp1.SetReference("R1")
        fp2.SetReference("R2")
        fp1.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(5.0), pcbnew.FromMM(7.5)))
        fp2.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(15.0), pcbnew.FromMM(7.5)))
        board.Add(fp1)
        board.Add(fp2)

        for pad in fp1.Pads():
            pad.SetNet(net_a if pad.GetNumber() == "1" else net_b)
        for pad in fp2.Pads():
            pad.SetNet(net_a if pad.GetNumber() == "1" else net_b)

        pcb_path = tmp_dir / "test.kicad_pcb"
        dsn_path = tmp_dir / "test.dsn"
        ses_path = tmp_dir / "test.ses"
        pcbnew.SaveBoard(str(pcb_path), board)

        ok_dsn = pcbnew.ExportSpecctraDSN(board, str(dsn_path))
        assert ok_dsn and dsn_path.is_file(), "ExportSpecctraDSN failed"
        print(f"Exported Specctra DSN: {dsn_path.stat().st_size} bytes")

        cmd = [
            "java",
            "-Djava.awt.headless=true",
            "-jar",
            str(jar_path),
            "-de",
            str(dsn_path),
            "-do",
            str(ses_path),
            "-mp",
            "10",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        if res.returncode != 0 or not ses_path.is_file():
            print("STDOUT:", res.stdout[-1500:])
            print("STDERR:", res.stderr[-1500:])
            raise RuntimeError(f"Freerouting failed (rc={res.returncode})")

        print(f"Generated Specctra SES: {ses_path.stat().st_size} bytes")
        ok_ses = pcbnew.ImportSpecctraSES(board, str(ses_path))
        assert ok_ses, "ImportSpecctraSES failed"

        tracks = list(board.GetTracks())
        print(f"Imported copper track/via segments: {len(tracks)}")
        assert len(tracks) >= 2, f"Expected >=2 routed tracks, got {len(tracks)}"

    print("=== [Step 1.3] PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
