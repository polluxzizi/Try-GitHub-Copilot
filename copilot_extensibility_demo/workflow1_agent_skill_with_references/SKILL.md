---
name: memory-hw-dsl-reference-skill
summary: Progressive-disclosure hardware and DSL manual retrieval from local references folder.
---

# Skill: Memory Hardware/DSL Reference Retrieval (Workflow 1)

Use this skill when prompts involve SystemVerilog, UVM, Cadence Innovus TCL, SDC, NAND reliability, timing closure, ECC, or controller/PHY co-design.

## Inputs
- Engineer prompt
- Optional target domain: `hardware-dev-language`, `dsl`, `process`

## Progressive Disclosure Workflow
1. **Intent classification**
   - Detect language or DSL terms from the prompt.
   - Map to one of the three domains.
2. **Reference shortlist (light context)**
   - Search only file titles and section headings in `references/`.
   - Return up to 3 candidate manuals with one-line relevance reasons.
3. **Focused retrieval (medium context)**
   - Open only the most relevant sections from selected manuals.
   - Extract constraints, command patterns, and design caveats.
4. **Context assembly (full context)**
   - Build a context packet with:
     - assumptions
     - directly retrieved facts
     - unresolved questions needing engineer confirmation
5. **Answer generation**
   - Respond using only retrieved references.
   - Cite file and section names from `references/`.

## Retrieval Rules
- Do not use internet resources.
- Prioritize exact DSL syntax and timing semantics over generic coding advice.
- If references conflict, surface the conflict explicitly and ask for project-specific policy.

## Local References
- `references/systemverilog_memory_controller.md`
- `references/cadence_dsl_playbook.md`
- `references/nand_reliability_rnd_notes.md`
