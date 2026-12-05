# Fusion Modeling & Engineering Agent

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The Assembly Catalog lets you narrow a project to a few reference models before importing geometry.

Following the video tutorial? Start with [Download the Tutorial References](Reference_Downloads.md) for the Autodesk batch, Blender scenes, materials, and animation examples.

## Set up Claude

Choose the setup that matches how you work.

1. **Claude Skill.** Download [fusion-modeling-skill.zip](fusion-modeling-skill.zip), or run `python3 tools/package_skill.py` from the repository root. In Claude, open **Customize → Skills → + → Create skill → Upload a skill**, then enable it. [Anthropic setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
2. **Claude Code.** Clone or download the repository. From its root, run `mkdir -p .claude/skills` and `cp -R skills/fusion-modeling .claude/skills/`. Open Claude Code in that directory. [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
3. **Claude Project.** Paste [Claude Project Instructions](Claude_Project_Instructions.md) into **Set project instructions**, then upload the seven files in [references](skills/fusion-modeling/references/) as project knowledge. Give the session access to your local Assembly Catalog when available. Share a locally generated catalog or selected rows only if the dataset terms permit the intended use. [Anthropic project setup](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

For live CAD work, install and open Fusion, enable the Autodesk Fusion MCP Server in Fusion preferences, and connect a compatible client. Verify the available tools in a scratch document. The skill can also draft Fusion Python scripts when live tools are unavailable. [Autodesk connection instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html)

## Start a modeling job

1. Describe the product, what it needs to do, and any fixed size or hardware constraints. If you start without a brief, Claude asks what you want to model.
2. Claude checks the Assembly Catalog and recommends up to three models or components, with batch numbers, IDs, and the files to retrieve.
3. Give Claude a sketch or open an existing Fusion freeform model. Claude uses it to define the design intent, plan editable features, and build and validate the design when live Fusion access is available.

You can start with **“Let’s model something.”** A more specific opening is **“I want a desktop Bluetooth speaker with room for two drivers and a removable rear plate.”** Claude uses that brief to search before it asks for design geometry. See [Modeling Workflow](skills/fusion-modeling/references/Modeling_Workflow.md) for both input routes.

## Render and animate in Blender

Install [blender-product-rendering-skill.zip](blender-product-rendering-skill.zip) in Claude. For Claude Code, copy the [skill folder](skills/blender-product-rendering/) to `.claude/skills/`. Rebuild the ZIP with `python3 tools/package_skill.py blender-product-rendering`.

Give the session access to Blender, the model, and your local `02_Blender_References` folder. After modeling in Fusion, use the Blender skill for studio stills, texture close-ups, exploded views, assembly animations, and camera walkthroughs. It reads the reference index, prepares an editable scene, and renders locally when available.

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
