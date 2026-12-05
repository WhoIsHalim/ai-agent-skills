#!/usr/bin/env python3
"""Timing pass for a voiceover script.

Usage:
    python3 script_timing.py script.txt --wpm 150 --target 30
    cat script.txt | python3 script_timing.py --wpm 140

One line is one spoken beat. Blank lines separate beats and are ignored.
Arabic and English both count words the same way (split on whitespace), which
is accurate enough for timing; the reading speed is what actually varies.

The output tells you three things a script needs before recording:
  * whether the whole thing fits the target length
  * which lines are too long for one on-screen beat
  * where the beats land on the clock, so the visuals can be cut to them

Standard library only.
"""
from __future__ import annotations

import argparse
import sys
import unicodedata


def words(line: str) -> int:
    # Strip bullets, numbering and emoji-ish symbols so they do not count as words.
    cleaned = "".join(
        char if not unicodedata.category(char).startswith(("So", "Sk", "Cf")) else " "
        for char in line
    )
    return len([w for w in cleaned.replace("🔹", " ").split() if any(c.isalnum() for c in w)])


def clock(seconds: float) -> str:
    minutes, secs = divmod(round(seconds, 1), 60)
    return f"{int(minutes)}:{secs:04.1f}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Time a voiceover script.")
    parser.add_argument("file", nargs="?", help="Script file; omit to read stdin.")
    parser.add_argument("--wpm", type=float, default=150,
                        help="Words per minute. 140-160 suits most narration; 170+ is fast.")
    parser.add_argument("--target", type=float, default=None,
                        help="Target length in seconds.")
    parser.add_argument("--max-beat", type=float, default=12.0,
                        help="Flag any beat longer than this many seconds.")
    args = parser.parse_args()

    text = open(args.file, encoding="utf-8").read() if args.file else sys.stdin.read()
    lines = [line.strip() for line in text.splitlines()]
    beats = [(index, line) for index, line in enumerate(lines, start=1) if line]

    if not beats:
        print("No script text found.", file=sys.stderr)
        return 2

    per_word = 60.0 / args.wpm
    elapsed = 0.0
    rows = []
    for number, line in beats:
        count = words(line)
        duration = count * per_word
        rows.append((number, count, duration, elapsed, line))
        elapsed += duration

    print(f"{'line':>4} {'words':>5} {'secs':>6} {'starts':>7}  text")
    for number, count, duration, starts, line in rows:
        flag = "  <-- long beat" if duration > args.max_beat else ""
        preview = line if len(line) <= 52 else line[:49] + "..."
        print(f"{number:>4} {count:>5} {duration:>6.1f} {clock(starts):>7}  {preview}{flag}")

    total = elapsed
    print(f"\nTotal: {total:.1f}s ({clock(total)}) at {args.wpm:g} wpm, {sum(r[1] for r in rows)} words")

    long_beats = [r for r in rows if r[2] > args.max_beat]
    if long_beats:
        print(f"Long beats: {', '.join(str(r[0]) for r in long_beats)}. "
              f"Split or cut so one beat fits one visual change.")

    if args.target:
        delta = total - args.target
        if abs(delta) <= 1.0:
            print(f"Fits the {args.target:g}s target.")
        elif delta > 0:
            cut = round(delta / per_word)
            print(f"{delta:.1f}s over the {args.target:g}s target. Cut about {cut} words.")
        else:
            add = round(-delta / per_word)
            print(f"{-delta:.1f}s under the {args.target:g}s target. Room for about {add} more words.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
