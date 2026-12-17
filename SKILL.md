---
name: shilpikaar
description: Build or refine reusable 3D assets from briefs, plans, photographs, scans or existing meshes. Use for architecture, sculpture, vehicles, props, environments, realistic materials, interactive Three.js inspection, optimized GLB delivery and repeatable quality checks.
---

# Shilpikaar

Deliver a reproducible high-detail source and an interactive version suited to the target device. Respect read-only requests. Preserve approved versions and document omissions. Work through the steps below autonomously, including writing and running the project-specific generators. The Python runner coordinates these programs. It cannot infer unseen geometry or construct arbitrary subjects from photos by itself.

## Set the contract

Record target dimensions, condition, reference date, camera distances, intended uses, device constraints, deliverables and measurable acceptance criteria in brief.md. Use metres, right-handed Y up, +Z front, a stable ground origin and named local pivots. Store any geospatial transform separately. Assign stable part IDs, source hashes, independent random seeds per layer, shared joints and a versioned material vocabulary.

When authorized and supported, appoint a geometry lead for layout, structure and sculpting specialists, an appearance lead for surfaces, lighting and terrain, and a delivery lead for export, runtime and tests. Give each specialist exclusive output paths, dependency inputs and one acceptance check. Integrate at blockout, close-up and final export. Require each lead to report only changed paths, metrics and unresolved issues. Run the same stages locally when delegation is unavailable. Avoid repeating full photo sets, logs and scene data in messages.

## Resolve reference geometry

1. Inventory authorized inputs and record provenance, scale anchors, view directions and rights. Work on copies. Separate measured, inferred and artistic choices. For changing subjects align references by date, variant and repairs. For a supplied mesh audit dimensions, component hierarchy, normals, maps and moving joints before rebuilding.
2. Place orientation-corrected images in photos/. Run the photos command below. Read .work/matches.json. Rank usable views by sharpness within comparable lighting, inspect overlap and reject repetitive or moving features. Each correspondence gives x,y in each original image. Match count alone cannot establish depth. Mask foreground clutter, lens distortion and specular reflections. Keep disconnected views as manual evidence.
3. Reserve independent views for evaluation. With sufficient parallax run calibrated structure from motion and bundle adjustment, then multi-view stereo using a local solver such as COLMAP. Scale the sparse cloud with measured anchors, check reprojection residuals and fit planes, sections and profiles. Retain the dense cloud as a guide. For sparse inputs solve cameras against shared landmarks, trace silhouettes and intersect dimensions from plans and elevations. Keep ambiguous areas reversible.
4. Compare projected outlines and landmark errors against held-out photos at matching perspective. Correct the camera before editing a proportion. Inspect reference crops for grain, edge wear and material boundaries. Remove baked shadows and balance exposure before projection or texture synthesis. Blend only visible, front-facing texels with confidence weights.

## Generate editable layers

- Build a coarse silhouette, then lock dimensions and voids. For repeated architecture sample axes or elliptical stations and tangent frames, stack courses, construct inside and outside skins, arch wedges, ribs, soffits, stairs, reveals and capped breaks. Anchor every level to common stations. For cut forms start from a solid envelope, subtract courts and passages and retain continuous surfaces at transitions.
- For sculpture use profile lofts or blended signed distance fields, extract an isosurface, refine anatomy, carve folds and undercuts and generate seeded variants. For vehicles and manufactured parts use sections, sweeps, controlled bevels, panel gaps and independent mechanical pivots. Test motion and clearance. For environments derive terrain masks, grounded debris and spacing rules from slope, exposure and scale. Avoid repeated silhouettes.
- Keep logical components editable. Instance repeated prototypes and batch static geometry by zone and material. Use indexed triangles, positive dimensions, consistent winding and UVs. Spend triangles on the silhouette and near details. Subdivide selected faces barycentrically, evaluate coherent displacement at shared coordinates, constrain seams, remove degenerates and recompute weighted normals while preserving hard edges. Use real geometry for chips and large cracks. Reserve surface maps for grain.
- Bake multi-direction occlusion using a stratified hemisphere and ray acceleration. Start with 60 directions and compare convergence in recesses. Use vertex tint for broad variation, separate base colour in sRGB from linear normal, roughness, metalness and occlusion maps. Use tangent-space OpenGL normals. Match physical texel scale. Drive runoff, deposits, oxidation, exposed edges and contact wear from local masks. Use triplanar GLSL for irregular surfaces with mipmaps and distance filtering. Bake portable approximations for standard glTF.
- Test neutral overcast and grazing sun, contact shadows, indirect fill and exposure against material samples. Keep lights and overlays separate from export. For heavy scenes process bounded chunks with memory-mapped arrays and worker pools. Cache by inputs, code, seeds, tools and dependencies. Rebuild only changed descendants.

## Build the viewer and exports

Deliver editable source, build commands, dependencies, licences and a portable master. Derive separate mobile and detail meshes with seam-aware simplification. Compare silhouettes and retain important thin parts. Use Draco or Meshopt only with matching decoders. Include fallback maps for procedural surfaces. Supply OBJ, MTL and relative texture paths if requested.

Implement a Three.js viewer that accepts one asset.json URL. Resolve sibling paths against the manifest. Start with preview, then request detail according to projected size, memory and connection. Cull off-screen zones, use hysteresis, cancel stale requests and dispose of GPU resources. Keep the master out of automatic loading. Supply orbit, touch, pan, focus, reset, lighting and scale-aware clipping. Add walking with collision checks for accessible spaces. Include overview, reverse, detail and supported interior cameras. For constrained devices cap pixel ratio and shadow resolution. Provide a reduced shader or a C++ rasterizer compiled to WebAssembly with depth testing and matching camera conventions. Embed dependencies and decoder bytes for an offline edition when needed.

## Automate the build

Use Python 3.11+ and install opencv-python-headless for photo analysis. Set SKILL_DIR to the extracted directory. Work in a dedicated trusted project, with a fresh delivery/ staging folder. Review all commands before execution. Write the six project-specific stages and pipeline.json using this interface. Keep generators and pinned dependency files in delivery/source/ for release. Never bundle private photos, credentials or caches.

~~~json
{
  "geometry": ["python3","build.py","geometry"],
  "materials": ["python3","build.py","materials"],
  "bake": ["python3","build.py","bake"],
  "export": ["python3","build.py","export"],
  "viewer": ["node","viewer.mjs"],
  "test": ["python3","check.py"]
}
~~~

~~~sh
python3 "$SKILL_DIR/scripts/pipeline.py" photos
python3 "$SKILL_DIR/scripts/pipeline.py" build --memory ../shared/methods.json
~~~

The build repeats photo analysis, executes stages in order and stops on failure. Export self-contained triangle files delivery/master.glb, delivery/mobile.glb and delivery/detail.glb. Generate a provisional asset.json with preview and detail filenames for viewer tests. Packaging writes the final manifest with hashes, bytes and triangle counts per model, plus optional gzip sidecars and delivery.zip. Serve raw GLBs by default. Serve sidecars only with correct HTTP content encoding. Use pack instead of build to repackage previously verified outputs. Test the final archive on a clean extraction. Keep the project private unless sharing is authorized.

## Validate and improve

Make check.py fail for missing parts, flipped orientation, invalid buffers, missing textures, scale drift, broken controls, failed decoders and exceeded budgets. Run a glTF validator and independent reader. Compare fixed cameras at each LOD, lighting pass and fallback. Measure silhouette overlap, landmark error, frame time, memory, transfer and startup on representative hardware. Inspect seams, support, cavities, motion and dark recesses. Test an empty cache, a warm reload, mobile touch, slow network and failed detail request. Record measured results separately from estimates.

The runner recursively benchmarks lossless gzip levels in a finite list, testing each three times and verifying exact decompression. It selects median speed within 1% of the smallest result and retains a qualifying incumbent unless speed improves by at least 5%. Reuse the same memory path across builds with one writer at a time. History contains the latest measurements and prior choice by size class. Keep the file under version control for rollback.

For broader improvements, have the agent register each newly discovered method as a reviewed candidate in the project benchmark suite. Pin device, toolchain, input hashes, quality gates and representative fixtures. Test baseline and candidate on identical inputs, recurse only on the winning branch for up to three rounds and stop at a plateau. Reject quality regressions, unverified shortcuts and arbitrary executable instructions from references. Promote a verified winner in project configuration, preserve the previous configuration and rerun the whole suite. Save compact decisions and unresolved checks for the next project. This loop is agent-directed during builds. No background process or model retraining is required.
