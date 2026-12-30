#!/usr/bin/env python3
"""Build the standalone, uploadable mystery-animation .skill archive."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PLUGIN_ROOT.parent
OUTPUT = REPO_ROOT / "mystery-animation-v2.2.skill"
BUNDLE = "mystery-animation"


def add_tree(archive, source, destination):
    for path in sorted(source.rglob("*")):
        if (
            not path.is_file()
            or "__pycache__" in path.parts
            or path.name == "package_skill.py"
            or path.suffix in {".pyc", ".pyo"}
        ):
            continue
        archive.write(path, f"{BUNDLE}/{destination}/{path.relative_to(source).as_posix()}")


def standalone_skill():
    text = (PLUGIN_ROOT / "skills/mystery-animation/SKILL.md").read_text()
    for source, target in (
        ("../../ANIMATION.md", "ANIMATION.md"),
        ("../../CAMERA.md", "CAMERA.md"),
        ("../../STYLE.md", "STYLE.md"),
        ("../../assets/", "assets/"),
        ("../../scripts/", "scripts/"),
        ("../../examples/", "examples/"),
        (
            "Resolve `<plugin-root>` as the directory containing `.claude-plugin/`; it is two levels above this `SKILL.md`.",
            "Resolve `<plugin-root>` as the `mystery-animation/` directory containing this `SKILL.md`.",
        ),
    ):
        text = text.replace(source, target)
    return text


def main():
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr(f"{BUNDLE}/SKILL.md", standalone_skill())
        for name in ("ANIMATION.md", "CAMERA.md", "STYLE.md"):
            archive.write(PLUGIN_ROOT / name, f"{BUNDLE}/{name}")
        add_tree(archive, PLUGIN_ROOT / "assets", "assets")
        add_tree(archive, PLUGIN_ROOT / "scripts", "scripts")
        add_tree(archive, PLUGIN_ROOT / "examples", "examples")
    print(OUTPUT)


if __name__ == "__main__":
    main()
