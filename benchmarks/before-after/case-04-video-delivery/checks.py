"""Checks for the video delivery case. Each check returns True when the defect is present."""
import re


def one_export_for_every_placement(text):
    return len(re.findall(r"-vf ", text)) < 3


def no_loudness_normalisation(text):
    return "loudnorm" not in text


def no_streaming_flag(text):
    return "+faststart" not in text


def no_pixel_format(text):
    return "yuv420p" not in text


def captions_not_fitted_per_frame(text):
    return "force_style" not in text


def no_measurement(text):
    return "ffprobe" not in text


def letterboxed_instead_of_framed(text):
    # Padding a 16:9 master into a vertical frame leaves black bars; the vertical should be cropped.
    return bool(re.search(r"scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920", text))


CHECKS = [
    ("one-export-for-every-placement", "the same framing exported for every placement", one_export_for_every_placement),
    ("no-loudness-normalisation", "loudness left to chance per export", no_loudness_normalisation),
    ("no-streaming-flag", "no faststart, so playback waits for a download", no_streaming_flag),
    ("no-pixel-format", "pixel format not pinned, so some players refuse the file", no_pixel_format),
    ("captions-not-fitted-per-frame", "one caption style scaled across every aspect", captions_not_fitted_per_frame),
    ("no-measurement", "nothing measures the export that shipped", no_measurement),
    ("letterboxed-instead-of-framed", "a vertical deliverable letterboxed from the master", letterboxed_instead_of_framed),
]
