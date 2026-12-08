#!/usr/bin/env python3
"""Copy the one-line houseplant review (text.txt) to the output directory.

Entry for the make.fun bounty "Your Houseplant's One-Line Review of You":
the program writes exactly one line of text to /output/entry.txt.
"""
import os
import shutil
import sys


def resolve_output_dir():
    """Resolve the output directory.

    Priority: MAKEFUN_OUTPUT_DIR env var, then /output if it exists,
    then the script's own directory as a last resort.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "text.txt")
    if not os.path.isfile(src):
        print("text.txt not found next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("text.txt is empty, refusing to write an empty entry", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    try:
        shutil.copyfile(src, dst)
    except shutil.SameFileError:
        # Source and destination are the same file; the entry is already in place.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
