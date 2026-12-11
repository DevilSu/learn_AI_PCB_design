#!/usr/bin/env python3
"""Step 1.5 Verification: Global pcbparts.dev HTTP MCP & local KiCAD-MCP-Server stdio MCP."""
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path


def post_mcp_http(url: str, payload: dict, session_id: str | None = None) -> tuple[dict, str | None]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "learn-ai-pcb-design-verifier/1.0",
    }
    if session_id:
        headers["Mcp-Session-Id"] = session_id
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        new_sid = resp.headers.get("Mcp-Session-Id") or session_id
        raw = resp.read().decode("utf-8", errors="replace").strip()
        # Handle either plain JSON or SSE "data: {...}" framing
        for line in raw.splitlines():
            if line.startswith("data: "):
                return json.loads(line[6:]), new_sid
        return json.loads(raw), new_sid


def test_pcbparts_http(url: str) -> None:
    print(f"--- Testing remote Streamable HTTP MCP: {url} ---")
    init_resp, sid = post_mcp_http(
        url,
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "toolchain-verifier", "version": "1.0.0"},
            },
        },
    )
    server_info = init_resp.get("result", {}).get("serverInfo", {})
    print(f"pcbparts initialize OK: {server_info}")

    tools_resp, sid = post_mcp_http(
        url,
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        session_id=sid,
    )
    tools = tools_resp.get("result", {}).get("tools", [])
    tool_names = [t["name"] for t in tools]
    print(f"pcbparts tools/list count: {len(tools)} ({', '.join(tool_names[:6])}...)")
    assert len(tools) >= 15, f"Expected >=15 pcbparts tools, got {len(tools)}"
    assert "jlc_search" in tool_names, "jlc_search missing from pcbparts tools"

    call_resp, _ = post_mcp_http(
        url,
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "jlc_search",
                "arguments": {"query": "1k 0603 1% resistor", "library_type": "no_fee", "limit": 3},
            },
        },
        session_id=sid,
    )
    content_blocks = call_resp.get("result", {}).get("content", [])
    text_out = "\n".join(b.get("text", "") for b in content_blocks)
    assert "C" in text_out, f"Unexpected jlc_search output: {text_out[:300]}"
    first_line = text_out.splitlines()[0] if text_out else ""
    print(f"pcbparts jlc_search sample (1k 0603 no_fee): {first_line[:120]}")


def test_kicad_stdio(cfg: dict) -> None:
    print("--- Testing local stdio MCP: KiCAD-MCP-Server ---")
    cmd = [cfg["command"]] + cfg["args"]
    env = {**os.environ, **cfg.get("env", {})}
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    try:
        reqs = [
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "toolchain-verifier", "version": "1.0.0"},
                },
            },
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        ]
        assert proc.stdin is not None and proc.stdout is not None
        for r in reqs:
            proc.stdin.write(json.dumps(r) + "\n")
        proc.stdin.flush()

        responses = {}
        while len(responses) < 2:
            line = proc.stdout.readline()
            if not line:
                stderr_tail = proc.stderr.read() if proc.stderr else ""
                raise RuntimeError(f"KiCAD-MCP-Server EOF prematurely. STDERR:\n{stderr_tail[-1000:]}")
            line = line.strip()
            if not line.startswith("{"):
                continue
            msg = json.loads(line)
            if "id" in msg:
                responses[msg["id"]] = msg

        s_info = responses[1].get("result", {}).get("serverInfo", {})
        tools = responses[2].get("result", {}).get("tools", [])
        print(f"kicad MCP initialize OK: {s_info}")
        print(f"kicad MCP core tools/list count: {len(tools)} (e.g. {', '.join(t['name'] for t in tools[:6])})")
        assert len(tools) >= 20, f"Expected >=20 tools on kicad MCP, got {len(tools)}"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def main() -> int:
    print("=== [Step 1.5] Verifying Global ~/.gemini/config/mcp_config.json & MCP Handshakes ===")
    cfg_path = Path.home() / ".gemini" / "config" / "mcp_config.json"
    cfg = json.loads(cfg_path.read_text())
    servers = cfg.get("mcpServers", {})
    assert "pcbparts" in servers and "kicad" in servers, "Missing pcbparts or kicad in mcp_config.json"

    test_pcbparts_http(servers["pcbparts"]["serverUrl"])
    test_kicad_stdio(servers["kicad"])

    print("=== [Step 1.5] PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
