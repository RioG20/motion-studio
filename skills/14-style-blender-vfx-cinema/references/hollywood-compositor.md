# Hollywood Blender 5.x Multi-Pass Compositor & `60 fps` Pipeline Reference

Based on proven production workflows (`AO + Mist + Fog Glow + AgX`), always wire this Compositor setup into Blender 5.x scenes so renders have film depth instead of dry CGI flatness.

## 1. Blender 5.x Python Snippet — View Layer Passes + Compositor Tree

```python
import bpy

scene = bpy.context.scene
vl = scene.view_layers[0]
vl.use_pass_ambient_occlusion = True
vl.use_pass_mist = True

# Configure Mist depth (starts just past foreground hero, peaks at distant mountains)
scene.world.mist_settings.use_mist = True
scene.world.mist_settings.start = 3.5
scene.world.mist_settings.depth = 18.0
scene.world.mist_settings.falloff = "QUADRATIC"

scene.use_nodes = True
tree = getattr(scene, "node_tree", None) or bpy.data.node_groups.new("CinemaComp", "CompositorNodeTree")
if hasattr(scene, "compositing_node_group"):
    scene.compositing_node_group = tree

nodes = tree.nodes
links = tree.links
nodes.clear()

rl = nodes.new("CompositorNodeRLayers")
comp = nodes.new("CompositorNodeComposite")

# 1) Multiply Ambient Occlusion (0.38 strength) to anchor troops, hooves, rocks & tents
ao_mix = nodes.new("CompositorNodeMixRGB")
ao_mix.blend_type = "MULTIPLY"
ao_mix.inputs["Fac"].default_value = 0.38
links.new(rl.outputs["Image"], ao_mix.inputs[1])
if "AO" in rl.outputs:
    links.new(rl.outputs["AO"], ao_mix.inputs[2])
else:
    ao_mix.inputs[2].default_value = (1.0, 1.0, 1.0, 1.0)

# 2) Atmospheric Sunset / Dawn Mist Pass Depth Blend (warm amber horizon haze)
mist_mix = nodes.new("CompositorNodeMixRGB")
mist_mix.blend_type = "SCREEN"
mist_col = (0.48, 0.24, 0.12, 1.0)  # Golden-amber sunset; use (0.16, 0.22, 0.30, 1.0) for cool dawn
mist_mix.inputs[2].default_value = mist_col

mist_scale = nodes.new("CompositorNodeMath")
mist_scale.operation = "MULTIPLY"
mist_scale.inputs[1].default_value = 0.42
if "Mist" in rl.outputs:
    links.new(rl.outputs["Mist"], mist_scale.inputs[0])
else:
    mist_scale.inputs[0].default_value = 0.0
links.new(mist_scale.outputs[0], mist_mix.inputs["Fac"])
links.new(ao_mix.outputs["Image"], mist_mix.inputs[1])

# 3) Cinematic Fog Glow (sunset rim, campfires, muzzle flashes, VFX energy)
glare = nodes.new("CompositorNodeGlare")
glare.glare_type = "FOG_GLOW"
glare.quality = "HIGH"
glare.threshold = 1.15
glare.size = 7
links.new(mist_mix.outputs["Image"], glare.inputs["Image"])

# 4) Subtle Cinema Lens Dispersion
lens = nodes.new("CompositorNodeLensdist")
lens.inputs["Distortion"].default_value = -0.008
lens.inputs["Dispersion"].default_value = 0.004
links.new(glare.outputs["Image"], lens.inputs["Image"])
links.new(lens.outputs["Image"], comp.inputs["Image"])
```

*(Note: Verify `CompositorNodeComposite` vs `NodeGroupOutput` if using Blender 5.x `compositing_node_group` API, testing once on `--preview`.)*

## 2. Organic Handheld / Helicopter Camera Weight (`Camera Shakify` / Procedural Noise)

When `camera_shakify` is enabled, attach a subtle preset (`Handheld_Subtle` or `Helicopter_LowFreq`) on `cam_obj`, OR add gentle non-repeating multi-sine organic drift to `cam_obj.rotation_euler` / `target_empty.location` scaled by timeline `t` (`amplitude <= 0.018 rad`).

## 3. `60 fps` Encoding & Optical-Flow Export Contract

- **Native EEVEE `60 fps`**:
  ```bash
  ffmpeg -y -framerate 60 -i "frames/f_%04d.jpg" -c:v libx264 -pix_fmt yuv420p -g 1 -crf 17 -movflags +faststart out_60fps.mp4
  ```
- **Cycles OptiX `30 fps` → Smooth `60 fps` (Local AI Optical-Flow / Motion Interpolation)**:
  Use local `RIFE` on RTX 5060 (preferred zero-artifact frame doubling) or FFmpeg optical-flow `minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`, then re-encode with `-g 1` (`all-intra`) so HyperFrames seeks every `60 fps` frame instantaneously.
