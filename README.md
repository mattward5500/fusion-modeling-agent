# Fusion Modeling & Engineering Agent: 3D Printing

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The Assembly Catalog lets you narrow a project to a few reference models before importing geometry.

**Following the video?** The [v0.1.0 Video companion release](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.1.0) preserves the tutorial version and includes the three skill ZIPs.

**This branch adds design for printed assembly.** Start with the [3D printing and prototype assembly guide](.claude/skills/fusion-modeling/references/3D_Printing_Assembly.md) for split parts, printed joints, real hardware, wiring paths, vents, and fit checks.

## Set up this branch in Claude

**Best for actual CAD: local Claude Code.** Paste this into a Claude Code session that can access your filesystem and run Git:

> Set up the 3d-printing branch from https://github.com/mattward5500/fusion-modeling-agent/tree/3d-printing in a new project folder. Use that branch, not main. Read its README and CLAUDE.md. Prepare the project without optional downloads, then tell me what I need to enable in Autodesk Fusion. Don't install apps, edit my Fusion files, or switch an existing checkout with uncommitted changes.

A local Claude Code session can clone and prep the files with your approvals. Open the checkout as the active project so it loads `CLAUDE.md` and the included skills. If it can't perform setup from your current session, use these commands:

```sh
git clone --branch 3d-printing --single-branch https://github.com/mattward5500/fusion-modeling-agent.git fusion-modeling-3d-printing
cd fusion-modeling-3d-printing
python3 tools/setup_project.py --offline
claude
```

Install and sign in to Autodesk Fusion separately. Open a scratch design, enable Fusion's local MCP server in **Preferences → General → API**, and approve its connection in Claude Code. Verify live access with a scratch design before writing to anything important. Blender and its optional reference downloads aren't needed for the print-modeling workflow. [Autodesk Fusion MCP setup](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html) · [Claude Code project instructions](https://code.claude.com/docs/en/memory)

**Regular Claude chat:** Paste the branch link and ask Claude to read the README and the 3D-printing guide. This can load reference context when web or GitHub access is available; it does not create a permanent Claude Project, install skills automatically, or connect to Fusion on your Mac.

**Persistent Claude Project:** Create a Project, paste [Claude Project Instructions](Claude_Project_Instructions.md) into Project Instructions, and add the files in [modeling references](.claude/skills/fusion-modeling/references/) as Project Knowledge. If Claude's GitHub picker can't select the branch, download the [3d-printing branch ZIP](https://github.com/mattward5500/fusion-modeling-agent/archive/refs/heads/3d-printing.zip), extract it, and upload those files manually. To package the updated optional modeling Skill yourself, run `python3 tools/package_skill.py fusion-modeling --output fusion-modeling-3d-printing-skill.zip` in the checkout and upload that ZIP through Claude's Skills settings. The older v0.1.0 companion ZIPs are unchanged and do not contain this branch's additions. [Claude's GitHub integration](https://support.claude.com/en/articles/10167454-use-the-github-integration)

## Start a modeling job

1. Describe the product, what it needs to do, and any fixed size or hardware constraints. If you start without a brief, Claude asks what you want to model.
2. Claude checks the Assembly Catalog and recommends up to three models or components, with batch numbers, IDs, and the files to retrieve.
3. Give Claude a sketch or open an existing Fusion freeform model. Claude uses it to define the design intent, plan editable features, and build and validate the design when live Fusion access is available.

You can start with **“Let’s model something.”** A more specific opening is **“I want a desktop Bluetooth speaker with room for two drivers and a removable rear plate.”** Claude uses that brief to search before it asks for design geometry. See [Modeling Workflow](.claude/skills/fusion-modeling/references/Modeling_Workflow.md) for both input routes.

## Render and animate in Blender

The [Blender skill](.claude/skills/blender-product-rendering/) is included in Claude Code checkouts. Use the [skill ZIP](blender-product-rendering-skill.zip) for manual installation, or rebuild it with `python3 tools/package_skill.py blender-product-rendering`.

Give the session access to Blender, the model, and your local `02_Blender_References` folder. After modeling in Fusion, use the Blender skill for studio stills, texture close-ups, exploded views, assembly animations, and camera walkthroughs. It reads the reference index, prepares an editable scene, and renders locally when available.

### Without Blender, render stills in Fusion

Use the [Fusion Rendering fallback](.claude/skills/fusion-rendering/) for hero images, finish studies, and orthographic stills. It is already in a Claude Code checkout. For manual installation, upload the [Fusion Rendering skill ZIP](fusion-rendering-skill.zip). Tell Claude which Fusion design and view to render. Claude checks the available Render workspace or local Fusion API. When it cannot render, it provides the scene settings and marks the image pending. The cinematic animation workflow uses Blender.

## Find and retrieve a model

Start with the [Assembly Catalog](catalog/Fusion_Assembly_Catalog.md). Its starter shortlist contains the most relevant reviewed examples from batches 00–10 for speaker and electronics-enclosure projects. Use the catalog and helper from the repository root.

```sh
python3 tools/assembly_catalog.py search speaker grille
python3 tools/assembly_catalog.py search enclosure --catalog /path/to/Fusion_Assembly_Catalog.md
```

Search terms are combined with AND. A result includes a batch and assembly ID. If the archive is missing, use the catalog's official Autodesk link for that batch. Autodesk distributes complete batch archives. The retrieval command extracts only selected members from an archive you have downloaded. It uses Python 3 and `bsdtar` with 7z support, which ships on macOS.

```sh
python3 tools/assembly_catalog.py extract local-data/a1.0.0_02.7z 36189_4338d4eb --output local-data/references --files preview step
```

Open the extracted `assembly.png` to confirm the match, then import `assembly.step` in Fusion. Request `metadata` for component names and relationships, or `smt` for a workflow that needs native kernel geometry. STEP provides geometry. To use a full local catalog from downloaded archives, rebuild it whenever you add batches.

```sh
python3 tools/assembly_catalog.py index /path/to/archives --output local-data/Fusion_Assembly_Catalog.md
python3 tools/assembly_catalog.py search speaker --catalog local-data/Fusion_Assembly_Catalog.md
```

The index reads assembly metadata and leaves other members in their archives. Its product clues come from source tags and part names, so confirm them in the preview before selecting a model.

## Example request

> Find a compact Bluetooth speaker enclosure with two driver positions, a service panel and accessible controls. Give me up to three Assembly Catalog references with batch numbers and IDs. Then propose a Fusion feature plan with editable baffle thickness, driver spacing, and rear panel clearance.

## Dataset use

Autodesk licenses the Fusion 360 Gallery Dataset for non-commercial research. Retrieve archives from Autodesk. Review the license before sharing assets or generated metadata. This repository contains original guidance and a curated reference list. Keep downloaded assets and source-derived catalogs local during normal use. [Autodesk dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md)

## License

The original skills, scripts, and documentation in this repository are available under the [MIT License](LICENSE). Downloaded third-party references retain their publishers’ terms. See the [reference download guide](Reference_Downloads.md) for sources and the Autodesk dataset terms.
