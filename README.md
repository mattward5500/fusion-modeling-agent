# Fusion Modeling & Engineering Agent

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The AiD CAD Reference Library helps you find a few relevant examples before importing geometry.

**Latest update (v0.2.0):** AiD CAD Reference Library is now the default model-reference source for eligible noncommercial jobs. [Release notes](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.2.0) · [Changelog](CHANGELOG.md)

**Following the video?** The [v0.1.0 Video companion release](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.1.0) preserves the tutorial version and includes the three skill ZIPs.

## Set up from the GitHub link

In a **local Claude Code session** with Git and Python 3.9 or newer, paste:

> Set up https://github.com/mattward5500/fusion-modeling-agent on this computer. Follow the repository's setup steps, download the starter Blender references, and check what I still need to enable in Fusion.

Claude can use your existing checkout or clone the repository into a folder you can access. If your session starts elsewhere, open the checkout as the active project so Claude Code loads the included instructions and skills. If you prefer to run setup yourself:

```sh
git clone https://github.com/mattward5500/fusion-modeling-agent.git
cd fusion-modeling-agent
python3 tools/setup_project.py
claude
```

The checkout already contains **Fusion Modeling**, **Blender Product Rendering**, **Fusion Rendering** for fallback stills, the project instructions, the starter Assembly Catalog, and the Fusion MCP configuration. The setup command creates the local working folders. When Blender is available, setup downloads about 66 MB of CC0 references: Terlenka fabric, a studio HDRI, and an importable radio model. It verifies the files and reuses them on subsequent runs. Add `--offline` to set up without downloads. [Claude Code project skills](https://code.claude.com/docs/en/skills#choose-where-skills-load) · [Claude project instructions in a checkout](https://code.claude.com/docs/en/memory)

**One-time app setup.** Install and sign in to Fusion, open a design, then enable **Preferences → General → API → Fusion MCP Server**. Claude Code asks you to approve the project connection to Fusion's default local port when you open the checkout. Install Blender for the full visualization workflow. If setup cannot find Blender, it skips the starter Blender downloads and you can render stills in Fusion. After connecting, test Fusion on a scratch document. [Autodesk connection instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html) · [Blender downloads](https://www.blender.org/download/)

**Using Claude in a browser?** You can still give Claude the link and follow its setup guidance. To configure a Claude Project, paste [Claude Project Instructions](Claude_Project_Instructions.md) into **Set project instructions**, upload the [modeling context files](.claude/skills/fusion-modeling/references/), and optionally install the [modeling ZIP](fusion-modeling-skill.zip), [Blender ZIP](blender-product-rendering-skill.zip), or [Fusion still-render fallback ZIP](fusion-rendering-skill.zip) via **Customize → Skills**. Use a local session or a connected desktop tool for Fusion and Blender execution. [Claude Project setup](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Claude Skill setup](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

**Looking for CAD examples?** The [reference download guide](Reference_Downloads.md) starts with the AiD library. It also preserves the original tutorial's Autodesk lookup and links to Blender examples.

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

> Find a compact Bluetooth speaker enclosure with two driver positions, a service panel and accessible controls. Give me up to three eligible AiD references by model ID, or use my own CAD if this is for commercial work. Then propose a Fusion feature plan with editable baffle thickness, driver spacing, and rear panel clearance.

## Optional Autodesk dataset

**Autodesk Fusion 360 Gallery Dataset is optional and for non-commercial research only.** Obtain it through [Autodesk's official GitHub repository](https://github.com/AutodeskAILab/Fusion360GalleryDataset) and follow the download instructions there. The dataset is governed by [Autodesk's own dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md), not this agent's MIT license or the AiD library's CC BY-NC 4.0 terms. Neither the agent nor AiD includes Gallery files. Check the license before sharing or uploading assets or derived data; if an official download is unavailable, skip it rather than using a mirror.

## License

The original skills, scripts, and documentation in this repository are available under the [MIT License](LICENSE). Downloaded third-party references retain their publishers’ terms. See the [reference download guide](Reference_Downloads.md) for sources and the Autodesk dataset terms.
