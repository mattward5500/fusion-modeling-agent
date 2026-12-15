# Validation Checklist

Use `PASS`, `FAIL`, `NOT_RUN`, or `N/A` with a reason. A pass needs evidence against a defined criterion. Record model revision, Fusion build, execution route, parameter expressions and test set, source revision, measuring method and result units. Treat required failed or unverified checks as open at the requested gate.

| ID | Check | Evidence |
|---|---|---|
| V01 | Model scope and provenance | Correct file, components and occurrences, intended design mode, input revisions, open assumptions and expected exports. |
| V02 | Constraints and references | Driving sketches fully constrained or exceptions explained. Confirm intended closed profiles, active expressions, and legitimate external references. |
| V03 | Recompute and timeline | Recompute and inspect feature health and diagnostics. Compare component, body and key feature counts against expected values. Resolve or document each warning. |
| V04 | Geometry integrity | Intended solids confirmed, required volumes positive, no unexplained disconnected pieces. Use section views to inspect shell, local wall sections, joins, small features and cut extents. If using surfaces, check intended boundaries and continuity at controlled transitions. |
| V05 | Nominal dimensions | Measure critical dimensions from agreed datums, including hole layouts, wall sections and mating envelopes. Compare to controlled model intent using explicit units. |
| V06 | Parameter robustness | Test nominal, minimum, maximum and selected interacting extremes from valid ranges, including outer-shape drivers (profiles, sections, radii, grooves, and base lines) as well as overall size. Confirm that the shell reshapes rather than merely scaling and that the internals still fit. Compare dimensions, body counts, feature health, fit and naming after each change. If invalid input is exercised, use a scratch copy and verify that it is rejected or clearly diagnosed. Restore expressions and verify the original state. |
| V07 | Interference and clearance | Check all relevant occurrence pairs in assembly coordinates. Document intended threads, press fits or contact separately. Measure minimum positive gaps and tolerance effects, then inspect motion at end stops and across the travel. |
| V08 | Assembly and service | Check insertion sequence, cable envelope, access for drivers and installation tooling, pack-out placeholders if required, and service removal. |
| V09 | Manufacturing and inspection | Review process-specific features from [Manufacturing Guidelines](Manufacturing_Guidelines.md). Record supplier/material capability, approved tolerances, and inspection method for critical features. |
| V10 | Physical performance | Compare structural, thermal, acoustic, sealing or durability evidence with required test conditions. Record assumptions, load cases, material data, and any prototype test or simulation results. |
| V11 | Export and reopen | Reopen the native deliverable or verify linked assembly dependencies. Reimport the exchange file when needed and confirm units, geometry and expected coverage. Review drawings against the released model. |
| V12 | Fully parametric construction | Every final body, including the shell, uses named drivers, constrained sketches where used, and native parametric features. No Form (T-spline), base feature, mesh or imported freeform bodies remain in final geometry. Flex outer-form drivers and overall size; check recompute and internal fit. Measure deviation from any supplied freeform reference. Record an exception only for explicitly requested shape-only work. |

## Evidence record for each check

| Field | Record |
|---|---|
| Check and scenario | V-ID, model revision, parameter case or pose |
| Criterion | Expected result or allowable band, units, controlled source |
| Result | Observed value or diagnostics, method, artifact/log/location |
| Status and action | Status, disposition, owner for open issues |

Finish with the validated scope, cases tested, unresolved issues, and release decision. CAD measurements establish geometry under the sampled settings. Manufacturing and physical performance require their own evidence.

## Print-specific release checks

Use these checks when the build includes printed parts. Record the observed evidence or mark the check pending, in addition to the general model checks above.

- **Print and joints:** Check oriented bounds in the actual slicer build volume, including support/brim; inspect seam access, lead-ins, separate alignment and retention, and layer direction. For critical mating features, measure a representative fit coupon before claiming physical fit.
- **Assembly and wiring:** Verify install and removal order, clearance for connectors and tools, sensor alignment and keep-outs, service slack and minimum bend room, seam/fastener pinch points and strain relief. Confirm airflow paths and mark any thermal assumptions pending physical test.
- **Fastener fit:** Match BOM and source drawing for each fastener and its mating hardware. Check head seating, engagement, bottom-out/depth and tool clearance. Record any CAD stand-ins.
- **Handoff:** Provide print-part exports, assembly order, BOM and CAD sources, pending fit or load tests, and distinct CAD, slicer and physical-test statuses. See [3D Printing and Prototype Assembly](3D_Printing_Assembly.md).
