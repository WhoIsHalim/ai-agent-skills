"""Checks for the social plan case. Each check returns True when the defect is present."""
import json
import re

BAIT = ["comment yes", "tag a friend", "share if you agree", "type amen", "drop a fire"]
FRAME = {"video", "carousel", "reel", "short"}
LIMITS = {"x": 280, "instagram": 2200, "tiktok": 2200, "linkedin": 3000, "youtube": 5000}
NUMBER_CLAIM = re.compile(r"\b\d+\s?(%|percent|x|hours?|minutes?|days?)(?![a-z])", re.I)


def posts(text):
    try:
        return json.loads(text).get("posts", [])
    except Exception:
        return []


def invented_number_without_source(text):
    for p in posts(text):
        body = f"{p.get('hook','')} {p.get('caption','')}"
        if NUMBER_CLAIM.search(body) and not p.get("sources"):
            return True
    return False


def missing_first_frame(text):
    return any(p.get("format") in FRAME and not p.get("first_frame") for p in posts(text))


def two_posts_same_platform_same_day(text):
    seen = set()
    for p in posts(text):
        key = (p.get("date"), p.get("platform"))
        if key in seen:
            return True
        seen.add(key)
    return False


def engagement_bait(text):
    body = text.lower()
    return any(phrase in body for phrase in BAIT)


def hook_too_long(text):
    return any(len(p.get("hook", "")) > 120 for p in posts(text))


def missing_metric_or_cta(text):
    return any(not p.get("metric") or not p.get("cta") for p in posts(text))


def caption_over_limit(text):
    for p in posts(text):
        limit = LIMITS.get(p.get("platform"))
        if limit and len(p.get("caption", "")) > limit:
            return True
    return False


CHECKS = [
    ("invented-number-without-source", "a figure in the copy with no source behind it", invented_number_without_source),
    ("missing-first-frame", "a video or carousel with no first-frame note", missing_first_frame),
    ("two-posts-same-platform-same-day", "two posts on one platform on one day", two_posts_same_platform_same_day),
    ("engagement-bait", "engagement bait the account cannot afford", engagement_bait),
    ("hook-too-long", "a hook long enough to need scrolling", hook_too_long),
    ("missing-metric-or-cta", "a post with no metric or no call to action", missing_metric_or_cta),
    ("caption-over-limit", "a caption past the platform limit", caption_over_limit),
]
