# UVM Verification Sequence Guide (Flash Interface)

## Sequence Design
- Keep protocol intent in virtual sequences
- Keep lane/beat level activity in leaf sequences
- Use constraints for legal operation windows only

## Recommended Layers
1. Reset and bring-up sequence
2. Training/calibration sequence
3. Traffic stress sequence
4. Error-injection sequence

## Scoreboard Expectations
- Compare transaction payload, opcode, and timing class
- Track outstanding IDs to prevent premature completion
- Record retry behavior under injected correctable errors

## Reuse Hints
- Parameterize page size, burst length, and queue depth
- Separate environment policy knobs from sequence constraints
