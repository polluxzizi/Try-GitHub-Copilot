# SystemVerilog Memory Controller Notes

## State Machine Safety
- Reset all state and output-valid flags in the reset branch.
- Gate command issue by timing budget counters.

## ECC Pipeline Contract
- Decode -> fetch -> syndrome -> correct -> report status.
- Correction flags must be aligned to payload cycle.

## Assertion Patterns
- Disallow illegal transition from PRE to WRITE without ACT.
- Ensure read latency stays within configured interface envelope.
