#!/bin/bash
# ==============================================================================
# Setup virtual environment and dependencies for KiCad 10 PCB automation
# Note: InteractiveHtmlBom is installed with --no-deps so pip uses Ubuntu APT's
# pre-compiled python3-wxgtk4.0 (pulled in by kicad) via --system-site-packages
# instead of compiling wxPython from source on Python 3.14.
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${SCRIPT_DIR}/.venv"

echo "=== Setting up KiCad 10 Python virtual environment ==="
if [ ! -d "${VENV_DIR}" ]; then
    echo "Creating virtual environment at ${VENV_DIR} (--system-site-packages)..."
    python3 -m venv --system-site-packages "${VENV_DIR}"
else
    echo "Existing virtual environment found at ${VENV_DIR}."
fi

echo "Installing / upgrading pure-Python CAD dependencies..."
"${VENV_DIR}/bin/pip" install --upgrade pip
"${VENV_DIR}/bin/pip" install --no-compile -r "${SCRIPT_DIR}/requirements.txt"
"${VENV_DIR}/bin/pip" install --no-compile --no-deps InteractiveHtmlBom

echo "Verifying installed pure-Python CAD packages..."
"${VENV_DIR}/bin/python" -c "
import kipy
import kiutils
import skidl
import easyeda2kicad
print(f'kipy:               OK ({kipy.__file__})')
print(f'kiutils:            {getattr(kiutils, \"__version__\", \"OK\")}')
print(f'skidl:              {skidl.__version__}')
print(f'easyeda2kicad:      {getattr(easyeda2kicad, \"__version__\", \"OK\")}')
try:
    import pcbnew
    import InteractiveHtmlBom
    print(f'pcbnew:             {pcbnew.Version()}')
    print(f'InteractiveHtmlBom: OK ({InteractiveHtmlBom.__file__})')
except ImportError:
    print('pcbnew / iBOM:      (awaiting host apt install kicad)')
"
if command -v kicad-cli >/dev/null 2>&1; then
    "${VENV_DIR}/bin/kibot" --version
else
    echo "kibot:              installed (awaiting host apt install kicad / python3-wxgtk4.0)"
fi

echo "=== Setup complete! Activate with: source ${VENV_DIR}/bin/activate ==="
