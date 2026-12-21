# Download the tutorial references

You can follow the tutorial with a Fusion model of your own. If you want the same reference workflow, download only the CAD or Blender assets relevant to your project. The repository contains the skills, instructions, and links to the source publishers.

## 1. AiD CAD Reference Library (recommended)

Start with the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) for eligible noncommercial projects. Search the [versioned index](https://github.com/mattward5500/aid-cad-reference-library/blob/v0.1.1/index.json) by product, feature or interface; pick up to three relevant examples and report their model IDs and what each teaches. Read the selected build notes and reference metadata first. Download [the model ZIP](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.1) only when you need STEP geometry. Treat STEP as reference, not editable Fusion history; rebuild with native features and validate the dimensions and fixed interfaces after a parameter change. If the license does not fit or access is unavailable, use user-owned or otherwise appropriately licensed references, or continue from the brief.

The pack contains 100 original model examples, each with STEP for CAD inspection and 3MF for slicer reference. These are not native Fusion timelines or proof of print readiness. See [license and attribution](https://github.com/mattward5500/aid-cad-reference-library/blob/main/LICENSE-NOTICE.md).

## 2. Original tutorial: Autodesk Fusion Assembly references

1. Open the [Assembly Catalog](catalog/Fusion_Assembly_Catalog.md) and choose a model. Note its batch and assembly ID. The desktop speaker reference is **batch 02, 36189_4338d4eb**.
2. Download the corresponding archive. For the speaker example, download [Autodesk batch 02 (2.0 GB)](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_02.7z) into the repository's local `local-data/` folder. Other batches are linked in the catalog. Autodesk's download is a whole batch, regardless of the number of models you select.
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

Give Claude access to the local catalog or start with the repository shortlist. The Autodesk Gallery Dataset is licensed for non-commercial research. For commercial modeling, work from your own model or use references with suitable terms. [Official Assembly downloads](https://github.com/AutodeskAILab/Fusion360GalleryDataset/tree/master/tools/assembly_download) · [Autodesk dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md)

## 3. Blender scenes, materials, and animation references

Use the [Blender Reference Index](02_Blender_References/Blender_Reference_Index.md) for the publisher links, download steps, and destination folders. The [one-link setup](README.md#set-up-from-the-github-link) downloads three starter assets when Blender is available: the 2K Terlenka material, the Studio Small 08 HDRI, and the Boom Box practice model. Add an editable studio scene or 4K textures from the index if useful. The index also lists visual references for fabric close-ups and exploded animations.

Keep the index and downloaded files together under `02_Blender_References/` and give Claude access to that folder when running the Blender skill. If you use a separate project directory, copy the index into its `02_Blender_References/` folder and preserve the relative paths. Keep original reference scenes intact and save renders in a separate working scene.
