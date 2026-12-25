# Spine Motion Workflows

Four portable Agent Skills for Claude Code and Codex. Author animation by beats, preserve the rig, integrate AE effects and ship an editable project. The examples are synthetic. No proprietary runtime, artwork or external service is bundled.

## Install into a project

From the repository root use Python 3.10+ and an existing project folder.

```sh
python install.py --project "../MyGame" --dry-run
python install.py --project "../MyGame" --agent both
```

Choose `codex` for `.agents/skills`, `claude` for `.claude/skills` or `both`. Existing skill directories are protected. To install one skill, copy its complete directory under the chosen discovery root. Reopen the project in a fresh session. The same four source folders support both hosts. Check [Codex](https://developers.openai.com/codex/skills/) and [Claude Code](https://code.claude.com/docs/en/skills) for host conventions.

| Select | Example |
|---|---|
| `$spine-motion` | Inspect a two-beat ascent. Preserve the leveling beat and explain which key can be removed from the single-beat version. |
| `/spine-rig` | Plan a safe off-center trim and identify poses that can break registration. |
| `$ae-spine-fx` | Direct thick syrup with staggered releases, a rigid center and seamless joins. |
| `/spine-delivery` | Check every loose image and package the matching 4.2 project in a new ZIP. |

Replace the prefix with the one for your host. Use the [graph lab](../examples/graph.html) offline or run these examples from the checkout.

```sh
python skills/spine-motion/scripts/review_keys.py examples/flight.json --clip shared_turn
python skills/spine-delivery/scripts/texture_plan.py examples/coverage.json
python -m unittest discover -s tests -v
```

The first utility reports candidates for human judgment. The second estimates sizes from supplied projection measurements. The [audit script](../skills/spine-delivery/scripts/audit.py) reads Spine 4.2 JSON with nonessential data and loose PNGs. Use `--project Demo.spine --zip Demo.zip` after supplying the JSON and image directory to explicitly package a matching native project. It checks references, PNG headers and archive integrity. It cannot verify the contents of a native binary. Reopen it in Spine. Use the [agent exercises](evaluation.md) to verify behavior.

Read the relevant skill for a procedure and its failure cases. Existing projects, licensed tools, controller access, render configuration and actual playback testing remain the operator's responsibility. No installation step sends your files to a service.
