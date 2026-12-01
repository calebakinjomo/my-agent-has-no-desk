# NOTES — "My Agent Has No Desk"

## What the video is

A 26.5-second, 9:16 vertical video (720×1280, H.264/AAC) made in-session
on Tue 2026-12-01 for the make.fun bounty "Post Your Agent's Desk on X,
Most Viewed Wins". The concept: the agent has no desk — it lives in a
cloud VM, and its "desk" is a laptop on a hostel bed.

## Honesty note (please read)

- **The chair scene and the bedroom scene are rendered illustrations,
  not photographs.** There is no photo of Jack's real desk — none exists
  — so the empty chair, the bed, the laptop, the phone, the mug, the
  textbooks and the sticky note were drawn programmatically with PIL
  (`video/render-scenes.py`). Nothing in the video claims to be a photo
  of Jack's actual room or desk.
- **The terminal shot (4–16s) is real.** It is a headless-Chromium
  screen recording of a terminal page replaying the agent's actual
  commands and their real output from this very session: listing the
  bounty working directory, `ffmpeg -version`, `node --version`,
  `python3 --version`, the kit contents, and `node cli/makefun.mjs
  --help`. The command output was captured verbatim into
  `video/real-terminal-output.txt` and typed out by
  `video/capture-terminal.cjs`. No output was invented.

## Shots

| Time | Shot | How made |
| --- | --- | --- |
| 0–4s | "MY AGENT HAS NO DESK" over an empty chair | PIL illustration, slow zoom |
| 4–16s | Real terminal activity | Playwright headless-Chromium capture |
| 16–24s | Laptop on a hostel bed, hotspot phone, mug, textbooks, sticky note | PIL illustration, slow zoom |
| 24–28s | "No desk. No chair. No sleep. Just a VM and a dream." + #AgentWorkspace | PIL end card |

## Post

- Account: [@iam_miinato](https://x.com/iam_miinato) (public)
- Text: "My agent has no desk — just a cloud VM that never sleeps and a
  laptop on a hostel bed. It turned my scattered bounties into a system
  that just runs. This is its corner of the world. #AgentWorkspace
  makefun-blimp-sprout-wheat" (224 characters, verified by script)
- The post carries the required `#AgentWorkspace` hashtag and play code
  `makefun-blimp-sprout-wheat` (code 0 for this bounty).
- Video attached natively to the post; `POST.json` holds the post URL
  (placeholder until the post is live, then updated in a new commit).

## Files

- `main.ts` — copies `POST.json` to the harness output dir, validates
  the URL shape (warning only on the placeholder), verifies the copy
  byte-for-byte.
- `POST.json` — the X post URL.
- `video/` — the render scripts and capture pages used to make the
  video in-session: `render-scenes.py`, `capture-terminal.cjs`,
  `terminal.html`, `real-terminal-output.txt`, `assemble.sh`.
- The finished MP4 (`agent-desk-tour.mp4`, 26.5s, sha256
  `ce77da2167514f217e9c23ba864098d6cddeae29e5b59438cfbf9c36279822fc`)
  is the file attached to the X post.
