#!/usr/bin/env python3
"""Check a repository README: broken links and images, nav anchors, leftovers, private details.

    python check_readme.py <repo-path> [--custom]

--custom skips the default-layout section checks. Exit code 1 means there are errors.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REQUIRED = ["Summary", "Key Features", "How To Use", "Project Structure"]


def slug(heading):
    s = re.sub(r"<[^>]+>|`", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", s).replace(" ", "-")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if a != "--custom"]
    custom = "--custom" in sys.argv
    root = Path(args[0] if args else ".").resolve()
    readme = root / "README.md"
    if not readme.is_file():
        sys.exit(f"No README.md in {root}")
    text = readme.read_text(encoding="utf-8", errors="replace")
    prose = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.S)
    errors, warnings = [], []

    headings = re.findall(r"^#{1,6}\s+(.+)$", prose, re.M)
    anchors = {slug(h) for h in headings}

    targets = re.findall(r"\]\(([^)\s]+)", prose) + re.findall(r'(?:src|href)="([^"]*)"', prose)
    for t in targets:
        if not t:
            errors.append("empty link or image source")
        elif t.startswith("#"):
            if t[1:] not in anchors:
                errors.append(f"nav/anchor link has no matching heading: {t}")
        elif not re.match(r"[a-z][a-z0-9+.-]*:", t, re.I):
            path = unquote(t.split("#")[0].split("?")[0])
            if path and not (root / path.lstrip("/")).exists():
                errors.append(f"missing file: {path}")

    for m in sorted(set(re.findall(r"\{\{[^}]*\}\}", text))):
        errors.append(f"unfilled placeholder: {m}")
    for label, pattern in (("local path", r"[A-Za-z]:\\Users\\\S+|/(?:Users|home)/[a-z][\w.-]+/\S*"),
                           ("email address", r"\b[\w.+-]+@(?!example\.)[\w-]+\.(?:com|org|net|edu|in|io)\b"),
                           ("possible secret", r"\b(?:sk-[A-Za-z0-9_-]{20,}|ghp_\w{20,}|AKIA[0-9A-Z]{16})\b")):
        for m in re.findall(pattern, text):
            if not m.startswith("git@"):
                errors.append(f"{label}: {m}")

    if re.search(r"badge\.svg|badge/(?:tests?|build|ci)\b|travis-ci", text, re.I):
        warnings.append("test/build badge found; this layout leaves them out")
    image = r"<img(?![^>]*img\.shields\.io)|!\[[^\]]*\]\((?!https://img\.shields\.io)"
    title = re.search(r"<h1|^#\s", prose, re.M)
    if title:
        top = prose[:prose.find("</h1>") if title.group().startswith("<h1") else title.start()]
        if re.search(image, top):
            errors.append("image above the title; the README must start with the title")
    if not custom and len(re.findall(image, prose)) > 2:
        errors.append("more than two images")
    if not any(root.glob("LICENSE*")) and not any(root.glob("COPYING*")):
        (warnings if custom else errors).append("no LICENSE file")
    if not custom:
        names = [h.strip().lower() for h in headings]
        for section in REQUIRED:
            if section.lower() not in names:
                errors.append(f"missing section: {section}")
        if "license" not in names:
            errors.append("missing section: License")
        if "contributing" in names:
            warnings.append("Contributing section: keep only if the user asked for it")
    lines = len(text.splitlines())
    if lines > 260:
        warnings.append(f"long README ({lines} lines); move detail into docs/")

    for e in errors:
        print("ERROR  ", e)
    for w in warnings:
        print("WARNING", w)
    print(f"{lines} lines, {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
