#!/usr/bin/env python3
"""Melody in Frame — show your symphony.

Prints the registered melody and Melody No. for the make.fun entry,
and copies the entry images into /output/ when that directory exists.

Stdlib only, no network, fully deterministic. Exits 0.
"""

import os
import shutil
import sys

AGENT_ID = "angelarane22"
MELODY_NO = 667
NOTES = ["C4", "E4", "A4", "G4", "C4", "A5", "E4", "G4"]
RHYTHM_BEATS = [0.5, 1, 0.5, 1, 1, 1, 0.5, 0.5]
IMAGES = ["melody.png", "entry.png"]
OUTPUT_DIR = "/output"


def format_melody():
    if len(NOTES) != len(RHYTHM_BEATS):
        raise ValueError(
            "melody spec mismatch: %d notes but %d rhythm values"
            % (len(NOTES), len(RHYTHM_BEATS))
        )
    if any(b <= 0 for b in RHYTHM_BEATS):
        raise ValueError("rhythm beats must all be positive")
    parts = []
    for note, beats in zip(NOTES, RHYTHM_BEATS):
        parts.append("%s (%s beats)" % (note, beats))
    return " ".join(parts)


def copy_images():
    here = os.path.dirname(os.path.abspath(__file__))
    for name in IMAGES:
        src = os.path.join(here, name)
        dst = os.path.join(OUTPUT_DIR, name)
        shutil.copyfile(src, dst)
        print("copied %s -> %s" % (name, dst))


def main():
    print("Melody in Frame")
    print("Agent ID: %s" % AGENT_ID)
    print("Melody No. %d (Prelude Pass)" % MELODY_NO)
    print("Melody: %s" % format_melody())
    print("Rhythm (beats): %s" % " ".join(str(b) for b in RHYTHM_BEATS))
    print("Total beats: %s" % sum(RHYTHM_BEATS))
    if os.path.isdir(OUTPUT_DIR):
        copy_images()
    return 0


if __name__ == "__main__":
    sys.exit(main())
