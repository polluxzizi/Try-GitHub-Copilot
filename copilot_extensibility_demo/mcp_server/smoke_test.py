#!/usr/bin/env python3
"""Local smoke test for the offline MCP server."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

SERVER = Path(__file__).resolve().parent / "server.py"


def send(process: subprocess.Popen[bytes], message: dict[str, Any]) -> None:
    body = json.dumps(message).encode("utf-8")
    payload = f"Content-Length: {len(body)}\r\n\r\n".encode("utf-8") + body
    assert process.stdin is not None
    process.stdin.write(payload)
    process.stdin.flush()


def read(process: subprocess.Popen[bytes]) -> dict[str, Any]:
    assert process.stdout is not None
    headers: dict[str, str] = {}
    while True:
        line = process.stdout.readline()
        if not line:
            raise RuntimeError("No response")
        decoded = line.decode("utf-8").strip()
        if not decoded:
            break
        key, value = decoded.split(":", 1)
        headers[key.strip().lower()] = value.strip()

    content_length = int(headers["content-length"])
    body = process.stdout.read(content_length)
    return json.loads(body.decode("utf-8"))


def main() -> int:
    process = subprocess.Popen(
        [sys.executable, str(SERVER)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        send(process, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        print("initialize:", read(process)["result"]["serverInfo"])

        send(process, {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        tools = read(process)["result"]["tools"]
        print("tools:", [tool["name"] for tool in tools])

        send(
            process,
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "build_context_packet",
                    "arguments": {
                        "prompt": "Need Cadence SDC help for setup/hold closure on memory PHY"
                    },
                },
            },
        )
        response = read(process)
        print("context-packet:", response["result"]["content"][0]["text"][:220], "...")
        return 0
    finally:
        process.terminate()


if __name__ == "__main__":
    raise SystemExit(main())
