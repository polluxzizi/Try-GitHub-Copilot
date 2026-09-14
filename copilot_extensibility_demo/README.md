# Air-Gapped Copilot Extensibility Demo for Semiconductor Memory R&D

This demo provides three complete context-augmentation workflows for hardware/DSL prompts in an offline environment using GitHub Copilot extensibility primitives.

## What This Demo Covers
- **Domain know-how injection** for SystemVerilog, UVM, Cadence DSLs, SDC, and NAND reliability
- **Air-gapped operation** with local-only reference files and local MCP server
- **Three distinct workflows**:
  1. Agent Skill with progressive disclosure over a `references/` folder
  2. Custom Agent that routes retrieval through MCP tools
  3. Agent Skill that orchestrates the same MCP tools

## Directory Layout
- `/home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/reference_corpus`
  - Shared hardware/DSL/process manuals
- `/home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/mcp_server`
  - Offline MCP server and reference index
- `/home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/workflow1_agent_skill_with_references`
  - Skill + local `references/` progressive disclosure assets
- `/home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/workflow2_custom_agent_via_mcp`
  - Custom Agent workflow definition + MCP server config
- `/home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/workflow3_agent_skill_via_mcp`
  - Skill workflow that orchestrates MCP calls

## Workflow 1: Agent Skill with References Folder
Path: `workflow1_agent_skill_with_references/SKILL.md`

- Triggers a dedicated skill.
- Uses progressive disclosure stages to minimize context load while staying grounded.
- Retrieves from `workflow1_agent_skill_with_references/references/`.

## Workflow 2: Custom Agent via MCP
Path: `workflow2_custom_agent_via_mcp/AGENT.md`

- Routes prompts through a custom agent.
- Agent explicitly calls MCP tools:
  - `search_manuals`
  - `get_manual`
  - `build_context_packet`
- Uses `workflow2_custom_agent_via_mcp/mcp.config.json` to launch the local MCP server.

## Workflow 3: Agent Skill via MCP
Path: `workflow3_agent_skill_via_mcp/SKILL.md`

- Triggers a second skill distinct from Workflow 1.
- Skill orchestrates MCP calls to the same server used in Workflow 2.
- Produces auditable tool-driven context enrichment.

## MCP Server Details
Path: `mcp_server/server.py`

### Provided MCP Tools
1. `list_domains`
2. `search_manuals`
3. `get_manual`
4. `build_context_packet`

### Offline Guarantees
- Local file reads only
- No outbound HTTP calls
- Stdio-only MCP transport

## End-to-End Validation
1. Start/validate server:
   ```bash
   python /home/runner/work/Try-GitHub-Copilot/Try-GitHub-Copilot/copilot_extensibility_demo/mcp_server/smoke_test.py
   ```
2. Trigger Workflow 1 skill with a SystemVerilog/UVM/Cadence prompt.
3. Trigger Workflow 2 custom agent with the same prompt and verify MCP tool call sequence.
4. Trigger Workflow 3 skill and verify it reuses the same MCP tools.
5. Compare outputs to confirm all three produce grounded, local-manual-based responses.

## Example Prompt Set
- "Analyze this ECC read pipeline in SystemVerilog and flag unsafe timing assumptions."
- "Use Cadence Innovus and SDC references to propose timing closure triage steps for setup violations."
- "Summarize how NAND retention and read disturb trends should drive retry policy updates."

## Architecture Summary
- **Prompt Router (Skill/Agent layer)** decides retrieval path
- **Retrieval Layer (references or MCP tools)** fetches relevant manuals
- **Context Packager** composes concise grounded context
- **LLM Response Layer** answers with assumptions, constraints, and validation checklist

This demo is intentionally implementation-oriented so R&D engineers can clone, run, and adapt it directly for enterprise air-gapped Copilot deployments.
