#!/usr/bin/env python3
"""Minimal MCP stdio client for the local Concat install.

Usage:
  mcp_call.py list-tools
  mcp_call.py call <tool_name> '<json_args>'

Prints the JSON-RPC result as JSON. Concat logs go to stderr and are
passed through only on failure.
"""
import json
import subprocess
import sys
import threading

CONCAT = "/home/hatch/workspace/tools/concat/concat-mcp.sh"


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("list-tools", "call"):
        print(__doc__)
        return 2
    proc = subprocess.Popen(
        [CONCAT],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, bufsize=1,
    )
    stderr_lines = []
    t = threading.Thread(
        target=lambda: [stderr_lines.append(l) for l in proc.stderr],
        daemon=True,
    )
    t.start()

    def send(obj):
        proc.stdin.write(json.dumps(obj) + "\n")
        proc.stdin.flush()

    def read_until(want_id, timeout_lines=200):
        for _ in range(timeout_lines):
            line = proc.stdout.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            if msg.get("id") == want_id:
                return msg
        return None

    send({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "muse-concat-client", "version": "1.0"},
        },
    })
    init = read_until(1)
    if init is None:
        print("initialize failed; stderr tail:", file=sys.stderr)
        print("".join(stderr_lines[-20:]), file=sys.stderr)
        proc.kill()
        return 1
    send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    if sys.argv[1] == "list-tools":
        send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        resp = read_until(2)
        tools = (resp or {}).get("result", {}).get("tools", [])
        print(json.dumps({
            "server": init.get("result", {}).get("serverInfo"),
            "protocolVersion": init.get("result", {}).get("protocolVersion"),
            "tool_count": len(tools),
            "tools": [t_.get("name") for t_ in tools],
        }, ensure_ascii=False, indent=2))
    else:
        name = sys.argv[2]
        args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        send({
            "jsonrpc": "2.0", "id": 2, "method": "tools/call",
            "params": {"name": name, "arguments": args},
        })
        resp = read_until(2)
        print(json.dumps(resp, ensure_ascii=False, indent=2))

    try:
        proc.stdin.close()
    except Exception:
        pass
    try:
        proc.wait(timeout=10)
    except Exception:
        proc.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
