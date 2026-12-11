#!/usr/bin/env python3
"""Step 1.2 Verification: Shared Python .venv Bridge (pcbnew + pure-Python CAD packages)."""
import subprocess
import sys
from pathlib import Path

VENV_BIN = Path(__file__).resolve().parents[2] / "common" / ".venv" / "bin"


def main() -> int:
    print("=== [Step 1.2] Verifying sw/common/.venv Python Bridge ===")
    import pcbnew
    import kipy
    import kiutils
    import skidl
    import easyeda2kicad

    ver = pcbnew.Version()
    print(f"pcbnew.Version(): {ver}")
    if not ver.startswith("10."):
        raise AssertionError(f"Expected pcbnew 10.x, got {ver}")

    # Test in-memory board creation & track instantiation
    board = pcbnew.BOARD()
    track = pcbnew.PCB_TRACK(board)
    track.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(1.0), pcbnew.FromMM(1.0)))
    track.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(10.0), pcbnew.FromMM(1.0)))
    track.SetWidth(pcbnew.FromMM(0.25))
    board.Add(track)
    assert len(list(board.GetTracks())) == 1, "Failed to add PCB_TRACK in-memory"
    print("In-memory pcbnew.BOARD + PCB_TRACK allocation: OK")

    print(f"kipy module:          {kipy.__file__}")
    print(f"kiutils version:      {getattr(kiutils, '__version__', 'OK')}")
    print(f"skidl version:        {skidl.__version__}")
    print(f"easyeda2kicad module: {easyeda2kicad.__file__}")

    kibot_out = subprocess.check_output([str(VENV_BIN / "kibot"), "--version"], text=True).strip()
    print(f"kibot CLI:            {kibot_out}")
    easy_out = subprocess.check_output([str(VENV_BIN / "easyeda2kicad"), "--help"], text=True)
    assert "--lcsc_id" in easy_out, "easyeda2kicad --help missing --lcsc_id"
    print("easyeda2kicad CLI:    OK")

    print("=== [Step 1.2] PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
