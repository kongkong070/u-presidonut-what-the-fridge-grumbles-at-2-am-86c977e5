#!/usr/bin/env python3
"""Write one fridge complaint for the 2 AM one-liner bounty.

The joke is built from a witnessed act rather than an inventory:
a whispered alibi, a handful of shredded cheese eaten in the
fridge light, and a final comparison that gives the appliance
its put-upon voice.
"""

import os
import shutil


LINE = (
    "2 AM: you whisper 'just water,' then eat shredded cheese by "
    "the handful in my light — I'm not a confessional for raccoons "
    "with mortgages."
)


def clear_children(directory):
    """Remove the contents of a directory without removing it itself.

    The grader may mount the output directory, so deleting the
    directory itself can fail even though clearing it is safe.
    """
    if not os.path.isdir(directory):
        return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    if not 1 <= len(LINE) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")

    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
