#!/usr/bin/env python3
"""Check a posting plan before it goes into the calendar.

    python3 validate_plan.py plan.json

Rules: every post has a hook, a caption within the platform's limit, a first
frame if the format is video or carousel, one metric, and a source for every
factual claim. No two posts land on the same platform on the same day, and
engagement bait is rejected by name.

Exit code 1 on any violation, so this can gate a plan review.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

CAPTION_LIMIT = {"x": 280, "instagram": 2200, "tiktok": 2200, "linkedin": 3000, "youtube": 5000}
HOOK_LIMIT = 120
NEEDS_FRAME = {"video", "carousel", "reel", "short"}
BAIT = ["comment yes", "tag a friend", "share if you agree", "type amen", "drop a fire"]
REQUIRED = ["date", "platform", "format", "hook", "caption", "cta", "metric"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    args = ap.parse_args()
    plan = json.loads(pathlib.Path(args.plan).read_text(encoding="utf-8"))
    problems = []
    seen = set()
    for i, post in enumerate(plan.get("posts", []), 1):
        tag = f"post {i} ({post.get('platform', '?')})"
        for field in REQUIRED:
            if not post.get(field):
                problems.append(f"{tag}: missing {field}")
        platform = post.get("platform", "")
        if platform not in CAPTION_LIMIT:
            problems.append(f"{tag}: unknown platform {platform!r}")
        else:
            limit = CAPTION_LIMIT[platform]
            if len(post.get("caption", "")) > limit:
                problems.append(f"{tag}: caption {len(post['caption'])} chars over the {platform} limit of {limit}")
        if len(post.get("hook", "")) > HOOK_LIMIT:
            problems.append(f"{tag}: hook {len(post['hook'])} chars, keep it under {HOOK_LIMIT}")
        if post.get("format") in NEEDS_FRAME and not post.get("first_frame"):
            problems.append(f"{tag}: {post['format']} needs a first_frame note")
        try:
            day = datetime.date.fromisoformat(post.get("date", ""))
        except ValueError:
            problems.append(f"{tag}: date is not YYYY-MM-DD")
            continue
        if (day, platform) in seen:
            problems.append(f"{tag}: second post on {platform} the same day")
        seen.add((day, platform))
        text = f"{post.get('hook', '')} {post.get('caption', '')}".lower()
        for phrase in BAIT:
            if phrase in text:
                problems.append(f"{tag}: engagement bait phrase {phrase!r}")
        # List markers ("1." "2.") are structure, not claims: strip them first so the
        # rule only fires on real figures.
        claims_text = re.sub(r"(^|\s)\d+\.\s", " ", post.get("caption", ""))
        if any(ch.isdigit() for ch in claims_text) and not post.get("sources"):
            problems.append(f"{tag}: caption has a number but no source")

    for p in problems:
        print("VIOLATION " + p)
    posts = plan.get("posts", [])
    print(f"\n{len(posts)} posts checked, {len(problems)} violations")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
