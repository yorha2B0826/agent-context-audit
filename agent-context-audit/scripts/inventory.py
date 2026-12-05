#!/usr/bin/env python3
"""List candidate instruction files and their working-tree sizes."""

import argparse
import json
import os
import stat
import subprocess
from pathlib import Path, PurePosixPath


INSTRUCTION_NAMES = {
    ".cursorrules",
    "agents.md",
    "agents.override.md",
    "claude.md",
    "claude.local.md",
    "copilot-instructions.md",
    "gemini.md",
    "skill.md",
}
DOC_TOPICS = {
    "adr",
    "architecture",
    "coding-standards",
    "contributing",
    "design",
    "engineering",
    "guidelines",
    "rfc",
    "spec",
    "specification",
    "style-guide",
}
DOC_DIRECTORIES = {"adr", "adrs", "architecture", "rfc", "rfcs", "spec", "specs"}
TEXT_SUFFIXES = {".md", ".mdc", ".mdx", ".txt", ".yaml", ".yml"}
INSTRUCTION_SUFFIXES = (
    ".agent.md",
    ".chatmode.md",
    ".instructions.md",
    ".prompt.md",
)


def git(directory, *args):
    return subprocess.run(
        ["git", "-C", directory, *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def is_candidate(path, skill_directories):
    name = path.name.lower()
    suffix = path.suffix.lower()
    directories = [part.lower() for part in path.parts[:-1]]
    if name in INSTRUCTION_NAMES or name.endswith(INSTRUCTION_SUFFIXES):
        return True
    if suffix in TEXT_SUFFIXES and (
        any(parent in skill_directories for parent in path.parents)
        or any(
            (tool, group) in {(".cursor", "rules"), (".claude", "rules")}
            for tool, group in zip(directories, directories[1:])
        )
    ):
        return True
    if suffix in {".md", ".mdx"}:
        stem = path.stem.lower().replace("_", "-")
        return bool(DOC_DIRECTORIES.intersection(directories)) or any(
            stem == topic or stem.startswith((topic + "-", topic + "."))
            for topic in DOC_TOPICS
        )
    return False


def regular_file_size(root, path):
    current = root
    try:
        for part in path.parts[:-1]:
            current /= part
            if not stat.S_ISDIR(current.lstat().st_mode):
                return None
        metadata = (current / path.name).lstat()
    except (FileNotFoundError, NotADirectoryError):
        return None
    if stat.S_ISREG(metadata.st_mode):
        return metadata.st_size
    return None


def inventory(directory):
    root = Path(os.fsdecode(git(directory, "rev-parse", "--show-toplevel")[:-1]))
    entries = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    paths = {PurePosixPath(os.fsdecode(entry)) for entry in entries.split(b"\0") if entry}
    skill_directories = {
        path.parent
        for path in paths
        if path.name.lower() == "skill.md"
        and regular_file_size(root, path) is not None
    }
    results = []
    for path in sorted(paths, key=lambda item: item.as_posix()):
        if is_candidate(path, skill_directories):
            size = regular_file_size(root, path)
            if size is not None:
                results.append({"path": path.as_posix(), "bytes": size})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", help="path inside a Git worktree")
    args = parser.parse_args()
    try:
        results = inventory(args.repo)
    except subprocess.CalledProcessError as error:
        parser.error(os.fsdecode(error.stderr).strip())
    except OSError as error:
        parser.error(str(error))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
