<p align="center">
  <img src="examples/images/frontispiece.png" alt="Shilpikaar drafting study in gold on deep teal" width="100%">
</p>

<h1 align="center">Shilpikaar</h1>
<p align="center"><b>Reference-led 3D modeling · Sculptural detail · Reusable delivery</b></p>
<p align="center">
  <a href="#studio-console">Console</a> · <a href="#install">Install</a> · <a href="#repository">Files</a> · <a href="#gallery">Gallery</a> · <a href="#publish-to-npm">npm</a>
</p>

## Studio console

![Animated DOS-style build monitor showing references, geometry, materials, baking, export and review](docs/pipeline.svg)

**[Open the interactive dashboard](docs/dashboard.html)** · [Open the 3D inspector](examples/Inspect.html)

Download the repository ZIP and open `docs/dashboard.html` locally with the folder intact. GitHub displays HTML source when clicked. The console lets you pause the flowchart, inspect stages, expand the file tree and copy installation commands. GitHub displays the animated SVG preview. The HTML dashboard runs in your browser.

<table>
<tr>
<td width="50%"><h3>01 / Reference</h3><img src="examples/images/lotus.jpg" alt="Carved lotus roof"><br>Photographs, plans and meshes guide the shape.</td>
<td width="50%"><h3>02 / Geometry</h3><img src="examples/images/tower.jpg" alt="Stepped carved tower"><br>Editable parts carry silhouettes and deep detail.</td>
</tr>
<tr>
<td><h3>03 / Surface</h3><img src="examples/images/comparison.jpg" alt="Stone and elephant rendering comparison"><br>Materials, wear and lighting reveal the carving.</td>
<td><h3>04 / Delivery</h3><img src="examples/images/inspect.jpg" alt="Interactive model inspector"><br>Inspect GLB studies with orbit, light and wireframe.</td>
</tr>
</table>

## Install

### Codex

Copy the skill into your project. From the downloaded repository root, with the target project path substituted below

```bash
mkdir -p /path/to/project/.agents/skills/shilpikaar
cp SKILL.md /path/to/project/.agents/skills/shilpikaar/
cp -R scripts agents /path/to/project/.agents/skills/shilpikaar/
```

For personal use, put the same folder under `~/.agents/skills/`. Start a new Codex session and ask for `$shilpikaar`.

### Claude Code

```bash
mkdir -p /path/to/project/.claude/skills/shilpikaar
cp SKILL.md /path/to/project/.claude/skills/shilpikaar/
cp -R scripts agents /path/to/project/.claude/skills/shilpikaar/
```

For personal use, use `~/.claude/skills/shilpikaar/`. Start Claude Code and try `/shilpikaar`.

### npm installer

After publishing the package, run from your target project. Replace `@upsydedown` with your npm scope if it differs.

```bash
npx --package @upsydedown/shilpikaar shilpikaar install --agent codex --scope project
npx --package @upsydedown/shilpikaar shilpikaar install --agent claude --scope project
```

Use `--scope user` for your home directory. The installer stops if the destination already exists. Back up an existing skill before replacing it. The npm package includes the skill and scripts. Gallery assets remain in GitHub.

## Repository

```text
shilpikaar/
├── SKILL.md                 # Agent instructions
├── agents/openai.yaml       # Codex display metadata
├── scripts/pipeline.py      # Photo checks, build and packaging
├── bin/install.mjs          # Codex and Claude installer
├── package.json             # npm package metadata
├── docs/
│   ├── dashboard.html       # Interactive console
│   └── pipeline.svg         # Animated flowchart
└── examples/
    ├── images/             # Render gallery
    ├── models/             # Tower and lotus GLBs
    └── Inspect.html        # Offline 3D viewer
```

<details>
<summary>Run the pipeline manually</summary>

With Python 3.11+, install OpenCV for photo analysis in your project environment. Set `SKILL_DIR` to the installed skill folder.

```bash
python3 -m pip install opencv-python-headless
python3 "$SKILL_DIR/scripts/pipeline.py" photos
```

Place images in `photos/` in the working directory. The agent creates subject-specific generators and `pipeline.json`. See [SKILL.md](SKILL.md) for the six build stages and the `build` and `pack` commands. Optimization benchmarks lossless compression and retains verified choices in a shared memory file.
</details>

## Gallery

<table>
<tr>
<td><img src="examples/images/kailasa.jpg" alt="Kailasa temple cliff view"><br>Kailasa Temple · Cliff rim</td>
<td><img src="examples/images/rome.jpg" alt="Colosseum exterior"><br>Colosseum · Exterior</td>
</tr>
<tr>
<td><img src="examples/images/flight.jpg" alt="Peacock flight over temple"><br>Flight sequence</td>
<td><img src="examples/images/arena.jpg" alt="Arena interior"><br>Colosseum · Arena</td>
</tr>
</table>

[Inspect tower and lotus in 3D](examples/Inspect.html) · [Tower GLB](examples/models/tower.glb) · [Lotus GLB](examples/models/lotus.glb)

The reconstructions are interpretive. The standalone viewer embeds the two study meshes and requires WebGL 2. Full-scene shaders are shown in the renders.

## Publish to npm

The package name in [package.json](package.json) is `@upsydedown/shilpikaar`. Confirm the scope belongs to your npm account. Change it if needed. The repository URL identifies this GitHub repository. Your other npm package can stay linked to its existing repository.

```bash
npm login
npm whoami
npm pack --dry-run
npm publish --access public
```

Use npm's authentication prompts. Review the dry-run file list before publishing. For later releases, increment the version in `package.json` and publish again. Publishing makes the package public. Keep credentials out of Git.

### Connect GitHub Actions

1. Publish the first version manually using the commands above, or use npm's supported initial package setup.
2. On npm, open this package's **Settings → Trusted publishing**. Add GitHub Actions with owner `upsydedown`, repository `shilpikaar` and workflow filename `publish.yml`. Match any environment setting you configure.
3. Commit `.github/workflows/publish.yml` and `package-lock.json`. Bump the version in `package.json` and lockfile, push, then publish a GitHub release for that commit.

The included workflow uses OIDC with `id-token: write`. The npm repository field and trusted publisher configuration serve different purposes. Your other package can retain its existing connection. See [npm trusted publishing](https://docs.npmjs.com/trusted-publishers/).

## First prompt

```text
$shilpikaar Build an editable 3D model from photos/.
Match scale and silhouette first. Inspect close details, create a mobile GLB,
and report inferred features and validation results.
```

The skill coordinates project-specific modeling. Photo matching alone cannot reconstruct unseen surfaces. The improvement loop runs during builds and preserves benchmark decisions between runs.

[Back to console](#studio-console)
