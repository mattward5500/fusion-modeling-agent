# Download the tutorial references

You can follow the tutorial with a Fusion model of your own. If you want the same reference workflow, download only the CAD or Blender assets relevant to your project. The repository contains the skills, instructions, and links to the source publishers.

## 1. AiD CAD Reference Library (recommended)

Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) for eligible noncommercial projects. Search the [versioned index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.2/index.json) by product, feature or interface; pick up to three relevant examples and report their model IDs and what each teaches. Read the selected build notes and reference metadata first. Download [the model ZIP](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.2) only when you need STEP geometry. Treat STEP as reference, not editable Fusion history; rebuild with native features and validate the dimensions and fixed interfaces after a parameter change. If the license does not fit or access is unavailable, use user-owned or otherwise appropriately licensed references, or continue from the brief.

The pack contains 100 original model examples, each with STEP for CAD inspection and 3MF for slicer reference. These are not native Fusion timelines or proof of print readiness. See [license and attribution](https://github.com/mattward5500/aid-cad-reference-library/blob/main/LICENSE-NOTICE.md).

## 2. Optional: Autodesk Gallery for the original tutorial

**Autodesk Fusion 360 Gallery Dataset is optional and for non-commercial research only.** Obtain it through [Autodesk's official GitHub repository](https://github.com/AutodeskAILab/Fusion360GalleryDataset) and follow the download instructions there. The dataset is governed by [Autodesk's own dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md), not this agent's MIT license or the AiD library's CC BY-NC 4.0 terms. Neither the agent nor AiD includes Gallery files. Check the license before sharing or uploading assets or derived data; if an official download is unavailable, skip it rather than using a mirror.

1. Open the [Assembly Catalog](catalog/Fusion_Assembly_Catalog.md) and choose a model. Note its batch and assembly ID. The desktop speaker reference is **batch 02, 36189_4338d4eb**.
2. If your use qualifies, follow [Autodesk's official Assembly download instructions](https://github.com/AutodeskAILab/Fusion360GalleryDataset/tree/master/tools/assembly_download) for the corresponding archive. For the speaker reference, the expected filename is a1.0.0_02.7z (batch 02). Save it in local-data/. If it is unavailable from Autodesk, skip this step and use AiD if eligible.
3. From the repository root, run the command below with Python 3 and a `bsdtar` installation that supports 7z. It extracts the chosen preview and STEP file. Add `metadata` to the file list if you need the original component names and relationships.

```sh
python3 tools/assembly_catalog.py extract local-data/a1.0.0_02.7z 36189_4338d4eb --output local-data/references --files preview step
```

Look in `local-data/references/batch-02/36189_4338d4eb/`. Inspect `assembly.png`, then open `assembly.step` in Fusion. With an archive utility instead, extract only those members inside the `36189_4338d4eb/` folder. Check that the STEP opens before removing a batch archive you no longer need.

To build a broader local catalog after adding archives to `local-data/`, run:

```sh
python3 tools/assembly_catalog.py index local-data --output local-data/Fusion_Assembly_Catalog.md
python3 tools/assembly_catalog.py search speaker --catalog local-data/Fusion_Assembly_Catalog.md
```

For the default AiD workflow and the separate Gallery terms, see [CAD reference sources](REFERENCE.md).

## 3. Blender scenes, materials, and animation references

Use the [Blender Reference Index](02_Blender_References/Blender_Reference_Index.md) for the publisher links, download steps, and destination folders. The [one-link setup](README.md#set-up-from-the-github-link) downloads three starter assets when Blender is available: the 2K Terlenka material, the Studio Small 08 HDRI, and the Boom Box practice model. Add an editable studio scene or 4K textures from the index if useful. The index also lists visual references for fabric close-ups and exploded animations.

Keep the index and downloaded files together under `02_Blender_References/` and give Claude access to that folder when running the Blender skill. If you use a separate project directory, copy the index into its `02_Blender_References/` folder and preserve the relative paths. Keep original reference scenes intact and save renders in a separate working scene.
