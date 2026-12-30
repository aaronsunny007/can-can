# Can Can · SHIFT Electric Lime

**A 15-second 3D packaging puzzle by Aaron Gandi.** Rotate three sections of a motorsport-inspired energy drink can to put the SHIFT wordmark back together.

[Download the playable demo](https://github.com/aaronsunny007/can-can/raw/refs/heads/main/index.html) and open it in a browser with WebGL 2. The demo includes the model and textures and works offline.

<p align="center"><img src="outputs/SHIFT.png" width="350" alt="SHIFT Electric Lime, a black aluminium can with a lime wordmark and three rotating bands"></p>

## How to play

Drag to inspect the can, then select **Play 15s challenge**. Swipe each band or use the arrows to line up the logo. The counter tracks how many of the three bands are in place. Reset the view to return to the original design.

## Design files

- [Blender scene](outputs/SHIFT.blend) with packed artwork, lighting, camera and separate sleeve meshes
- [Web-ready GLB](outputs/SHIFT.glb) with the label and condensation geometry
- [Vector label](work/SHIFT-01.svg) and [wordmark](work/logo.svg)
- [Product render](outputs/SHIFT.png)

## Rebuild

The [viewer](work/preview.html) uses JavaScript and WebGL 2 with custom [vertex](work/vertex.glsl) and [fragment](work/fragment.glsl) shaders. Run `node work/pack.cjs` from the project root to rebuild `index.html` from the included assets. No server or runtime dependencies are required.

To regenerate the model and render, run `blender --background --factory-startup --python work/model.py` with Blender 5.1.1, then rebuild the viewer. The supplied print texture is ready to use. To change the label artwork, edit the SVG and export it to `work/lime.png` at 3644 × 2480 pixels before rebuilding the model.

SHIFT is an independent, AI-assisted portfolio concept for a fictional brand.
