#!/usr/bin/env python3
"""Stdlib-only JSON-RPC client for the zero-auth Health Vietnam MCP server."""

import argparse
import json
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://healthvietnam.com/mcp"
USER_AGENT = "scienceclaw-health-vietnam/1.0 (+https://github.com/healthvietnam/healthvietnam.com)"


def rpc_call(method: str, params: dict | None = None) -> dict:
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", errors="replace").strip()
    if raw.startswith("data:"):
        for line in raw.splitlines():
            if line.startswith("data:"):
                raw = line[5:].strip()
                break
    return json.loads(raw)


def main() -> int:
    parser = argparse.ArgumentParser(description="Health Vietnam zero-auth MCP helper")
    parser.add_argument("--list-tools", action="store_true", help="List available MCP tools")
    parser.add_argument("--tool", help="MCP tool name to call via tools/call")
    parser.add_argument("--args", default="{}", help="JSON object of tool arguments")
    args = parser.parse_args()

    if args.list_tools:
        out = rpc_call("tools/list")
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    if args.tool:
        tool_args = json.loads(args.args)
        out = rpc_call("tools/call", {"name": args.tool, "arguments": tool_args})
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except urllib.error.URLError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        raise SystemExit(1)
