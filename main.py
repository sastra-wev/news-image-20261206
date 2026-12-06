#!/usr/bin/env python3
"""Entry point for the news-image-20261206 make.fun entry.

The artwork (entry.png, a one-page broadsheet summing up the world
news of Sunday 6 December 2026) is finished ahead of time and stored
beside this file. The grading container has no network and mounts the
repository read-only, so this program's whole job is to deliver that
picture, byte for byte, into the writable output directory.
"""

import os
import sys

PICTURE_NAME = "entry.png"
FALLBACK_OUTPUT = "/output"
CHUNK = 65536


def picture_path():
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, PICTURE_NAME)


def destination_folder():
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return os.path.abspath(from_env)
    return FALLBACK_OUTPUT


def deliver(source, target):
    """Copy source to target in chunks and confirm the byte count."""
    expected = os.path.getsize(source)
    written = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            written += len(block)
    if written != expected:
        raise IOError(
            "short copy: wrote %d of %d bytes" % (written, expected)
        )
    return written


def main():
    folder = destination_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, PICTURE_NAME)
    total = deliver(picture_path(), target)
    print("delivered", target, "(%d bytes)" % total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
