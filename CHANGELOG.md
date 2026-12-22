# Changelog

## v0.2.0 — 2026-12-22

## New default CAD reference library

The Fusion modeling agent now uses the [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library) as its primary model-reference source for eligible noncommercial projects.

- **100 original CAD models** with searchable metadata, build notes, previews, STEP geometry and 3MF slicer references.
- Search the catalog before downloading and select up to three relevant examples. Use their design methods and reference geometry to build editable, native Fusion models.
- [Download the AiD model pack](https://github.com/mattward5500/aid-cad-reference-library/releases/tag/v0.1.2) separately. The library is licensed under CC BY-NC 4.0 (noncommercial use with attribution).
- The Autodesk Fusion 360 Gallery Dataset is now an optional source for the original tutorial and other eligible non-commercial research. Obtain it through [Autodesk's official GitHub](https://github.com/AutodeskAILab/Fusion360GalleryDataset) under [Autodesk's own license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md). No Gallery files are redistributed here. This provides an alternate workflow for [issue #2](https://github.com/mattward5500/fusion-modeling-agent/issues/2), not a fix for Autodesk's HTTP 403 downloads.
- Updated the setup instructions, reference guide, searchable source index and modeling skill ZIP. The [3D-printing branch](https://github.com/mattward5500/fusion-modeling-agent/tree/3d-printing) follows the same reference strategy while retaining its print-assembly guidance.

## Updating

- New users: follow the [setup instructions](https://github.com/mattward5500/fusion-modeling-agent/blob/v0.2.0/README.md).
- Existing checkouts: update the branch you already use (`git pull --ff-only` from a clean checkout), then follow the [CAD reference guide](https://github.com/mattward5500/fusion-modeling-agent/blob/v0.2.0/REFERENCE.md).
- Manual skill installations: download the updated fusion-modeling-skill.zip below and replace the older skill. Rendering skills are included for convenience and are unchanged.

The agent's own MIT license is unchanged. STEP imports are reference geometry, not native parametric feature history. Public download and skill package integrity have been verified; native Fusion rebuilds of the AiD library have not been verified in this release.

See the [change history](https://github.com/mattward5500/fusion-modeling-agent/compare/v0.1.0...v0.2.0). The original v0.1.0 video companion remains available.

## v0.1.0 — 2026-12-07

Original [video companion](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.1.0).
