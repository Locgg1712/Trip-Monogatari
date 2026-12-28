"""Bounded, read-only discovery of optional SKILL.md metadata. Never import external code."""
from collections import defaultdict
import json
import os
from pathlib import Path
import re

HERE = Path(__file__).resolve().parents[1]
LIB = json.loads((HERE / "references/integrations.json").read_text(encoding="utf-8"))
BY_NAME = defaultdict(list)
for key, spec in LIB.items():
    for name in spec["skills"]:
        BY_NAME[name].append(key)

# Only to disambiguate flattened installs. A description match does not verify authorship.
HINTS = {
    "blockbench-modeling": ("create and edit 3d models in blockbench using mcp tools",
                             "shape or refine blockbench geometry from references"),
    "blockbench-animation": ("create and manage animations in blockbench using mcp tools",
                              "stage or revise blockbench character and mechanism motion"),
    "blockbench-texturing": ("create and paint textures in blockbench using mcp tools",
                               "paint or repair blockbench textures, pixel art"),
}
SKILL_DIRS = (".agents/.rpg-skills", ".rpg-skills", ".agents/skills", ".codex/skills", ".claude/skills",
              ".github/skills", "skills")
SKIP = {"node_modules", "dist", "build", "vendor", "__pycache__", "venv", "target"}
MAX_DIRS = 4096


def metadata(path):
    with path.open("rb") as f:
        header = f.read(16384).decode("utf-8-sig", errors="replace").replace("\r\n", "\n")
    if not header.startswith("---\n") or "\n---\n" not in header + "\n":
        return "", ""
    header = (header + "\n").split("\n---\n", 1)[0]
    name = re.search(r"""(?m)^name:\s*['"]?([a-z0-9-]+)['"]?[ \t]*$""", header)
    desc = re.search(r"(?m)^description:[ \t]*(.*)$", header)
    return (name[1] if name else ""), (desc[1].strip(" \"'") if desc else "")


def identify(name, location, description):
    choices = BY_NAME.get(name, [])
    if not choices:
        return None
    parts = location.lower().replace("\\", "/").split("/")
    repos = [k for k in choices if any(p in (LIB[k]["repo"].split("/")[1].lower(),
                 LIB[k]["repo"].split("/")[1].lower()+"-main",
                 LIB[k]["repo"].split("/")[1].lower()+"-master") for p in parts[-6:])]
    if len(choices) == 1:
        return choices[0], "name"
    hints = [k for k, prefix in zip(("jason", "midday"), HINTS[name])
             if description.lower().startswith(prefix)]
    matches = set(repos+hints)
    if len(matches) != 1:
        return None, "unresolved_source"
    return matches.pop(), "repo_path" if repos else "description_hint"


def roots_for(project, extra=(), local_only=False, confined=False):
    # A dedicated MCP server must never scan home, sibling installs, or arbitrary client paths.
    if not confined:
        yield from (Path(x).expanduser() for x in extra)
    for sub in SKILL_DIRS:
        yield project/sub
    if local_only or confined:
        return
    if HERE.parent.name in ("skills", ".rpg-skills"):
        yield HERE.parent
    if os.environ.get("CODEX_HOME"):
        yield Path(os.environ["CODEX_HOME"]).expanduser()/"skills"
    for sub in SKILL_DIRS[:-1]:
        yield Path.home()/sub


def discover(project, extra=(), local_only=False, catalog=(), confined=False):
    project = Path(project).resolve(strict=True)
    if not project.is_dir() or project == Path(project.anchor):
        raise ValueError("Use a project directory, not the filesystem root")
    chosen, issues, visited, mounts = {}, [], set(), []
    mains = defaultdict(set)

    def register(name, location, desc):
        if name in ("minecraft-rpg-3d-modeling", "mc-classpack-recreation"):
            mains[name].add(location)
        result = identify(name, location, desc)
        if not result:
            return
        group, how = result
        if not group:
            issues.append(dict(reason=how, name=name, skipped=location))
            return
        key = group+":"+name
        if key in chosen:
            if location != chosen[key]["source"]:
                issues.append(dict(reason="duplicate", key=key, kept=chosen[key]["source"], skipped=location))
            return
        chosen[key] = {"source":location, "match":how}

    def walk(folder, depth):
        try:
            if folder.is_symlink() or not folder.is_dir():
                return
            real = folder.resolve()
            if real in visited or (confined and not real.is_relative_to(project)):
                return
            if len(visited) >= MAX_DIRS:
                raise ValueError("Too many skill folders. Narrow the selected library.")
            visited.add(real)
            file = real/"SKILL.md"
            if file.is_file() and not file.is_symlink() and file.resolve().parent == real:
                name, desc = metadata(file)
                if name:
                    register(name, str(file), desc)
                elif real.name in BY_NAME:
                    issues.append(dict(reason="invalid_header", skipped=str(file)))
            if depth:
                for p in sorted(real.iterdir(), key=lambda v:v.name):
                    if not p.name.startswith(".") and p.name not in SKIP and p.is_dir():
                        walk(p, depth-1)
        except (OSError, RuntimeError):
            issues.append(dict(reason="unreadable", skipped=str(folder)))

    for root in roots_for(project, extra, local_only, confined):
        if confined and any(p.is_symlink() for p in (root,root.parent)):
            continue
        if root.is_dir() and not root.is_symlink():
            mounts.append(str(root))
            walk(root, 4)
    if isinstance(catalog, dict):
        catalog = catalog.get("skills", [])
    if not isinstance(catalog, list | tuple):
        raise ValueError("Expected a skills array")
    for sk in catalog:
        if not isinstance(sk,dict) or not isinstance(sk.get("name"),str):
            raise ValueError("Expected skill name and package or main_resource")
        loc = sk.get("main_resource") or sk.get("package") or sk.get("path")
        if isinstance(loc,str) and loc:
            register(sk["name"],loc,str(sk.get("description","")))
        elif sk["name"] in BY_NAME:
            issues.append(dict(reason="missing_locator", name=sk["name"]))
    for name, paths in mains.items():
        if len(paths)>1:
            issues.append(dict(reason="multiple_main_versions", name=name, sources=sorted(paths)))
    for name in HINTS:
        ids = [g+":"+name for g in BY_NAME[name] if g+":"+name in chosen]
        if len(ids)>1:
            issues.append(dict(reason="same_name_use_qualified_id", name=name, keys=ids))
    if all("art:mc-blockbench-art-"+lang in chosen for lang in ("en","cn")):
        issues.append(dict(reason="language_variants", preferred="art:mc-blockbench-art-en"))
    groups = {}
    for k, v in LIB.items():
        count = sum(1 for key in chosen if key.startswith(k+":"))
        groups[k] = dict(repo=v["repo"], found=count, known=len(v["skills"]))
    return dict(roots=mounts, providers=groups, found=sum(bool(g["found"]) for g in groups.values()),
                sources=chosen, conflicts=issues)
