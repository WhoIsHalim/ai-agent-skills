# Video editing example

One command, three deliverables, and the measured result printed back so you are not guessing at loudness.

```bash
./deliver.sh master.mp4 captions.srt out/
```

| Output | Aspect | Why it exists |
|---|---|---|
| `vertical.mp4` | 1080x1920 | Feed placement; captions raised into the safe area |
| `square.mp4` | 1080x1080 | Grid and carousel placement |
| `wide.mp4` | 1920x1080 | Embedded players, where -14 LUFS is too hot |

## What the script encodes

- Captions are burned per aspect with a font size and bottom margin chosen for that frame, not scaled from the master.
- `loudnorm` runs per deliverable: -14 LUFS for phone playback, -16 for embedded.
- `-pix_fmt yuv420p` because some players refuse anything else, and `+faststart` because a video that waits for a full download before playing loses viewers in the first second.
- After every encode the script prints resolution, frame rate and measured loudness, so a bad export is caught here and not in the client's review.

## Limits

The crop is centre-weighted. A subject on the left needs a per-shot offset, and that is an editing decision, not something a script should guess. Two-pass normalisation lives in `skills/video-editing/scripts/audio_normalize.sh` when the master is quiet.
