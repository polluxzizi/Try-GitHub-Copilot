#!/usr/bin/env python3
"""Offline MCP server for semiconductor hardware/DSL reference retrieval."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "reference_index.json"
CORPUS_ROOT = (BASE_DIR / ".." / "reference_corpus").resolve()


def _load_index() -> list[dict[str, Any]]:
    with INDEX_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def _resolve_doc_path(relative_path: str) -> Path:
    candidate = (BASE_DIR / relative_path).resolve()
    try:
        candidate.relative_to(CORPUS_ROOT)
    except ValueError as exc:
        raise ValueError("Reference path escapes allowed corpus root") from exc
    return candidate


def _read_doc(relative_path: str) -> str:
    with _resolve_doc_path(relative_path).open("r", encoding="utf-8") as file:
        return file.read()


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-zA-Z0-9_\-]+", text.lower()))


def _score(reference: dict[str, Any], query_tokens: set[str]) -> int:
    haystack = " ".join(
        [reference["title"], reference.get("summary", ""), " ".join(reference.get("tags", []))]
    ).lower()
    return sum(1 for token in query_tokens if token in haystack)


def _tool_list_domains(index: list[dict[str, Any]]) -> dict[str, Any]:
    counts: dict[str, int] = {}
    for item in index:
        domain = item.get("domain", "unknown")
        counts[domain] = counts.get(domain, 0) + 1
    return {"domains": counts}


def _tool_search_manuals(index: list[dict[str, Any]], arguments: dict[str, Any]) -> dict[str, Any]:
    query = str(arguments.get("query", "")).strip()
    domain_filter = str(arguments.get("domain", "")).strip().lower()
    max_results = int(arguments.get("max_results", 3))

    query_tokens = _tokenize(query)
    candidates = []
    for reference in index:
        if domain_filter and reference.get("domain", "").lower() != domain_filter:
            continue
        score = _score(reference, query_tokens)
        if score > 0 or not query_tokens:
            candidates.append((score, reference))

    candidates.sort(key=lambda entry: entry[0], reverse=True)
    ranked = [
        {
            "id": ref["id"],
            "title": ref["title"],
            "domain": ref.get("domain", "unknown"),
            "tags": ref.get("tags", []),
            "summary": ref.get("summary", ""),
            "score": score,
        }
        for score, ref in candidates[: max(1, min(max_results, 10))]
    ]
    return {"results": ranked}


def _tool_get_manual(index: list[dict[str, Any]], arguments: dict[str, Any]) -> dict[str, Any]:
    doc_id = str(arguments.get("doc_id", "")).strip()
    max_chars = int(arguments.get("max_chars", 5000))

    for reference in index:
        if reference["id"] == doc_id:
            content = _read_doc(reference["path"])
            return {
                "document": {
                    "id": reference["id"],
                    "title": reference["title"],
                    "domain": reference.get("domain", "unknown"),
                    "summary": reference.get("summary", ""),
                    "content": content[: max(1000, min(max_chars, 20000))],
                }
            }
    raise ValueError(f"Unknown doc_id: {doc_id}")


def _tool_build_context_packet(index: list[dict[str, Any]], arguments: dict[str, Any]) -> dict[str, Any]:
    prompt = str(arguments.get("prompt", "")).strip()
    max_docs = int(arguments.get("max_docs", 3))
    search_result = _tool_search_manuals(index, {"query": prompt, "max_results": max_docs})

    packets = []
    for item in search_result["results"]:
        document = _tool_get_manual(index, {"doc_id": item["id"], "max_chars": 2200})["document"]
        packets.append(
            {
                "id": document["id"],
                "title": document["title"],
                "domain": document["domain"],
                "summary": document["summary"],
                "excerpt": document["content"],
            }
        )

    return {
        "context_packet": {
            "source": "offline-hardware-dsl-manuals",
            "prompt": prompt,
            "documents": packets,
            "guidance": [
                "Prioritize constraints and timing semantics over generic software patterns.",
                "When assumptions are made, label them as assumptions and call out validation steps.",
                "Do not reference internet sources; all context is from air-gapped local manuals.",
            ],
        }
    }


def _make_result(call_id: Any, payload: dict[str, Any]) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": call_id, "result": payload}


def _make_error(call_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": call_id, "error": {"code": code, "message": message}}


def _read_message() -> dict[str, Any] | None:
    headers: dict[str, str] = {}
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return None
        line = line.decode("utf-8").strip()
        if not line:
            break
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.strip().lower()] = value.strip()

    content_length = int(headers.get("content-length", "0"))
    if content_length <= 0:
        return None

    payload = sys.stdin.buffer.read(content_length)
    return json.loads(payload.decode("utf-8"))


def _write_message(message: dict[str, Any]) -> None:
    body = json.dumps(message, ensure_ascii=False).encode("utf-8")
    header = f"Content-Length: {len(body)}\r\n\r\n".encode("utf-8")
    sys.stdout.buffer.write(header + body)
    sys.stdout.buffer.flush()


def _tools_schema() -> list[dict[str, Any]]:
    return [
        {
            "name": "list_domains",
            "description": "List available hardware/DSL knowledge domains in the local air-gapped corpus.",
            "inputSchema": {"type": "object", "properties": {}},
        },
        {
            "name": "search_manuals",
            "description": "Search local hardware and DSL manuals by domain-specific keywords.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                    "domain": {"type": "string"},
                    "max_results": {"type": "integer", "minimum": 1, "maximum": 10},
                },
                "required": ["query"],
            },
        },
        {
            "name": "get_manual",
            "description": "Return manual content for a selected reference document id.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "doc_id": {"type": "string"},
                    "max_chars": {"type": "integer", "minimum": 500, "maximum": 20000},
                },
                "required": ["doc_id"],
            },
        },
        {
            "name": "build_context_packet",
            "description": "Build a ready-to-inject RAG context packet for an engineer prompt.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "prompt": {"type": "string"},
                    "max_docs": {"type": "integer", "minimum": 1, "maximum": 6},
                },
                "required": ["prompt"],
            },
        },
    ]


def _handle_call(index: list[dict[str, Any]], name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "list_domains":
        return _tool_list_domains(index)
    if name == "search_manuals":
        return _tool_search_manuals(index, arguments)
    if name == "get_manual":
        return _tool_get_manual(index, arguments)
    if name == "build_context_packet":
        return _tool_build_context_packet(index, arguments)
    raise ValueError(f"Unknown tool name: {name}")


def main() -> None:
    index = _load_index()

    while True:
        request = _read_message()
        if request is None:
            break

        method = request.get("method")
        call_id = request.get("id")

        try:
            if method == "initialize":
                _write_message(
                    _make_result(
                        call_id,
                        {
                            "protocolVersion": "2024-11-05",
                            "serverInfo": {"name": "ic-offline-reference-mcp", "version": "1.0.0"},
                            "capabilities": {"tools": {}},
                        },
                    )
                )
            elif method == "tools/list":
                _write_message(_make_result(call_id, {"tools": _tools_schema()}))
            elif method == "tools/call":
                params = request.get("params", {})
                tool_name = params.get("name", "")
                arguments = params.get("arguments", {})
                result = _handle_call(index, tool_name, arguments)
                _write_message(_make_result(call_id, {"content": [{"type": "text", "text": json.dumps(result)}]}))
            elif method == "notifications/initialized":
                continue
            elif method == "ping":
                _write_message(_make_result(call_id, {}))
            else:
                _write_message(_make_error(call_id, -32601, f"Method not found: {method}"))
        except Exception as exc:  # pragma: no cover - defensive runtime behavior
            _write_message(_make_error(call_id, -32000, str(exc)))


if __name__ == "__main__":
    main()
