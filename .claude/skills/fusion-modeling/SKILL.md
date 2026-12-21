---
name: fusion-modeling
description: Guide Autodesk Fusion projects from a brief through CAD reference selection, sketch or freeform input, native parametric construction, and validation. Use for mechanical design, assemblies, and manufacturing-aware modeling.
---

# Fusion modeling

Follow the sequence in [Modeling Workflow](references/Modeling_Workflow.md).

1. **Start with the brief.** When a new modeling job has no brief, ask “What are you trying to model, and what does it need to do or fit?” Reuse details already supplied.
2. **Search for references before requesting design inputs.** Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) for eligible noncommercial projects. Search the [versioned index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.1/index.json) by product, feature or interface; pick up to three relevant examples and report their model IDs and what each teaches. Read the selected build notes and reference metadata first. Download [the model ZIP](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.1) only when you need STEP geometry. Treat STEP as reference, not editable Fusion history; rebuild with native features and validate the dimensions and fixed interfaces after a parameter change. If the license does not fit or access is unavailable, use user-owned or otherwise appropriately licensed references, or continue from the brief. Use the original Autodesk Assembly Catalog only when its separate research terms fit and the required data is available.
3. **Ask for a sketch or an existing Fusion freeform model.** Use whichever the user already supplied. Establish scale and constraints from the sketch, or identify the freeform input's important surfaces, sections, and interfaces. Rebuild every final surface with parameter-driven features in a separate design. Stop and explain any blocker. Use non-parametric final geometry only when explicitly requested for a quick freeform or shape-only model.
4. **Build and inspect in Fusion.** Plan components, datums, constraints, drivers and features. Apply [Modeling Standards](references/Modeling_Standards.md), [Engineering Design Patterns](references/Engineering_Design_Patterns.md), and [Manufacturing Guidelines](references/Manufacturing_Guidelines.md). Confirm the live MCP capabilities or use the [API reference](references/Fusion_API_Reference.md) for a local Python route. Without live execution, deliver a plan or script with runtime checks pending.
5. **Validate and hand off.** Use the [Validation Checklist](references/Validation_Checklist.md) and report the editable scope, evidence, pending checks, and available native and exchange files.

Use the [Reference Library Index](references/Reference_Library_Index.json) for source scope, licensing and verification status.
