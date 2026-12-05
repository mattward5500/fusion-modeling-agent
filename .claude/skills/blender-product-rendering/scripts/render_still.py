"""Render and verify a PNG using a saved Blender scene."""
import argparse
from pathlib import Path
import sys
import tempfile

import bpy


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene")
    parser.add_argument("--camera")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-side", type=positive)
    parser.add_argument("--samples", type=positive)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    output = args.output.expanduser().resolve()
    if output.suffix.lower() != ".png" or output.exists():
        parser.error("choose a new PNG output path")
    if not bpy.data.filepath:
        parser.error("open a saved Blender scene first")

    scene = bpy.data.scenes.get(args.scene) if args.scene else bpy.context.scene
    if scene is None:
        parser.error(f"unknown scene: {args.scene}")
    camera = scene.objects.get(args.camera) if args.camera else scene.camera
    if camera is None or camera.type != "CAMERA":
        parser.error("choose a camera in the selected scene")
    if args.samples is not None and scene.render.engine != "CYCLES":
        parser.error("--samples requires Cycles")
    settings = scene.render
    if settings.use_border and settings.use_crop_to_border:
        parser.error("disable cropped render borders before rendering")

    scene.camera = camera
    if args.max_side is not None:
        scale = min(settings.resolution_percentage / 100,
                    args.max_side / max(settings.resolution_x, settings.resolution_y))
        settings.resolution_x = max(4, round(settings.resolution_x * scale))
        settings.resolution_y = max(4, round(settings.resolution_y * scale))
        settings.resolution_percentage = 100
    if args.samples is not None:
        scene.cycles.samples = args.samples

    settings.image_settings.file_format = "PNG"
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        image_file = Path(temporary) / "still.png"
        settings.filepath = str(image_file)
        status = bpy.ops.render.render(write_still=True, scene=scene.name)
        if "FINISHED" not in status or not image_file.is_file():
            raise RuntimeError(f"PNG render did not finish: {status}")
        image = bpy.data.images.load(str(image_file), check_existing=False)
        actual = tuple(image.size)
        expected = tuple(value * settings.resolution_percentage // 100
                         for value in (settings.resolution_x, settings.resolution_y))
        if actual != expected:
            raise RuntimeError(f"PNG dimensions are {actual}, expected {expected}")
        output.hardlink_to(image_file)
    print(f"Verified PNG {output} ({actual[0]} × {actual[1]})")


if __name__ == "__main__":
    main()
