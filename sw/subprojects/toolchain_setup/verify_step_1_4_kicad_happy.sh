#!/bin/bash
# ==============================================================================
# Step 1.4 Verification: Global aklofas/kicad-happy Physics & EMC Skills
# ==============================================================================
set -euo pipefail

echo "=== [Step 1.4] Verifying Global aklofas/kicad-happy Plugin & Analyzers ==="

PLUGIN_DIR="${HOME}/.gemini/config/plugins/kicad-happy"
if [ ! -d "${PLUGIN_DIR}" ]; then
    echo "[ERROR] Missing kicad-happy plugin directory at ${PLUGIN_DIR}"
    exit 1
fi

EXPECTED_SKILLS=(bom datasheets digikey element14 emc jlcpcb kicad lcsc mouser pcbway spice)
for s in "${EXPECTED_SKILLS[@]}"; do
    if [ ! -f "${PLUGIN_DIR}/skills/${s}/SKILL.md" ]; then
        echo "[ERROR] Missing skill manifest: skills/${s}/SKILL.md"
        exit 1
    fi
done
echo "Verified all ${#EXPECTED_SKILLS[@]} global kicad-happy skills under ${PLUGIN_DIR}/skills/"

echo "Running kicad-happy KiCad 10 top-level sheet & regulator divider physics tests..."
(
    cd "${PLUGIN_DIR}"
    python3 -m unittest discover -s tools/tests -p "test_top_level_sheets_kicad10.py"
    python3 -m unittest discover -s tools/tests -p "test_what_if_regulator_vout.py"
    python3 -m unittest discover -s tools/tests -p "test_switching_loop_pads.py"
)

TMP_SCH="$(mktemp --suffix=.kicad_sch)"
trap 'rm -f "${TMP_SCH}"' EXIT
cat > "${TMP_SCH}" <<'SCHEOF'
(kicad_sch
  (version 20250114)
  (generator "eeschema")
  (generator_version "10.0")
  (uuid "11111111-2222-3333-4444-555555555555")
  (paper "A4")
  (lib_symbols)
  (sheet_instances
    (path "/" (page "1"))
  )
)
SCHEOF

ANALYZE_OUT="$(python3 "${PLUGIN_DIR}/skills/kicad/scripts/analyze_schematic.py" "${TMP_SCH}")"
printf '%s' "${ANALYZE_OUT}" | python3 -c "import sys,json; d=json.load(sys.stdin); print('analyze_schematic.py JSON keys:', sorted(list(d.keys()))[:8])"

echo "=== [Step 1.4] PASSED ==="
