"""Copy the skills into a chosen project's agent discovery directories."""
import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = {"codex": ".agents", "claude": ".claude"}
NAMES = ("spine-motion", "spine-rig", "ae-spine-fx", "spine-delivery")


def install(project, selected, dry=False):
    root = Path(project).resolve(strict=True)
    work = []
    for agent in selected:
        base = root / TARGETS[agent] / "skills"
        if not base.resolve().is_relative_to(root):
            raise ValueError(f"Destination escapes project: {base}")
        for name in NAMES:
            source, dest = HERE / "skills" / name, base / name
            if not (source / "SKILL.md").is_file():
                raise ValueError(f"Missing skill: {name}")
            if dest.exists() or dest.is_symlink():
                raise FileExistsError(f"Existing skill, choose a clean target: {dest}")
            work.append((source, dest))
    for source, dest in work:
        if not dry:
            shutil.copytree(source, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    return [d for s, d in work]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--project", type=Path, required=True, help="Existing project directory")
    cli.add_argument("--agent", choices=["both", *TARGETS], default="both")
    cli.add_argument("--dry-run", action="store_true")
    args = cli.parse_args()
    try:
        for installed in install(args.project, TARGETS if args.agent == "both" else [args.agent],
                                 args.dry_run):
            print("Plan" if args.dry_run else "Installed", installed)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
