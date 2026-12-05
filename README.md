# Fusion Modeling & Engineering Agent

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The Assembly Catalog lets you narrow a project to a few reference models before importing geometry.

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

## Render a completed model

Install [fusion-rendering-skill.zip](fusion-rendering-skill.zip) as a second Claude Skill, or run `python3 tools/package_skill.py fusion-rendering` to rebuild the ZIP. For Claude Code, run `cp -R skills/fusion-rendering .claude/skills/` after the setup above.

After the model handoff, ask Claude for the views and finish you want. For example, “Render the current speaker revision in matte charcoal. Show the grille and controls in a three-quarter view and the ports in a rear view.” The [rendering skill](skills/fusion-rendering/SKILL.md) covers scene setup, local Fusion rendering, and image review. When the session cannot render, it provides settings for an operator and marks execution pending.

## Render in Blender

Install [blender-product-rendering-skill.zip](blender-product-rendering-skill.zip) as a Claude Skill. In Claude Code, copy the [skill folder](skills/blender-product-rendering/) into .claude/skills/. Rebuild the ZIP with python3 tools/package_skill.py blender-product-rendering.

Give the session access to Blender, the model, and your local 02_Blender_References folder. The skill reads Blender_Reference_Index.md and chooses examples for each shot. Ask for a studio hero, a material close-up, an exploded still, or a cinematic exploded animation. It prepares an editable scene and runs Blender locally when available. The source examples are kept in the local library.

## Animate a completed model

Install [fusion-animation-skill.zip](fusion-animation-skill.zip) as its own Claude Skill, or run `python3 tools/package_skill.py fusion-animation` to rebuild the ZIP. For Claude Code, copy the [animation skill folder](skills/fusion-animation/) to `.claude/skills/`.

After the model handoff, ask for an exploded view, assembly sequence, or camera walkthrough. For example, “Make an eight-second exploded view of the current speaker. Keep the chassis fixed, remove the rear cover, and reveal the PCB and driver.” The [animation skill](skills/fusion-animation/SKILL.md) plans the storyboard, checks Fusion's available controls, and verifies the video if it can publish. If execution is unavailable, it delivers the timed storyboard with publishing pending.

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
