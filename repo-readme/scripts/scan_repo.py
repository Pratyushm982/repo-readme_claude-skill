#!/usr/bin/env python3
"""Print the facts about a repository that a README needs. Reads files only; runs nothing from the repo."""
import collections
import json
import re
import subprocess
import sys
from pathlib import Path

SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build", "target",
        ".pytest_cache", ".idea", ".vscode", ".next", ".claude"}
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
LANGS = {".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript",
         ".tsx": "TypeScript", ".java": "Java", ".kt": "Kotlin", ".c": "C", ".h": "C/C++",
         ".cpp": "C++", ".cs": "C#", ".go": "Go", ".rs": "Rust", ".rb": "Ruby", ".php": "PHP",
         ".swift": "Swift", ".ino": "Arduino", ".dart": "Dart", ".m": "MATLAB/Obj-C",
         ".ipynb": "Jupyter", ".html": "HTML", ".css": "CSS", ".sh": "Shell"}
MANIFESTS = {"requirements.txt", "pyproject.toml", "setup.py", "environment.yml", "package.json",
             "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "CMakeLists.txt", "Makefile",
             "platformio.ini", "pubspec.yaml", "Gemfile", "composer.json", "Dockerfile",
             "docker-compose.yml"}
ENTRY = {"main.py", "app.py", "__main__.py", "cli.py", "manage.py", "index.js", "server.js",
         "main.ts", "index.ts", "main.go", "main.rs", "Main.java", "main.cpp", "main.c", "index.html"}
BORROWED = re.compile(
    r"(adapted from|ported from|based on|started from|originally from|via the|open-source|third[- ]party|taken from|copied from|inspired by|courtesy of|"
    r"copyright \(c\)|arxiv|doi\.org|github\.com/[\w.-]+/[\w.-]+)", re.I)


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    except OSError:
        return ""
    return r.stdout.strip() if r.returncode == 0 else ""


def list_files(root):
    """Tracked plus unignored files in a git repo, so private ignored files stay out of the README."""
    out = git(root, "ls-files", "--cached", "--others", "--exclude-standard")
    if out:
        paths = [Path(p) for p in out.splitlines()]
    else:
        paths = [p.relative_to(root) for p in root.rglob("*") if p.is_file()]
    return sorted(p for p in paths if not SKIP & set(p.parts) and (root / p).is_file())


def read(path, limit=200_000):
    try:
        return path.read_text(encoding="utf-8", errors="replace")[:limit]
    except OSError:
        return ""


def license_name(text):
    for key, name in (("MIT License", "MIT"), ("Apache License", "Apache-2.0"),
                      ("GNU AFFERO", "AGPL-3.0"), ("GNU LESSER", "LGPL"),
                      ("GNU GENERAL PUBLIC", "GPL"), ("BSD", "BSD"), ("Mozilla Public", "MPL-2.0"),
                      ("Permission is hereby granted, free of charge", "MIT")):
        if key.lower() in text.lower():
            return name
    return "unrecognised - read the file"


def tree(files, depth=3, per_dir=12):
    nest = {}
    for f in files:
        node = nest
        for part in f.parts:
            node = node.setdefault(part, {})
    lines = []

    def walk(node, prefix, level):
        items = sorted(node.items(), key=lambda kv: (not kv[1], kv[0].lower()))
        for i, (name, kids) in enumerate(items[:per_dir]):
            last = i == len(items[:per_dir]) - 1 and len(items) <= per_dir
            lines.append(f"{prefix}{'└── ' if last else '├── '}{name}{'/' if kids else ''}")
            if kids and level < depth:
                walk(kids, prefix + ("    " if last else "│   "), level + 1)
        if len(items) > per_dir:
            lines.append(f"{prefix}└── ... {len(items) - per_dir} more")

    walk(nest, "", 1)
    return lines


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")
    files = list_files(root)
    remote = re.sub(r"//[^/@]+@", "//", git(root, "remote", "get-url", "origin"))
    if not re.match(r"(https?://|ssh://|git@)", remote):
        remote = ""  # a local-folder remote must never end up in a README
    langs = collections.Counter(LANGS[f.suffix.lower()] for f in files if f.suffix.lower() in LANGS)
    licenses = [f for f in files if len(f.parts) == 1 and f.name.upper().startswith(("LICENSE", "COPYING"))]

    hints = []
    for f in files:
        if f.name.lower().startswith("readme") or f.name.endswith(".lock"):
            continue
        if f not in licenses and f.suffix.lower() not in set(LANGS) | {".md", ".txt", ".xml", ".json", ".toml", ".yml"}:
            continue
        body = read(root / f)
        if f in licenses:  # skip the main license; keep appended third-party notices
            body = body.partition("-" * 20)[2]
        for n, line in enumerate(body.splitlines(), 1):
            if BORROWED.search(line) and "git clone" not in line:
                hints.append(f"{f.as_posix()}:{n}: {line.strip()[:140]}")
                break

    report = {
        "folder": root.name,
        "remote": remote or None,
        "readme": next((f.as_posix() for f in files if len(f.parts) == 1 and f.stem.lower() == "readme"), None),
        "license": {"file": licenses[0].as_posix(), "type": license_name(read(root / licenses[0]))} if licenses else None,
        "languages": dict(langs.most_common()),
        "manifests": [f.as_posix() for f in files if f.name in MANIFESTS],
        "entry_points": [f.as_posix() for f in files if f.name in ENTRY][:15],
        "docs": [f.as_posix() for f in files if f.suffix.lower() in {".md", ".pdf", ".rst"}
                 and f.stem.lower() != "readme" and not f.name.upper().startswith("LICENSE")][:25],
        "images": [f"{f.as_posix()} ({(root / f).stat().st_size // 1024} KB)"
                   for f in files if f.suffix.lower() in IMAGES][:40],
        "possible_borrowed_work": hints[:25],
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\nTree ({len(files)} files):\n{root.name}/")
    print("\n".join(tree(files)))


if __name__ == "__main__":
    main()
