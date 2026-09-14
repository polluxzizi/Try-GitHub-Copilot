# SystemVerilog RTL Quick Reference (Memory Controller Focus)

## Common Constructs
- `always_ff @(posedge clk or negedge rst_n)` for sequential logic
- `always_comb` for combinational logic
- `typedef enum logic [2:0] {IDLE, ACT, READ, WRITE, PRE}` for FSM states

## ECC Pipeline Pattern
1. Decode incoming burst command
2. Fetch data from memory array
3. Run syndrome generation
4. Correct single-bit error if detected
5. Return corrected payload + status flags

## Design Checks
- Non-blocking assignments only inside `always_ff`
- Explicit reset values for all state-holding flops
- Assertions for protocol-safe command transitions

## Typical Assertions
- No read command while timing guard (`tRCD`) active
- No write command while data bus ownership is unknown
- ECC correction latency remains within interface contract
