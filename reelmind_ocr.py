#!/usr/bin/env python3
"""Reelmind OCR post-processing.

Turns raw Tesseract output from video frames into clean on-screen text:

1. Confidence filter: keep only words above MIN_CONF. Without it Tesseract also
   reads the background image and produces word salad.
2. Line grouping: words are grouped into lines via block/paragraph/line numbers.
3. Watermark removal: static overlays (handle, logo) appear in many frames but are
   recognised slightly differently each time, so exact matching fails. Lines are
   clustered by fuzzy similarity; clusters present in more than WATERMARK_FRAC of
   the frames are dropped.

Usage (needs the `tesseract` binary):
    python3 reelmind_ocr.py path/to/frames_dir

Frames can be extracted with ffmpeg, for example:
    ffmpeg -v error -i video.mp4 \
      -vf "fps=1,mpdecimate=hi=64*12:lo=64*5:frac=0.33,format=gray,eq=contrast=1.4" \
      -vsync vfr frames/f%04d.png
"""
import csv
import glob
import io
import os
import subprocess
import sys
from collections import OrderedDict

MIN_CONF = 72          # drop words Tesseract is not confident about
SIM_THRESHOLD = 0.65   # fuzzy match threshold for "same line"
LEN_RATIO = 0.6        # lines must be of similar length to match
WATERMARK_FRAC = 0.28  # drop lines present in more than this share of frames
MIN_FRAMES = 8         # with fewer frames the watermark rule is skipped


def parse_tsv(tsv_text, min_conf=MIN_CONF):
    """Return the confident lines (list of str) from Tesseract TSV output."""
    lines = OrderedDict()
    reader = csv.DictReader(io.StringIO(tsv_text), delimiter="\t", quoting=csv.QUOTE_NONE)
    for row in reader:
        text = (row.get("text") or "").strip()
        if not text:
            continue
        try:
            conf = float(row["conf"])
        except (KeyError, TypeError, ValueError):
            continue
        if conf < min_conf:
            continue
        key = (row.get("block_num"), row.get("par_num"), row.get("line_num"))
        lines.setdefault(key, []).append(text)
    return [" ".join(words) for words in lines.values()]


def similarity(a, b):
    """Jaccard similarity of the character sets, guarded by a length check."""
    a, b = a.lower().strip(), b.lower().strip()
    if not a or not b:
        return 0.0
    if min(len(a), len(b)) / max(len(a), len(b)) < LEN_RATIO:
        return 0.0
    sa, sb = set(a), set(b)
    return len(sa & sb) / len(sa | sb)


def cluster_lines(frames, threshold=SIM_THRESHOLD):
    """Cluster similar lines across frames.

    frames: list of frames, each a list of line strings.
    Returns a list of dicts: {"rep", "members", "frames"}.
    """
    clusters = []
    for index, lines in enumerate(frames):
        for line in lines:
            for cluster in clusters:
                if similarity(line, cluster["rep"]) >= threshold:
                    cluster["members"].append(line)
                    cluster["frames"].add(index)
                    break
            else:
                clusters.append({"rep": line, "members": [line], "frames": {index}})
    return clusters


def drop_watermarks(frames, frac=WATERMARK_FRAC, min_frames=MIN_FRAMES):
    """Return the unique on-screen lines in order of first appearance,
    without static overlays that show up in too many frames."""
    n = len(frames)
    clusters = cluster_lines(frames)
    if n >= min_frames:
        clusters = [c for c in clusters if len(c["frames"]) / n <= frac]
    clusters.sort(key=lambda c: min(c["frames"]))
    return [max(c["members"], key=len) for c in clusters]


def ocr_frame(path, lang="deu+eng"):
    """Run Tesseract on one image and return its lines."""
    result = subprocess.run(
        ["tesseract", path, "stdout", "-l", lang, "--psm", "11", "tsv"],
        capture_output=True, text=True, check=True,
    )
    return parse_tsv(result.stdout)


def main(frames_dir):
    paths = sorted(glob.glob(os.path.join(frames_dir, "*.png")))
    if not paths:
        sys.exit("No .png frames found in " + frames_dir)
    frames = [ocr_frame(p) for p in paths]
    for line in drop_watermarks(frames):
        print(line)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
