# Offline Hardware/DSL MCP Server

This MCP server runs fully offline and exposes tools that retrieve local hardware and DSL references for Copilot context augmentation.

## Tools
- `list_domains`
- `search_manuals`
- `get_manual`
- `build_context_packet`

## Run
```bash
python /home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/mcp_server/server.py
```

## Smoke Test
```bash
python /home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/mcp_server/smoke_test.py
```

## Security Posture (Air-Gapped)
- Reads only from local files under `copilot_extensibility_demo/reference_corpus`
- Makes no outbound network calls
- Stdio-only protocol surface
