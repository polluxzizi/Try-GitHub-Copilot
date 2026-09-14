# SDC Constraint DSL Notes for High-Speed Memory Interfaces

## Base Constraints
- Define primary clocks with explicit waveforms
- Apply generated clocks for PHY divided domains
- Declare asynchronous CDC boundaries where required

## Timing Exceptions
- Use `set_false_path` only for architecturally unreachable paths
- Use `set_multicycle_path` with paired hold adjustments
- Document each exception with intent and owning block

## Validation Checklist
- Zero unconstrained endpoints
- Review top setup and hold violators per mode
- Confirm exception coverage against CDC/RDC signoff reports
