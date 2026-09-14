# Workflow 2 Example Session

## Prompt
"I need SDC guidance for setup/hold closure around a memory PHY clock divider."

## MCP Tool Calls
1. `search_manuals` with query + domain `dsl`
2. `get_manual` for `cadence-sdc-memory`
3. `build_context_packet` with original prompt

## Expected Outcome
- Constraint recommendations aligned to generated clocks and CDC boundaries
- Timing exception caution list
- Validation checklist emphasizing unconstrained paths and top violators
