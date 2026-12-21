---
name: fusion-modeling
description: Guide Autodesk Fusion projects from a product brief through AiD-first reference lookup, native parametric construction, and validation.
---

# Fusion modeling

Follow the sequence in [Modeling Workflow](references/Modeling_Workflow.md).

1. **Start with the brief.** When a new modeling job has no brief, ask “What are you trying to model, and what does it need to do or fit?” Reuse details already supplied.
2. **Search for references before requesting design inputs.** Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) when its license fits the job. Filter the [index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.2/index.json) by product, feature, or interface and select up to three entries by model ID. Read their notes and previews first; download the [model pack](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.2) only if STEP geometry is needed. Use STEP as reference, then rebuild with native Fusion features and test what moves and what stays fixed. If AiD is unavailable or not licensed for the job, use user-owned or otherwise appropriately licensed references, or continue from the brief. For the optional research-only Autodesk dataset, follow [Reference Sources](references/Reference_Sources.md).
3. **Ask for a sketch or an existing Fusion freeform model.** Use whichever the user already supplied. Establish scale and constraints from the sketch, or identify the freeform input's important surfaces, sections, and interfaces. Rebuild every final surface with parameter-driven features in a separate design. Stop and explain any blocker. Use non-parametric final geometry only when explicitly requested for a quick freeform or shape-only model.
4. **Build and inspect in Fusion.** Plan components, datums, constraints, drivers and features. Apply [Modeling Standards](references/Modeling_Standards.md), [Engineering Design Patterns](references/Engineering_Design_Patterns.md), and [Manufacturing Guidelines](references/Manufacturing_Guidelines.md). Confirm the live MCP capabilities or use the [API reference](references/Fusion_API_Reference.md) for a local Python route. Without live execution, deliver a plan or script with runtime checks pending.
   For FFF/FDM builds, also use [3D Printing and Prototype Assembly](references/3D_Printing_Assembly.md). Plan the split, printed joins, component insertion and harness exits before committing the shell geometry.
5. **Validate and hand off.** Use the [Validation Checklist](references/Validation_Checklist.md) and report the editable scope, evidence, pending checks, and available native and exchange files.

Use the [Reference Library Index](references/Reference_Library_Index.json) for source scope, licensing and verification status.
