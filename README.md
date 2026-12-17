<p align="center">
  <img src="examples/images/frontispiece.png" alt="Shilpikaar architectural study in gold on deep teal" width="100%">
</p>

<h1 align="center">Shilpikaar</h1>
<p align="center"><b>3D asset creation and refinement for coding agents</b></p>
<p align="center">
  <a href="#studio-console">Console</a> · <a href="#install">Install</a> · <a href="#repository">Files</a> · <a href="#gallery">Gallery</a> · <a href="#npm">npm</a>
</p>

## Studio console

![Animated terminal-style overview of the 3D production stages](docs/pipeline.svg)

**[Interactive dashboard](docs/dashboard.html)** · [3D inspector](examples/Inspect.html)

Download the repository and open the HTML files locally to explore the workflow and inspect the model studies.

<table>
<tr>
<td width="50%"><h3>01 / Reference</h3><img src="examples/images/lotus.jpg" alt="Carved lotus roof"><br>Establish scale, proportions and reference views.</td>
<td width="50%"><h3>02 / Geometry</h3><img src="examples/images/tower.jpg" alt="Stepped carved tower"><br>Build editable forms with defined edges and depth.</td>
</tr>
<tr>
<td><h3>03 / Surface</h3><img src="examples/images/comparison.jpg" alt="Stone and elephant carving studies"><br>Refine stone, wear and material response.</td>
<td><h3>04 / Delivery</h3><img src="examples/images/inspect.jpg" alt="3D inspector with lighting and wireframe controls"><br>Inspect the model under different lighting conditions.</td>
</tr>
</table>

## Install

### Codex

Copy `SKILL.md`, `scripts/` and `agents/` into `.agents/skills/shilpikaar/` in your project. For personal use, place them in `~/.agents/skills/shilpikaar/`.

Start a Codex session and invoke `$shilpikaar` with your brief.

### Claude Code

Copy `SKILL.md`, `scripts/` and `agents/` into `.claude/skills/shilpikaar/` in your project. For personal use, use `~/.claude/skills/shilpikaar/`.

Start Claude Code and invoke `/shilpikaar`.

### npm installer

If the package is published to npm, replace `YOUR_SCOPE` with its published scope and run the appropriate command from your project directory.

```bash
npx --package @YOUR_SCOPE/shilpikaar shilpikaar install --agent codex --scope project
npx --package @YOUR_SCOPE/shilpikaar shilpikaar install --agent claude --scope project
```

Use `--scope user` for a personal installation. The installer preserves existing installations.

## Repository

```text
shilpikaar/
├── SKILL.md                 # Skill definition
├── agents/openai.yaml       # Codex display metadata
├── scripts/pipeline.py      # Build utilities
├── bin/install.mjs          # CLI installer
├── package.json             # Package manifest
├── docs/                    # Dashboard and flowchart
└── examples/
    ├── images/              # Render gallery
    ├── models/              # GLB studies
    └── Inspect.html         # Offline model viewer
```

<details>
<summary>Workflow overview</summary>

Shilpikaar supports reference analysis, geometry, materials, detail baking, export and validation. Projects can include a master model and lighter versions for interactive viewing.

</details>

## Gallery

<table>
<tr>
<td><img src="examples/images/kailasa.jpg" alt="Kailasa Temple from the cliff rim"><br>Kailasa Temple · Cliff rim</td>
<td><img src="examples/images/rome.jpg" alt="Colosseum exterior"><br>Colosseum · Exterior</td>
</tr>
<tr>
<td><img src="examples/images/flight.jpg" alt="Peacock flight over the temple"><br>Flight sequence</td>
<td><img src="examples/images/arena.jpg" alt="Colosseum arena interior"><br>Colosseum · Arena</td>
</tr>
</table>

[Inspect the tower and lotus studies](examples/Inspect.html) · [Tower GLB](examples/models/tower.glb) · [Lotus GLB](examples/models/lotus.glb)

The scenes are interpretive reconstructions. The standalone inspector requires a browser with WebGL 2 support.

## npm

The package includes the skill definition, build utilities and installer. Render galleries and model studies are available in the repository.

## First prompt

```text
$shilpikaar Build an editable 3D model from the references in photos/.
Match scale and silhouette first. Deliver a master GLB and a lightweight
interactive version. Document inferred features and validation results.
```

[Back to console](#studio-console)
