#!/usr/bin/env python3
"""news-image-20261204 entry program (Python 3.13, standard library only).

Copies the front-page image shipped in this repository to the output
path the grader expects, and verifies its integrity first.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = (
    "f419ebd1920c3cee8ca25bbf41aeb92513d39f47f424b2c2c6d72f9bf373c86e"
)


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    if sha256_of(source) != EXPECTED_SHA256:
        print("entry.png failed its SHA-256 check", file=sys.stderr)
        return 1

    # The gate allows at most 1 MiB; refuse to ship anything larger.
    if os.path.getsize(source) > 1048576:
        print("entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    if sha256_of(target) != EXPECTED_SHA256:
        print("copied entry.png failed its SHA-256 check", file=sys.stderr)
        return 1

    print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
