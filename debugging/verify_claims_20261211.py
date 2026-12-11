#!/usr/bin/env python3
"""Verify that numeric/term claims cited in drafted episode transcripts
appear verbatim in the corresponding extracted paper text files.

Usage: .venv/bin/python debugging/verify_claims_20261211.py
Prints, per arxiv id, which claimed terms are MISSING from the
episodes/feed/text/<id>{,-more,-experiments}.txt files.
"""
import os, sys

PC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
checks = {
 "2612.17172": ["154", "2,850", "88.5", "80.6", "34.1", "57.1", "61.2", "1.43", "49", "30", "20", "2,048", "48", "18 to 45", "35.8", "12.7", "3.3", "0.4", "69.9", "54.6", "6.6", "12.1", "13 to 66", "52", "85", "FP8", "BF16", "4090"],
 "2612.16321": ["27", "35", "4B", "83.08", "82.62", "80.70", "82.10", "75.0", "93.80", "41.48", "13,109", "59", "5×10", "FlowTrain", "RoadMOPD", "WAM", "GPT-5.5", "Gemini 3.5", "Qwen3.8"],
 "2612.15631": ["550", "397", "17", "59.27", "54.66", "4.61", "68.0", "74.0", "58.0", "300", "four days", "JavaScript", "nine tasks", "9 tasks", "CodeAudio", "CodeLanguage", "CodeImage", "CodeVideo", "DCT", "cosine"],
}
for pid, terms in checks.items():
    txt = ""
    for suffix in ["", "-more", "-experiments"]:
        f = os.path.join(PC, "episodes/feed/text", f"{pid}{suffix}.txt")
        if os.path.exists(f):
            txt += open(f, errors="ignore").read()
    missing = [t for t in terms if t not in txt]
    print(pid, "MISSING:", missing if missing else "none")
