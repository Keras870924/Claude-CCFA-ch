#!/usr/bin/env python3
"""Convert YouTube auto-caption VTT to clean transcript text."""
import re
import sys
from pathlib import Path


def clean_vtt(vtt_path: Path) -> str:
    content = vtt_path.read_text(encoding="utf-8")
    cues = re.split(r"\n\n+", content)
    pieces = []
    for cue in cues:
        lines = [l for l in cue.strip().split("\n") if l.strip()]
        if not lines or lines[0].startswith("WEBVTT") or lines[0].startswith("Kind:") or lines[0].startswith("Language:"):
            continue
        body = [l for l in lines if "-->" not in l]
        new_line = next((l for l in body if "<c>" in l), None)
        if not new_line:
            continue
        new_line = re.sub(r"<\d{2}:\d{2}:\d{2}\.\d{3}>", "", new_line)
        new_line = re.sub(r"</?c[^>]*>", "", new_line)
        new_line = re.sub(r"\s+", " ", new_line).strip()
        if new_line:
            pieces.append(new_line)
    text = " ".join(pieces)
    text = re.sub(r"\s+", " ", text).strip()
    return text


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        p = Path(arg)
        out = p.with_suffix("").with_suffix(".txt")
        out_path = p.parent.parent / (p.name.replace(".en-orig.vtt", "_en.txt"))
        out_path.write_text(clean_vtt(p) + "\n", encoding="utf-8")
        print(f"{p.name} -> {out_path.name}")
