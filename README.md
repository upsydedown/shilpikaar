![Shilpikaar · From reference to sculpted form. A gold elevation drawn from the tower mesh on a dark drafting grid.](examples/images/frontispiece.png)

<p align="center">
  <a href="#the-gallery">Gallery</a> &nbsp; ◆ &nbsp;
  <a href="#the-workbench">Explore in 3D</a> &nbsp; ◆ &nbsp;
  <a href="#first-build">First build</a> &nbsp; ◆ &nbsp;
  <a href="#under-the-surface">Pipeline</a>
</p>

**Shilpikaar** is a Codex skill for building editable 3D assets from photographs, sketches, plans and existing meshes. Start with the shape that reads across a courtyard. Finish with the grooves that catch the light from an arm’s length away.

Use it for architecture, sculpture, vehicles, props and environments. The agent writes the modeling code for each subject. A [Python runner](scripts/pipeline.py) checks photo overlap, runs the build stages and packages the results.

## The gallery

These are interpretive reconstructions from the projects that shaped Shilpikaar. The two loose carvings below come from the revised temple model. Open each study to see how a reference changed a modeling decision.

[![Cliff-rim view across the sanctuary tower, carved roof and excavated courtyard at Ellora](examples/images/kailasa.jpg)](examples/images/kailasa.jpg)

**01 &nbsp; / &nbsp; Kailasa Temple, Ellora** · Carving a roof from the outside in

<details>
<summary><strong>Study the roof and tower side by side</strong></summary>

| Lotus roof | Sanctuary tower |
| :--- | :--- |
| [![Three bands of petals and four lions](examples/images/lotus.jpg)](examples/images/lotus.jpg) | [![The tower’s diminishing tiers and fluted crown](examples/images/tower.jpg)](examples/images/tower.jpg) |
| [Lotus GLB](examples/models/lotus.glb) · 62,954 triangles | [Tower GLB](examples/models/tower.glb) · 126,490 triangles |

The roof photographs showed a broad circular carving. The revised model places three rings of petals around four lions. On the tower, projecting cornices cast separate shadows at each level. Try turning the light across the façade in the [viewer](#the-workbench).

Nine reference photographs informed the revision. Feature matching found no reliable pairs for triangulation, so proportions and carving depths are estimates. These studies carry vertex colors. The full scene adds stone shaders, terrain and atmospheric lighting.

</details>

<details>
<summary><strong>Compare the earlier stone and elephant studies</strong></summary>

[![Early aerial and elephant views next to the first basalt revision](examples/images/comparison.jpg)](examples/images/comparison.jpg)

Look at the silhouettes of the ears, the folds along the trunks and the spaces beneath the tusks. The two columns show an earlier modeling pass, before the roof revision above.

</details>

<details>
<summary><strong>See a frame from the flight sequence</strong></summary>

[![A peacock seen from behind as it flies over the excavated courtyard](examples/images/flight.jpg)](examples/images/flight.jpg)

The original film used an earlier model. From this distance, the gap between the tower and the surrounding rock carries more visual weight than individual carvings.

</details>

[![Aerial view of the surviving outer wall and exposed seating of the Colosseum](examples/images/rome.jpg)](examples/images/rome.jpg)

**02 &nbsp; / &nbsp; Colosseum, Rome, circa 1370** · Building a rhythm of arches

<details>
<summary><strong>Step down to the arena floor</strong></summary>

[![The arena floor, open galleries and broken arcades seen at eye level](examples/images/arena.jpg)](examples/images/arena.jpg)

The outer arches and the inner vaults use the same divisions around an ellipse. That keeps the piers aligned when the curve changes. The broken sections, rubble and workshop positions interpret the medieval site. This earlier project established the repeatable modeling approach used in the skill.

</details>

## The workbench

[![Shilpikaar model inspector with a carved tower and controls for light and wireframe](examples/images/inspect.jpg)](examples/Inspect.html)

**[Open the viewer file](examples/Inspect.html)** · [Tower model](examples/models/tower.glb) · [Lotus model](examples/models/lotus.glb)

On GitHub, download the viewer using **Download raw file**. Open the saved HTML in a browser with WebGL 2. Both models are embedded, so the viewer works offline. The GLBs can also be imported separately into a 3D editor.

1. Start on **Tower**. Drag to orbit and scroll to zoom in on an arch.
2. Move **Light** until the side of the arch falls into shadow.
3. Turn on **Wireframe** to locate the modeled edges.
4. Switch to **Lotus** and look straight down. Follow a single petal around the outer ring.

## First build

To try the skill in Codex, place the extracted `shilpikaar` folder in your skill directory. For a repository-local setup, use `.agents/skills/shilpikaar/` with [SKILL.md](SKILL.md) at its root. Start a new session in that project.

**Choose a brief** and copy it into your session.

<details open>
<summary><strong>Reconstruct a photographed object</strong></summary>

```text
$shilpikaar Build an editable model of the object in photos/.
Use the ruler in the front view for scale. Reserve the rear view for validation.
Show the silhouette before adding wear. Mark anything you had to infer.
Deliver a master GLB, two web versions and an orbit viewer.
```

</details>

<details>
<summary><strong>Build a mechanical prop</strong></summary>

```text
$shilpikaar Make a brass desk lamp with a 180 mm base and two hinged arms.
Keep the arms, shade and screws separate. Check the pivots and clearance.
Show the lamp folded and extended under the same lighting.
```

</details>

<details>
<summary><strong>Refine an existing model</strong></summary>

```text
$shilpikaar Inspect my GLB and preserve the original. Check the scale,
silhouette, normals and materials. Make a mobile version and compare it
with the master from the same camera. Report lost details and file sizes.
```

</details>

## Under the surface

| Stage | What to inspect |
| --- | --- |
| Reference | Which views overlap? Which dimension fixes the scale? |
| Geometry | Do the silhouette, openings and moving parts line up? |
| Materials | Does a surface feature belong in geometry, color or roughness? |
| Baking | Do fine details survive on the lighter mesh? |
| Export | Do all three GLBs open with the same orientation and scale? |
| Viewer and tests | Can you orbit, inspect close details and load on a smaller screen? |

<details>
<summary><strong>Run the photo check from a terminal</strong></summary>

Use Python 3.11 or newer. From the folder containing this README, run these commands in a Bash-compatible terminal. Put copies of your reference images in `study/photos/` before the last command.

```bash
export SKILL_DIR="$PWD"
mkdir -p study/photos
cd study
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install opencv-python-headless
python3 "$SKILL_DIR/scripts/pipeline.py" photos
```

Read `.work/matches.json` for image dimensions, feature counts and matching points. A low match count can still leave useful evidence for proportions and surface texture. Check repeated patterns against the actual images before treating matches as physical landmarks.

</details>

<details>
<summary><strong>Run the full build or package an existing project</strong></summary>

From the project folder, use the same `SKILL_DIR` as above. The agent creates the subject-specific scripts and a trusted `pipeline.json` with six command arrays called `geometry`, `materials`, `bake`, `export`, `viewer` and `test`. Review these commands before execution. The [skill instructions](SKILL.md#automate-the-build) include a sample configuration.

```bash
python3 "$SKILL_DIR/scripts/pipeline.py" build --memory ../shared/methods.json
```

For an already tested export, place `master.glb`, `detail.glb` and `mobile.glb` inside `delivery/`. Include only files intended for distribution. Run the following command to skip project generation.

```bash
python3 "$SKILL_DIR/scripts/pipeline.py" pack --memory ../shared/methods.json
```

The two gallery GLBs depict different subjects. The packer expects three levels of detail from the same subject. It checks basic GLB structure and triangle ordering, records hashes in `asset.json`, writes gzip copies of the two web models and tests the resulting `delivery.zip`.

</details>

<details>
<summary><strong>What improves between runs?</strong></summary>

The runner tries gzip settings three times each and checks that decompression restores every byte. Among files within 1% of the smallest result, it favors the quickest median time. It keeps a qualifying previous setting unless the alternative saves at least 5% in runtime.

Reuse the same memory file to carry those measurements between builds. Broader changes to geometry, lighting and materials require agent-led visual comparisons. Nothing runs in the background.

</details>

---

The offline inspector includes Three.js and its MIT license. The scene renders illustrate the modeling workflow. The original projects used Poly Haven materials. Check the rights for any additional reference images before sharing a new build.

[Back to the gallery ↑](#the-gallery)
