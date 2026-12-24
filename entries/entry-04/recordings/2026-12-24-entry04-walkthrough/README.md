# Entry 04 walkthrough recording — 2026-12-24

## What this is

Screen recording Simon recorded to walk through the plan for **Entry 04** of the
Prompt & Praxis blog series (end-to-end automation of AI research, based on
Lu et al. 2026, *Nature*). The outline v2 in `../outline-v2-zoom-24dec.md` was
written from the transcript of this recording.

- **Title (Zoom):** "blog entry 4 - shared screen with speaker view"
- **Recorded:** 2026-12-24 11:39:16 (UTC+8)
- **Speaker:** Simon Wang
- **Duration:** 1139 s (18:59)
- **Video:** H.264 1920×1080, 25 fps; AAC 48 kHz audio
- **Source share link:** https://hkbu.zoom.us/rec/share/OC6zDZJ6FdYU2_Wgzck5TuQJ_a7IWPuGFaaMsUwFJb2NkxWVIubSEriyKmgMrya7.EjmZs8GcBBntQJ8E

## Files in this folder

| File | In git? | Notes |
|---|---|---|
| `entry04-walkthrough.mp4` | No (local only) | 47.5 MiB. Kept out of the git blob; see deposit note below. |
| `play-info.json` | No (local only) | Full `play/info` payload; contains internal Zoom ids, so it is not committed. |
| `transcript.vtt` | Local copy | Canonical transcript lives at `../notes/zoom-walkthrough-2026-12-24.vtt`. |
| `metadata.json` | Yes | Trimmed public metadata, SHA256 hashes, and provenance. |

## How it was downloaded

Followed the `zoom-download` skill from `tesolchina/vibecodingskills`
(5 plain HTTP GETs, no login/cookie to pass manually):

1. GET the share HTML → parse `meetingId`.
2. GET `/nws/recording/1.0/play/share-info/<meetingId>` → `redirectUrl`.
3. GET the `/rec/play/<token>` page → parse `fileId`.
4. GET `/nws/recording/1.0/play/info/<fileId>` → `viewMp4Url`, `transcriptUrl`,
   `duration`, resolution, `disableDownload` flag.
5. Download the MP4 and VTT inside the same cookie jar (the CDN returns 403 if
   the session cookies from steps 1–3 are not sent).

The signed MP4 URL expires about 8 days after issue; re-run steps 1–4 to get a
fresh one.

## Deposit note

The MP4 (47.5 MiB) is deliberately not committed to the repository history.
If a shareable copy is needed, upload it as a GitHub release asset (or LFS)
rather than a regular git blob. `disableDownload` was `false` and
`waterMarkerFlag` was `false` on the recording; keep the source link internal.
