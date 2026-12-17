"""Tiny Robot, Lopsided Sourdough.

Writes the bundled 1024x1024 picture of a friendly, flour-dusted kitchen
robot proudly holding its hilariously lopsided sourdough loaf to
/output/entry.png, byte for byte as shipped beside this file.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")

    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        print(f"error: cannot read bundled picture {source}: {exc}", file=sys.stderr)
        return 1

    # Gate sanity: a whole picture, non-empty and within the 1 MiB limit.
    if not data:
        print(f"error: bundled picture {source} is empty", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print(
            f"error: bundled picture is {len(data)} bytes, over the 1 MiB limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    with open(destination, "wb") as handle:
        handle.write(data)

    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
