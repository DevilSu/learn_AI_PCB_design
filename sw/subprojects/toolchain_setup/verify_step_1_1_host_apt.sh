#!/bin/bash
# ==============================================================================
# Step 1.1 Verification: Native KiCad 10 PPA, 3D STEP Libraries & CLI Helpers
# ==============================================================================
set -euo pipefail

echo "=== [Step 1.1] Checking Host APT Binaries & KiCad 10 Libraries ==="

if ! command -v kicad-cli >/dev/null 2>&1; then
    echo "[ERROR] kicad-cli not found on PATH. Run the Step 1.1 sudo apt command first."
    exit 1
fi

KICAD_VER="$(kicad-cli --version)"
echo "kicad-cli version: ${KICAD_VER}"
if [[ ! "${KICAD_VER}" =~ ^10\. ]]; then
    echo "[ERROR] Expected KiCad 10.x, got: ${KICAD_VER}"
    exit 1
fi

echo "Initializing ~/.config/kicad/10.0 global library tables (idempotent)..."
mkdir -p ~/.config/kicad/10.0
if [ -f /usr/share/kicad/template/sym-lib-table ]; then
    cp -n /usr/share/kicad/template/sym-lib-table ~/.config/kicad/10.0/ || true
fi
if [ -f /usr/share/kicad/template/fp-lib-table ]; then
    cp -n /usr/share/kicad/template/fp-lib-table ~/.config/kicad/10.0/ || true
fi

SYM_COUNT=$(find /usr/share/kicad/symbols -maxdepth 1 -name "*.kicad_sym" 2>/dev/null | wc -l)
FP_COUNT=$(find /usr/share/kicad/footprints -maxdepth 1 -name "*.pretty" 2>/dev/null | wc -l)
STEP_DIR="/usr/share/kicad/3dmodels"
STEP_COUNT=$(find "${STEP_DIR}" -maxdepth 1 -name "*.3dshapes" 2>/dev/null | wc -l)

echo "Symbol libraries (.kicad_sym): ${SYM_COUNT}"
echo "Footprint libraries (.pretty): ${FP_COUNT}"
echo "3D model libraries (.3dshapes): ${STEP_COUNT}"

if [ "${SYM_COUNT}" -lt 100 ] || [ "${FP_COUNT}" -lt 100 ]; then
    echo "[ERROR] Expected >100 stock symbol and footprint libraries."
    exit 1
fi
if [ "${STEP_COUNT}" -lt 50 ]; then
    echo "[ERROR] Expected populated kicad-packages3d (.3dshapes >= 50), got ${STEP_COUNT}."
    exit 1
fi
if [ ! -s ~/.config/kicad/10.0/sym-lib-table ] || [ ! -s ~/.config/kicad/10.0/fp-lib-table ]; then
    echo "[ERROR] Global sym-lib-table / fp-lib-table missing in ~/.config/kicad/10.0/."
    exit 1
fi

RSVG_VER="$(rsvg-convert --version)"
echo "rsvg-convert: ${RSVG_VER}"
JAVA_VER="$(java -version 2>&1 | head -n 1)"
echo "java: ${JAVA_VER}"

echo "=== [Step 1.1] PASSED ==="
