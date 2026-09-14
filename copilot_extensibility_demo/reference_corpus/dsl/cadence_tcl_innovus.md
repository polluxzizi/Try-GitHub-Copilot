# Cadence Innovus TCL DSL Notes

## Common Flow Skeleton
1. `init_design`
2. `place_opt_design`
3. `clock_opt_design`
4. `route_design`
5. `time_design`

## Useful Commands
- `report_timing -max_paths 20`
- `report_constraint -all_violators`
- `set_db timing_analysis_cppr both`

## Memory-Product Constraints
- Prioritize clock-domain boundary paths in controller PHY edges
- Keep macro channel congestion below routing escalation threshold
- Track IR drop hotspots near high-current IO rings
