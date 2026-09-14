# NAND Timing and Reliability Concepts (R&D Context)

## Timing Terms
- `tPROG`: page program completion time
- `tR`: page read latency from array to buffer
- `tBERS`: block erase completion time

## Reliability Terms
- P/E cycle endurance and drift behavior
- Read disturb accumulation controls
- Retention behavior under thermal stress

## Engineering Practices
- Couple firmware retry policy to reliability bins
- Track ECC margin trend by lot and test corner
- Escalate when correction count distribution shifts materially
