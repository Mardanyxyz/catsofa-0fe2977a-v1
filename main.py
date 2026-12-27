"""Write the one image: the cat who definitely didn't touch the sofa.

The gag is evidence versus expression. The orange cat sits primly beside
the teal sofa with huge innocent eyes and paws neatly together, but a
beard of white stuffing clings to its chin, one loose thread runs from
its paw to the shredded armrest, and the cushion carries claw tears,
fur, a toppled cushion and stuffing scattered like snow.

The picture was rendered at build time and committed as cat.png
(896x896, under the 1 MiB gate). This program is stdlib-only and simply
copies that PNG to the output directory, so grading needs no imaging
library.
"""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")
MAX_BYTES = 1_048_576


def output_path():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.png")


def check_gate(path):
    """Fail loudly rather than write an image the gate would reject."""
    with open(path, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("cat.png is not a PNG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"cat.png is {size} bytes, over the 1 MiB gate")


def main():
    check_gate(SOURCE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    shutil.copyfile(SOURCE, path)
    # The copy, not just the source, must satisfy the gate.
    check_gate(path)
    if os.path.getsize(path) != os.path.getsize(SOURCE):
        raise ValueError("entry.png copy differs in size from cat.png")


if __name__ == "__main__":
    main()
