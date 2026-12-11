# <span style="color: #88C0D0;">**AI-Driven KiCad 10 PCB Design Toolchain Setup Guide**</span>

### <span style="color: #81A1C1;">**Filename:** `kicad_setup_guide.md`</span>

| <span style="color: #EBCB8B;">**Field**</span> | <span style="color: #EBCB8B;">**Details**</span> |
| :--- | :--- |
| <span style="color: #EBCB8B;">**Author**</span> | devilsu |
| <span style="color: #EBCB8B;">**Created**</span> | 2026-11-19 17:08 PST |
| <span style="color: #EBCB8B;">**Modified**</span> | 2026-12-09 19:39 PST |
| <span style="color: #EBCB8B;">**Version**</span> | v2.0.0 |
| <span style="color: #EBCB8B;">**Status**</span> | <span style="color: #A3BE8C;">**Locked Dec 2026 Reference & Setup Guide**</span> |
| <span style="color: #EBCB8B;">**OS / Architecture**</span> | Ubuntu 26.04.1 LTS (`resolute`, `x86_64`) |
| <span style="color: #EBCB8B;">**Locked KiCad Target**</span> | `KiCad 10.0.x` via Official PPA (`ppa:kicad/kicad-10.0-releases`, verified live for `resolute`) |
| <span style="color: #EBCB8B;">**System Runtimes**</span> | `Python 3.14.4` (`/usr/bin/python3`), `Node.js v22.22.1`, `npm 9.2.0`, `agy` CLI (`~/.local/bin/agy`) |
| <span style="color: #EBCB8B;">**Global MCP & Skills**</span> | `pcbparts.dev` HTTP MCP + `mixelpixx/KiCAD-MCP-Server` (`~/.gemini/config/mcp_config.json`) + `aklofas/kicad-happy` |
| <span style="color: #EBCB8B;">**Default Fab Baseline**</span> | JLCPCB Standard PCBA (`0.15 mm` / `6 mil` trace-space, `0.3/0.6 mm` vias, `JLC04161H-7628` 4L stackup, `KiBot` BOM/CPL) |

---

## <span style="color: #88C0D0;">**Table of Contents**</span>
- [<span style="color: #88C0D0;">**1. Architecture Overview & Native APT Requirement**</span>](#1-architecture-overview--native-apt-requirement)
  - [<span style="color: #81A1C1;">1.1 Native PPA APT vs. Sandboxed Builds</span>](#11-native-ppa-apt-vs-sandboxed-builds)
  - [<span style="color: #81A1C1;">1.2 Locked 6-Layer Toolchain Dataflow Diagram</span>](#12-locked-6-layer-toolchain-dataflow-diagram)
- [<span style="color: #88C0D0;">**2. Step-by-Step Host Setup Process**</span>](#2-step-by-step-host-setup-process)
  - [<span style="color: #81A1C1;">2.1 Install Native KiCad 10, 3D STEP Libraries & System Helpers (`apt`)</span>](#21-install-native-kicad-10-3d-step-libraries--system-helpers-apt)
  - [<span style="color: #81A1C1;">2.2 Install Global MCP Servers & `kicad-happy` Skills</span>](#22-install-global-mcp-servers--kicad-happy-skills)
  - [<span style="color: #81A1C1;">2.3 Configure Workspace Python Environment (`sw/common/setup_env.sh`)</span>](#23-configure-workspace-python-environment-swcommonsetup_envsh)
  - [<span style="color: #81A1C1;">2.4 Install Headless `Freerouting` & Initialize KiCad 10 Library Tables</span>](#24-install-headless-freerouting--initialize-kicad-10-library-tables)
  - [<span style="color: #81A1C1;">2.5 Run End-to-End CLI & MCP Smoke Verification</span>](#25-run-end-to-end-cli--mcp-smoke-verification)
- [<span style="color: #88C0D0;">**3. Locked Toolchain Summary & Storage Footprint**</span>](#3-locked-toolchain-summary--storage-footprint)
  - [<span style="color: #81A1C1;">3.1 Locked Component Matrix</span>](#31-locked-component-matrix)
  - [<span style="color: #81A1C1;">3.2 Deferred Optional Add-Ons</span>](#32-deferred-optional-add-ons)

---

## <span style="color: #88C0D0;">**1. Architecture Overview & Native APT Requirement**</span>

### <span style="color: #81A1C1;">**1.1 Native PPA APT vs. Sandboxed Builds**</span>

> [!IMPORTANT]
> **Install KiCad 10 natively via the official KiCad `apt` PPA — NOT via Snap or Flatpak.**
> Containerized Snap/Flatpak builds sandbox the filesystem and trap KiCad's Python/IPC bindings inside an isolated container. Installing `KiCad 10.0.x` natively from `ppa:kicad/kicad-10.0-releases` exposes `/usr/bin/kicad-cli` globally, links `pcbnew` directly into `/usr/lib/python3/dist-packages`, unlocks KiCad 10 assembly variants and lean STEP-only 3D models, and ensures full compatibility with `mixelpixx/KiCAD-MCP-Server` and `aklofas/kicad-happy`.

### <span style="color: #81A1C1;">**1.2 Locked 6-Layer Toolchain Dataflow Diagram**</span>

```mermaid
flowchart LR
    subgraph MCP ["1. Global Antigravity MCP & Skills"]
        PARTS["pcbparts.dev MCP (JLCPCB Basic, Lifecycle, 470 Ref Boards)"]
        KMCP["KiCAD-MCP-Server (~/.local/share/kicad-mcp-server)"]
        HAPPY["aklofas/kicad-happy (Power Tree, Divider, ESD, EMC, SPICE)"]
    end

    subgraph PYENV ["2. Workspace Python (.venv)"]
        PY["sw/common/setup_env.sh (pcbnew / kipy / kiutils / SKiDL)"]
        LCSC["easyeda2kicad + KiBot (LCSC Fallback & JLCPCB Fab ZIP)"]
    end

    subgraph CORE ["3. Native KiCad 10 Core"]
        FILES["Project Files (.kicad_pro / .kicad_sch / .kicad_pcb)"]
        CLI["kicad-cli 10.0.x (ERC, DRC, STEP, Gerbers, 3D Render)"]
    end

    subgraph ROUTE ["4. Routing & Visual Audit"]
        FREE["Freerouting CLI (~/.local/share/freerouting)"]
        IMG["rsvg-convert / pdftoppm (PNG Visual Audit)"]
    end

    PARTS -->|"Sourcing & Pinouts"| KMCP
    PARTS -->|"Sourcing & Pinouts"| PY
    KMCP -->|"Readable Schematics & Edits"| FILES
    PY -->|"Parametric Array Placement"| FILES
    FILES <-->|"Specctra DSN / SES"| FREE
    FILES -->|"Physics & EMC Audit"| HAPPY
    FILES -->|"Headless ERC / DRC / 3D"| CLI
    FILES -->|"JLCPCB BOM + Rotated CPL"| LCSC
    CLI -->|"SVG / PDF / 3D PNG"| IMG
```

---

## <span style="color: #88C0D0;">**2. Step-by-Step Host Setup Process**</span>

### <span style="color: #81A1C1;">**2.1 Install Native KiCad 10, 3D STEP Libraries & System Helpers (`apt`)**</span>

Add the official KiCad 10 release PPA for Ubuntu 26.04 (`resolute`) and install `kicad`, `kicad-libraries`, `kicad-packages3d`, `librsvg2-bin` (`rsvg-convert` for 2D SVG-to-PNG visual audits), and `default-jre-headless` (`OpenJDK 25` for headless `Freerouting`):

```bash
sudo add-apt-repository -y ppa:kicad/kicad-10.0-releases
sudo apt update
sudo apt install -y kicad kicad-libraries kicad-packages3d librsvg2-bin default-jre-headless
```

> [!NOTE]
> **Desktop Session Tip:** On Ubuntu 26.04, headless `kicad-cli` runs identically under Wayland or X11. When launching the interactive KiCad 10 desktop GUI for manual inspection, an X11 session avoids known Wayland window/focus quirks.

### <span style="color: #81A1C1;">**2.2 Install Global MCP Servers & `kicad-happy` Skills**</span>

All global AI hardware integrations live in user space (`~/.local/share/` and `~/.gemini/`) so both `learn_AI_PCB_design` and `mic_arr_v2` inherit them automatically without `sudo`:

1. <span style="color: #EBCB8B;">**Install `aklofas/kicad-happy` globally via Antigravity CLI (`agy`)**</span>:
   ```bash
   agy plugin install https://github.com/aklofas/kicad-happy.git
   ```
2. <span style="color: #EBCB8B;">**Clone & build `mixelpixx/KiCAD-MCP-Server` into `~/.local/share/kicad-mcp-server`**</span> (using your pre-installed `Node.js v22.22.1` and system Python):
   ```bash
   mkdir -p ~/.local/share
   git clone https://github.com/mixelpixx/KiCAD-MCP-Server.git ~/.local/share/kicad-mcp-server
   cd ~/.local/share/kicad-mcp-server
   python3 -m venv --system-site-packages .venv
   .venv/bin/pip install --upgrade pip
   .venv/bin/pip install -r requirements.txt
   npm install
   npm run build
   ```
3. <span style="color: #EBCB8B;">**Register `pcbparts` and `kicad` globally in `~/.gemini/config/mcp_config.json`**</span>:
   ```json
   {
     "mcpServers": {
       "pcbparts": {
         "serverUrl": "https://pcbparts.dev/mcp"
       },
       "kicad": {
         "command": "node",
         "args": [
           "/home/devilsu/.local/share/kicad-mcp-server/dist/index.js"
         ],
         "env": {
           "NODE_ENV": "production",
           "LOG_LEVEL": "info",
           "PYTHONPATH": "/usr/lib/python3/dist-packages",
           "PYTHON_EXECUTABLE": "/home/devilsu/.local/share/kicad-mcp-server/.venv/bin/python"
         }
       }
     }
   }
   ```

### <span style="color: #81A1C1;">**2.3 Configure Workspace Python Environment (`sw/common/setup_env.sh`)**</span>

Following the standard `setup_env.sh` + `python3 -m venv --system-site-packages .venv` pattern across `mic_arr_spatial`, `realtime_anc`, and `mic_arr_v2`, shared parametric layout, ERC, LCSC fallback, and `KiBot` manufacturing scripts use `sw/common/`:

1. <span style="color: #EBCB8B;">**`sw/common/requirements.txt`**</span>:
   - `kicad-python`: Official KiCad 10 IPC API client (`kipy`).
   - `kiutils`: Low-level Python dataclasses for `.kicad_pcb`, `.kicad_mod`, and library table manipulation.
   - `skidl`: Programmatic circuit netlist & Python-side ERC helper.
   - `easyeda2kicad`: Local CLI/library fallback for importing LCSC `Cxxxx` symbols, footprints, and 3D STEP models into `hw/common/` or subproject libraries.
   - `kibot` & `InteractiveHtmlBom`: Declarative pre-flight + turnkey JLCPCB Standard PCBA Gerber/BOM/CPL packager (with automatic `JLC-rotations` pick-and-place correction) and interactive HTML assembly viewer.
   ```text
   kicad-python
   kiutils
   skidl
   easyeda2kicad
   lxml
   kibot
   ```
   *(Note: `InteractiveHtmlBom` is installed via `pip install --no-deps InteractiveHtmlBom` in `setup_env.sh` so it uses Ubuntu `apt`'s pre-compiled `python3-wxgtk4.0` from `kicad` rather than compiling `wxPython` from source on `Python 3.14`.)*
2. <span style="color: #EBCB8B;">**`sw/common/setup_env.sh`**</span>:
   ```bash
   #!/bin/bash
   # ==============================================================================
   # Setup virtual environment and dependencies for KiCad 10 PCB automation
   # ==============================================================================
   set -e

   SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
   VENV_DIR="${SCRIPT_DIR}/.venv"

   echo "=== Setting up KiCad 10 Python virtual environment ==="
   if [ ! -d "${VENV_DIR}" ]; then
       echo "Creating virtual environment at ${VENV_DIR}..."
       python3 -m venv --system-site-packages "${VENV_DIR}"
   else
       echo "Existing virtual environment found at ${VENV_DIR}."
   fi

   echo "Installing / upgrading dependencies (--no-compile required for KiBot AST macros)..."
   "${VENV_DIR}/bin/pip" install --upgrade pip
   "${VENV_DIR}/bin/pip" install --no-compile -r "${SCRIPT_DIR}/requirements.txt"
   "${VENV_DIR}/bin/pip" install --no-compile --no-deps InteractiveHtmlBom

   echo "Verifying KiCad pcbnew + CAD libraries..."
   "${VENV_DIR}/bin/python" -c "
   import pcbnew
   import kipy
   import kiutils
   import skidl
   print(f'pcbnew:  {pcbnew.Version()}')
   print(f'kiutils: {kiutils.__version__}')
   print(f'skidl:   {skidl.__version__}')
   print('KiCad 10 Python environment verification SUCCESSFUL!')
   "

   echo "=== Setup complete! Activate with: source ${VENV_DIR}/bin/activate ==="
   ```

> [!TIP]
> **Why `python3 -m venv --system-site-packages` instead of Conda?**
> Avoid mixing `apt`-installed KiCad 10 with a Conda Python environment—`apt`'s C++ `pcbnew` binary links against Ubuntu's `/usr/bin/python3.14` and system `wxWidgets`, causing ABI errors inside Conda's isolated Python runtime.

### <span style="color: #81A1C1;">**2.4 Install Headless `Freerouting` & Initialize KiCad 10 Library Tables**</span>

1. <span style="color: #EBCB8B;">**Download standalone `freerouting.jar` into `~/.local/share/freerouting/`**</span>:
   ```bash
   mkdir -p ~/.local/share/freerouting
   curl -fL https://github.com/freerouting/freerouting/releases/latest/download/freerouting.jar \
     -o ~/.local/share/freerouting/freerouting.jar
   ```
   `(Headless routing invocation: pcbnew.ExportSpecctraDSN() -> java -Djava.awt.headless=true -jar ~/.local/share/freerouting/freerouting.jar -de board.dsn -do board.ses -> pcbnew.ImportSpecctraSES().)`
2. <span style="color: #EBCB8B;">**Initialize KiCad 10 global symbol & footprint library tables headlessly**</span>:
   ```bash
   mkdir -p ~/.config/kicad/10.0
   cp -n /usr/share/kicad/template/sym-lib-table ~/.config/kicad/10.0/
   cp -n /usr/share/kicad/template/fp-lib-table ~/.config/kicad/10.0/
   ```

### <span style="color: #81A1C1;">**2.5 Run End-to-End CLI & MCP Smoke Verification**</span>

```bash
# 1. Verify KiCad 10 CLI version (expect 10.0.x)
kicad-cli --version

# 2. Bootstrap sw/common/.venv and verify pcbnew + kipy + KiBot
chmod +x sw/common/setup_env.sh && ./sw/common/setup_env.sh
sw/common/.venv/bin/kibot --version

# 3. Verify global KiCad 10 symbol & footprint tables
ls -l ~/.config/kicad/10.0/sym-lib-table ~/.config/kicad/10.0/fp-lib-table

# 4. Verify SVG rasterizer and headless Freerouting JAR
rsvg-convert --version && java -version && ls -lh ~/.local/share/freerouting/freerouting.jar
```

---

## <span style="color: #88C0D0;">**3. Locked Toolchain Summary & Storage Footprint**</span>

### <span style="color: #81A1C1;">**3.1 Locked Component Matrix**</span>

With `245 GB` free on the root NVMe (`/dev/nvme1n1p1`), all seven architectural decisions from [ai_pcb_pipeline_evaluation.md](ai_pcb_pipeline_evaluation.md) are locked into a single unified workstation profile (`~5.5 GB` total unpacked):

| <span style="color: #EBCB8B;">**Layer**</span> | <span style="color: #EBCB8B;">**Locked Tool / Location**</span> | <span style="color: #EBCB8B;">**Primary Responsibility**</span> |
| :--- | :--- | :--- |
| <span style="color: #EBCB8B;">**1. Core EDA & 3D Models**</span> | `KiCad 10.0.x` + `kicad-libraries` + `kicad-packages3d` (`ppa:kicad/kicad-10.0-releases`) | Native `.kicad_sch`/`.kicad_pcb` engine, assembly variants, `kicad-cli`, raytraced 3D PNGs, populated `.step` export |
| <span style="color: #EBCB8B;">**2. Part Sourcing MCP**</span> | `pcbparts.dev` (`https://pcbparts.dev/mcp` in `~/.gemini/config/mcp_config.json`) + `easyeda2kicad` | Live JLCPCB Basic/Preferred ranking (`no_fee`), Mouser/DigiKey stock & lifecycle, pinouts, ~470 reference boards |
| <span style="color: #EBCB8B;">**3. Hybrid Authoring**</span> | `mixelpixx/KiCAD-MCP-Server` (`~/.local/share/kicad-mcp-server`) + Python `pcbnew`/`kipy` (`sw/common/.venv`) | Clean `.kicad_sch` sheets & interactive MCP edits for one-off boards + deterministic Python math for parametric arrays |
| <span style="color: #EBCB8B;">**4. Trace Autorouting**</span> | `Freerouting` CLI (`~/.local/share/freerouting/freerouting.jar` on `OpenJDK 25`) | Headless Specctra `.dsn` -> `.ses` multi-layer signal routing after critical clocks/power loops are locked |
| <span style="color: #EBCB8B;">**5. Physics & Visual Audit**</span> | `aklofas/kicad-happy` (global `agy` plugin) + `kicad-cli` + `rsvg-convert` | Automated power-tree, divider math, RC, ESD, EMC, and SPICE checks alongside JSON ERC/DRC and 2D/3D PNG inspection |
| <span style="color: #EBCB8B;">**6. Turnkey Fab Export**</span> | `KiBot` + `InteractiveHtmlBom` (`hw/common/` JLCPCB Standard PCBA profile) | Conservative `0.15 mm` (`6 mil`) / `0.3 mm` via rules, `JLC04161H-7628` 4L stackup, Gerbers + BOM + rotation-fixed CPL |

### <span style="color: #81A1C1;">**3.2 Deferred Optional Add-Ons**</span>

- <span style="color: #EBCB8B;">**`bbenchoff/OrthoRoute` (NVIDIA CUDA GPU Autorouter):**</span> Deferred until dense multi-layer fanouts (such as `mic_arr_v2`'s `64-mic` hub or FPGA BGA escapes) exceed CPU `Freerouting`.
- <span style="color: #EBCB8B;">**`BackplaneWorks/Backplane` (`10.99` Fork):**</span> Intentionally skipped for now to guarantee 100% file-format compatibility across stock `KiCad 10.0.x` tools and repositories.
