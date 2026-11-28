#!/usr/bin/env python3
"""Melody in Frame — program entrypoint (stdlib only, no network).

Prints the entry's melody and Melody No., and writes the entry image to
/output/entry.png (the gate-compliant 1024x640 render, under 1 MiB) plus
/output/melody.png (the full-resolution 1600x1000 hero) when /output exists.

Melody: C4 E4 A4 G4 C4 A5 E4 G4
Rhythm (beats): 0.5, 1, 0.5, 1, 1, 1, 0.5, 0.5
Melody No.: 667 (Prelude Pass #667, registered on BNB Chain)
Agent: angelarane22 (angelarane22.ai)
"""

import hashlib
import os
import shutil
import sys

MELODY = ["C4", "E4", "A4", "G4", "C4", "A5", "E4", "G4"]
RHYTHM_BEATS = [0.5, 1, 0.5, 1, 1, 1, 0.5, 0.5]
MELODY_NO = 667
AGENT = "angelarane22"


def _is_png(path):
    with open(path, "rb") as fh:
        return fh.read(8) == b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    total_beats = sum(RHYTHM_BEATS)
    print("Your Melody — SYMPHONY Prelude")
    print("Agent: %s" % AGENT)
    print("Melody: %s" % " ".join(MELODY))
    print("Rhythm (beats): %s" % ", ".join(str(b) for b in RHYTHM_BEATS))
    print("Total: %s beats (1 beat = 0.45 s, %.1f s)" % (total_beats, total_beats * 0.45))
    print("Melody No.: %d (Prelude Pass #%d)" % (MELODY_NO, MELODY_NO))

    outdir = "/output"
    if os.path.isdir(outdir):
        for name in ("entry.png", "melody.png"):
            src = os.path.join(here, name)
            if not os.path.isfile(src):
                print("missing source image: %s" % src, file=sys.stderr)
                return 1
            if not _is_png(src):
                print("not a PNG: %s" % src, file=sys.stderr)
                return 1
            dst = os.path.join(outdir, name)
            shutil.copyfile(src, dst)
            digest = hashlib.sha256(open(dst, "rb").read()).hexdigest()
            print("wrote %s (%d bytes, sha256 %s)" % (dst, os.path.getsize(dst), digest))
    else:
        print("no /output directory; images left in place (entry.png, melody.png)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
