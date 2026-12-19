#!/usr/bin/env python3
"""Check that no word of the manuscript changed between two Git versions.

Usage (inside the thesis repo, e.g. the server's trusted clone):
    python3 SYSTEM/tools/verificar_manuscrito.py main proposal/issue-N-claude

Reads `Manuscrito/` at both versions and compares the words, in order,
ignoring only what the card system is allowed to change:
  - chapter title lines (`# ...`), which move to Manuscrito/ORDEN.md;
  - numbers at the start of headings (`## 2.6. Title` -> `## Title`);
  - paragraph markers (` ^k3f9q2`).
If Manuscrito/ORDEN.md exists, files are read in its order ([[name]] links);
otherwise the whole-chapter files are read (introduccion first, then by name).
Prints OK, or the first place where the words differ. Changes nothing.
"""
import re
import subprocess
import sys

FOLDER = "Manuscrito"


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{result.stderr.strip()}")
    return result.stdout


def files_at(ref):
    names = git("ls-tree", "--name-only", f"{ref}:{FOLDER}").splitlines()
    return [n for n in names if n.endswith(".md")]


def show(ref, name):
    return git("show", f"{ref}:{FOLDER}/{name}")


def ordered_files(ref):
    names = files_at(ref)
    if "ORDEN.md" in names:
        order = re.findall(r"\[\[([^\]|#]+)", show(ref, "ORDEN.md"))
        listed = [n if n.endswith(".md") else n + ".md" for n in order]
        others = sorted(set(names) - set(listed) - {"ORDEN.md", "README.md"})
        missing = [n for n in listed if n not in names]
        repeated = sorted({n for n in listed if listed.count(n) > 1})
        problems = []
        if others:
            problems.append("files not listed in ORDEN.md: " + ", ".join(others))
        if missing:
            problems.append("listed in ORDEN.md but missing: " + ", ".join(missing))
        if repeated:
            problems.append("listed twice in ORDEN.md: " + ", ".join(repeated))
        return listed, problems
    names = [n for n in names if n != "README.md"]
    names.sort(key=lambda n: (0 if "introduccion" in n else 1, n))
    return names, []


HEADING_NUMBER = re.compile(r"^(#{2,6}\s+)\d+(?:\.\d+)*\.?\s+")
MARKER = re.compile(r"\s\^[A-Za-z0-9-]+\s*$")


def words(ref):
    names, problems = ordered_files(ref)
    tokens = []
    for name in names:
        if name.endswith(".md") and name in files_at(ref):
            for line in show(ref, name).splitlines():
                if line.startswith("# "):
                    continue
                line = HEADING_NUMBER.sub(r"\1", line)
                line = MARKER.sub("", line)
                tokens.extend((w, name) for w in line.split())
    return tokens, problems


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old_ref, new_ref = sys.argv[1], sys.argv[2]
    old, old_problems = words(old_ref)
    new, new_problems = words(new_ref)
    for p in new_problems:
        print(f"PROBLEM ({new_ref}): {p}")
    for i, (a, b) in enumerate(zip(old, new)):
        if a[0] != b[0]:
            context_old = " ".join(w for w, _ in old[max(0, i - 8): i + 8])
            context_new = " ".join(w for w, _ in new[max(0, i - 8): i + 8])
            print(f"DIFFERENT at word {i + 1}:")
            print(f"  {old_ref} ({a[1]}): ... {context_old} ...")
            print(f"  {new_ref} ({b[1]}): ... {context_new} ...")
            sys.exit(1)
    if len(old) != len(new):
        print(f"DIFFERENT length: {len(old)} words in {old_ref}, "
              f"{len(new)} in {new_ref}.")
        sys.exit(1)
    if new_problems:
        sys.exit(1)
    print(f"OK: same {len(new)} words, in the same order.")


if __name__ == "__main__":
    main()
