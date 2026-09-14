---
name: memory-hw-dsl-mcp-orchestrator-skill
summary: Agent Skill that orchestrates MCP tool calls for hardware/DSL context retrieval.
---

# Skill: MCP-Orchestrated Hardware/DSL Augmentation (Workflow 3)

Use this skill for prompts requiring strict local-manual grounding with auditable tool-call traces.

## Required MCP Server
- `ic-offline-reference-mcp`

## Orchestration Workflow
1. Call `list_domains` to confirm available corpus coverage.
2. Call `search_manuals` using prompt keywords.
3. Call `get_manual` for the highest ranked references.
4. Call `build_context_packet` to generate context injection payload.
5. Provide final response with explicit references to each manual id used.

## Decision Policy
- If query mentions SystemVerilog/UVM/ECC/controller: bias `hardware-dev-language`
- If query mentions Cadence/Innovus/TCL/SDC/timing closure: bias `dsl`
- If query mentions retention/endurance/read disturb: bias `process`

## Guardrails
- No network retrieval.
- Cite only MCP-returned manuals.
- If fewer than 2 relevant docs are found, ask user for additional internal reference IDs.
