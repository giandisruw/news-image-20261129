"""Entrypoint for the make.fun news-image-20261129 bounty.

The front page itself is rendered ahead of time by build_image.py and
shipped here as entry.png. This entrypoint only validates that bundled
image and copies it to the output directory, so the graded run needs
no third-party library, no network access, no clock and no randomness:
two runs write byte-identical output.

Checks, in order:
  1. entry.png exists next to this file.
  2. It starts with the PNG magic bytes.
  3. The copy in the output directory is at most 1 MiB (1048576 bytes).

If any check fails the run exits non-zero and says exactly which
check failed, instead of copying a bad file. On success it prints
the destination path, the byte count and the sha256 digest.
"""

import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB


def output_dir():
    """Output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def die(check, detail):
    """Report the failed check on stderr and exit with status 1."""
    print("error: check failed [%s]: %s" % (check, detail), file=sys.stderr)
    return 1


def sha256_of(path):
    """Hex sha256 digest of a file, read in one go (it is <= 1 MiB)."""
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bundled = os.path.join(here, "entry.png")

    # Check 1: the bundled image is present.
    if not os.path.isfile(bundled):
        return die("entry.png exists",
                   "no entry.png next to main.py at %s" % bundled)

    # Check 2: the first eight bytes are the PNG signature.
    with open(bundled, "rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        return die("entry.png is a PNG",
                   "first bytes %r do not match the PNG magic %r"
                   % (head, PNG_MAGIC))

    # Copy into the output directory.
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.png")
    shutil.copyfile(bundled, target)

    # Check 3: the delivered copy is within the 1 MiB limit.
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        os.remove(target)
        return die("entry.png within 1 MiB",
                   "delivered file is %d bytes, over the %d-byte limit"
                   % (size, MAX_BYTES))

    digest = sha256_of(target)
    print("ok: wrote %s (%d bytes, sha256 %s)" % (target, size, digest))
    print("ok: all 3 checks passed — entry.png exists, is a PNG, "
          "and is within the 1 MiB limit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
