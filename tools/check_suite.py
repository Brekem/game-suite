#!/usr/bin/env python3
"""Check that the suite fits together: python tools/check_suite.py [root]

Every skill is placed in one group of the `suite` skill and in both READMEs, everything named in the suite and its routes
exists, and the reviewers in text match the agents. Also runs validate_plugin.py. Exit code 1 on any error.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_plugin import validate


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check(root):
    errors = list(validate(root))
    skills = {d for d in os.listdir(os.path.join(root, "skills")) if os.path.isdir(os.path.join(root, "skills", d))}
    agents = {f[:-3] for f in os.listdir(os.path.join(root, "agents")) if f.endswith(".md")}
    suite = read(os.path.join(root, "skills/suite/SKILL.md"))
    routes = read(os.path.join(root, "skills/suite/references/routes.md"))
    reviewers = read(os.path.join(root, "skills/suite/references/reviewers.md"))
    groups = re.findall(r"^\| \*\*(?:Judgment|Quality|Care)\*\* \|.*$", suite, re.M)
    placed = [name for line in groups for name in re.findall(r"`([a-z-]+)`", line)]
    for name in sorted(skills - {"suite"}):
        if placed.count(name) != 1:
            errors.append(f"suite: '{name}' is in {placed.count(name)} groups, must be in 1")
    for label, text in (("suite", suite), ("routes", routes)):
        for name in sorted(set(re.findall(r"`([a-z]+(?:-[a-z]+)*)`", text)) - skills - agents):
            errors.append(f"{label}: '{name}' is not a skill or a reviewer")
    for name in ("README.md", "README.es.md"):
        text = read(os.path.join(root, name))
        errors += [f"{name}: '{s}' is not listed" for s in sorted(skills) if f"`{s}`" not in text]
    for name in sorted(agents):
        if f"## `{name}`" not in reviewers:
            errors.append(f"reviewers.md: '{name}' is missing")
    return errors, len(skills)


if __name__ == "__main__":
    found, total = check(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    for line in found:
        print("error:", line)
    print(f"{len(found)} error(s), {total} skills")
    sys.exit(1 if found else 0)
