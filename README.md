# whtf-video-tools

Free, open-source tools for small creators making short-form true-story videos — built by a student creator in India who cannot afford premium subscriptions.

## Why this exists
Premium video tools are expensive. These small, original utilities help any creator check a reel before posting, plan a previz before spending scarce AI-video credits, and make captions readable.

## Reach (honest, Dec 2026)
- Creator page @whtf.hq: 225 followers, 320,000+ views on educational true-story content
- This repository is new and early; the tools are being published publicly so other small creators can reuse them

## Tools
- `tools/video_qa.py` — ffprobe-based QA: duration, resolution, fps, audio presence/duration match
- `tools/caption_highlight.py` — word-by-word caption timing helper (speaker colours: narrator/robber blue, police yellow)
- `docs/previz-first-workflow.md` — lock camera/timing in a free previz before spending AI video credits
- `docs/retention-checklist.md` — first-3-seconds visual proof, escalation every ~5s, end question
- `examples/example-shotlist.md` — example shot list

## Usage
```bash
python3 tools/video_qa.py my-reel.mp4
python3 tools/caption_highlight.py "STOP THEM" --speaker police
```

## License
MIT — use, modify and share freely.
