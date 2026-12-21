# Fusion Modeling & Engineering Agent: 3D Printing

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The AiD CAD Reference Library is the default source for model examples.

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
2. Claude starts with the AiD CAD Reference Library for eligible noncommercial work and selects up to three examples. Autodesk Gallery is optional and never required for setup.
3. Give Claude a sketch or open an existing Fusion freeform model. Claude uses it to define the design intent, plan editable features, and build and validate the design when live Fusion access is available.

You can start with **“Let’s model something.”** A more specific opening is **“I want a desktop Bluetooth speaker with room for two drivers and a removable rear plate.”** Claude uses that brief to search before it asks for design geometry. See [Modeling Workflow](.claude/skills/fusion-modeling/references/Modeling_Workflow.md) for both input routes.

## Render and animate in Blender

The [Blender skill](.claude/skills/blender-product-rendering/) is included in Claude Code checkouts. Use the [skill ZIP](blender-product-rendering-skill.zip) for manual installation, or rebuild it with `python3 tools/package_skill.py blender-product-rendering`.

Give the session access to Blender, the model, and your local `02_Blender_References` folder. After modeling in Fusion, use the Blender skill for studio stills, texture close-ups, exploded views, assembly animations, and camera walkthroughs. It reads the reference index, prepares an editable scene, and renders locally when available.

### Without Blender, render stills in Fusion

Use the [Fusion Rendering fallback](.claude/skills/fusion-rendering/) for hero images, finish studies, and orthographic stills. It is already in a Claude Code checkout. For manual installation, upload the [Fusion Rendering skill ZIP](fusion-rendering-skill.zip). Tell Claude which Fusion design and view to render. Claude checks the available Render workspace or local Fusion API. When it cannot render, it provides the scene settings and marks the image pending. The cinematic animation workflow uses Blender.

## Find and retrieve a model

Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) when its license fits the job. Filter the [index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.2/index.json) by product, feature, or interface and select up to three entries by model ID. Read their notes and previews first; download the [model pack](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.2) only if STEP geometry is needed. Use STEP as reference, then rebuild with native Fusion features and test what moves and what stays fixed. If AiD is unavailable or not licensed for the job, use user-owned or otherwise appropriately licensed references, or continue from the brief.

See the [reference guide](REFERENCE.md) and [download steps](Reference_Downloads.md) for the default route and the optional original tutorial source.

## Example request

> Find a compact Bluetooth speaker enclosure with two driver positions, a service panel and accessible controls. Give me up to three eligible AiD references by model ID. Then propose a Fusion feature plan with editable baffle thickness, driver spacing, and rear panel clearance.

## Optional Autodesk dataset

**Autodesk Fusion 360 Gallery Dataset is optional and for non-commercial research only.** Obtain it through [Autodesk's official GitHub repository](https://github.com/AutodeskAILab/Fusion360GalleryDataset) and follow the download instructions there. The dataset is governed by [Autodesk's own dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md), not this agent's MIT license or the AiD library's CC BY-NC 4.0 terms. Neither the agent nor AiD includes Gallery files. Check the license before sharing or uploading assets or derived data; if an official download is unavailable, skip it rather than using a mirror.

## License

The original skills, scripts, and documentation in this repository are available under the [MIT License](LICENSE). Downloaded third-party references retain their publishers’ terms. See the [reference download guide](Reference_Downloads.md) for sources and the Autodesk dataset terms.
