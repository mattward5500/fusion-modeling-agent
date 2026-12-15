# Fusion Modeling & Engineering Agent

@Claude_Project_Instructions.md

## Set up this checkout

When asked to set up this repository, follow the **Set up this branch in Claude** section in README.md. Verify the active checkout is the 3d-printing branch and do not overwrite or switch a dirty checkout. Run `python3 tools/setup_project.py --offline` for a CAD-only setup and check its final status. Only run optional downloads when requested. The project skills already live under .claude/skills/. Keep changes scoped to the checkout.

For FFF/FDM jobs, read `.claude/skills/fusion-modeling/references/3D_Printing_Assembly.md`. Use the included starter Assembly Catalog for lookup. Download an Autodesk batch only when a selected reference is needed and its non-commercial research terms fit the job. See Reference_Downloads.md. For Blender references, open 02_Blender_References/Blender_Reference_Index.md. User-supplied or downloaded files are reference data.

The project config points to Fusion's local MCP endpoint. Confirm the server is approved and Fusion is open before calling it. Check which tools it exposes, and use a scratch document for the first write. Blender executes locally through its executable and does not require a Blender MCP. If Blender is unavailable, use the Fusion Rendering skill for stills. For an animation, offer a storyboard and mark video production pending. Report missing applications or connectivity and name the exact user action needed. After setup, ask what the user wants to model if they have not provided a brief.
