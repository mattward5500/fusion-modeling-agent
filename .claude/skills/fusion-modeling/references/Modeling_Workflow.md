# Modeling Workflow

Use this guide with the Claude Project instructions or the Fusion Modeling Skill. The project files supply the design method. Live modeling requires a connected Fusion session or Fusion's script environment with access to the design files.

## 1. Ask for the modeling brief

Start a new job with **“What are you trying to model, and what does it need to do or fit?”** when the user has yet to describe it. If the brief is already present, carry it forward. Capture the intended use, envelope, mating parts, manufacturing process, appearance and acceptance criteria as available. Ask for a missing requirement when it changes reference selection or a critical interface. A sketch or model can wait until after the reference search.

## 2. Search the Assembly Catalog and recommend files

- Search by product and by features such as `speaker enclosure`, `driver mount`, `rear plate`, or `PCB standoff`. Search alternate terms separately so a useful component can surface even when the full product name is absent. Treat assembly titles, tags and component names as clues and check previews where accessible.
- Use the full local `Fusion_Assembly_Catalog.md` when available. If access is limited to the repository's starter shortlist, disclose its coverage. Ask for the full catalog if that would improve the search. Use [Reference Library Index](Reference_Library_Index.json) for source scope and licensing. Gallery assets are limited to non-commercial research. When those terms do not fit the job, use authorized references.
- Return up to three useful references. For each, give the **batch**, **assembly ID**, **what to study**, and **files to retrieve**. Try `<id>/assembly.png` first, `<id>/assembly.json` for component relationships and `<id>/assembly.step` for importable geometry. Point to the exact Autodesk batch archive if it is missing. Extract selected members from a local archive when authorized and available. Explain that the official download is a whole batch.
- If nothing suitable surfaces, report the search coverage and move on. An exact reference is optional. Product requirements and hardware specifications drive dimensions, fit, and performance.

## 3. Receive the design intent

After returning the shortlist, offer the user a **sketch/image** or an **existing Fusion freeform model**. Use either input already provided. If both are available, establish which controls the silhouette, dimensions and interfaces. A user who wants to work directly from a dimensioned brief can proceed once it defines the critical interfaces.

| Input | Inspect and preserve | Translate to editable Fusion features |
|---|---|---|
| Sketch or image | Confirm a known dimension, units, orientation and which views control the shape. Record ambiguity, symmetry and fixed interfaces. | Set datums and controlling sections. Build constrained layout sketches, primary forms, interfaces and details. Ask when an unresolved assumption could change fit or shape materially. |
| Fusion freeform model | Identify the document and revision. Record units, orientation, key sections, silhouette, continuity where specified and the interfaces to preserve. Hold the source as a reference and use a separate copy or version for reconstruction. | Rebuild dimension-critical shapes with editable sketches and features such as extrude, loft and sweep. Retain difficult controlled surfaces when needed. Document retained geometry and which parameters control the rebuilt features. |

Compare the resulting design with the input using measured envelopes, sections or agreed landmarks. Use a specific deviation target when fidelity is critical.

## 4. Plan and build in Fusion

1. Define components, datums, named parameters, valid ranges, feature order and inspection measurements. Use [Modeling Standards](Modeling_Standards.md), [Engineering Design Patterns](Engineering_Design_Patterns.md), and [Manufacturing Guidelines](Manufacturing_Guidelines.md). Identify requirements, proposed defaults and unknowns. Apply references to feature construction and use controlled data to size interfaces.
2. Confirm the active document and available MCP tools. Demonstrate a scratch read/write round-trip before editing the target. Use Fusion Python for supported operations missing from MCP. Without live access, deliver a feature plan or script and identify pending execution. See [Fusion API Reference](Fusion_API_Reference.md).
3. Build in checkpoints. Start with datums and layout, then primary forms, attachments and functional interfaces, then finishing features. Inspect ownership, counts and health at each stage. After partial failure, inspect the working model and recover from the last verified checkpoint before retrying.

## 5. Validate and hand off

Apply [Validation Checklist](Validation_Checklist.md) at nominal settings and representative parameter bounds. Verify shape fidelity, critical dimensions, feature health, clearance, assembly and applicable manufacturing checks. Restore and check the nominal state. Deliver the native editable revision, requested exports, parameters, source and reference IDs, editable scope, assumptions and test evidence. Mark pending checks and the actual release status.

## Local reference files

Keep Autodesk archives and the full catalog local when working with the research datasets. Grant the session access to the folder containing the catalog and archives when selective retrieval is needed. Repository users can build a local inventory as they add batches. Keep the starter shortlist, user-supplied design inputs, and actual modeling deliverables identifiable by file and revision.
