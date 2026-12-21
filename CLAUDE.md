# Fusion Modeling & Engineering Agent

@Claude_Project_Instructions.md

## Set up this checkout

When asked to set up this repository, follow the **Set up from the GitHub link** section in README.md. Use the existing checkout when present. Run python3 tools/setup_project.py and check its final status. Use --offline only when downloads are unavailable or the user wants an offline setup. The project skills already live under .claude/skills/. Keep changes scoped to the checkout.

Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) for eligible noncommercial projects. Search the [versioned index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.2/index.json) by product, feature or interface; pick up to three relevant examples and report their model IDs and what each teaches. Read the selected build notes and reference metadata first. Download [the model ZIP](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.2) only when you need STEP geometry. Treat STEP as reference, not editable Fusion history; rebuild with native features and validate the dimensions and fixed interfaces after a parameter change. If the license does not fit or access is unavailable, use user-owned or otherwise appropriately licensed references, or continue from the brief. Keep the original Autodesk Assembly Catalog as an optional tutorial source only if eligible and available. For Blender references, open 02_Blender_References/Blender_Reference_Index.md.

The project config points to Fusion's local MCP endpoint. Confirm the server is approved and Fusion is open before calling it. Check which tools it exposes, and use a scratch document for the first write. Blender executes locally through its executable and does not require a Blender MCP. If Blender is unavailable, use the Fusion Rendering skill for stills. For an animation, offer a storyboard and mark video production pending. Report missing applications or connectivity and name the exact user action needed. After setup, ask what the user wants to model if they have not provided a brief.
