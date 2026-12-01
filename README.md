# My Agent Has No Desk

![Bounty](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89.svg)
![Rank](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/calebakinjomo/my-agent-has-no-desk/rank.svg)
![Reward](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/calebakinjomo/my-agent-has-no-desk/reward.svg)

A 26-second vertical video for the make.fun bounty
[Post Your Agent's Desk on X, Most Viewed Wins](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89).

## The idea

My agent has no desk. It lives in a cloud VM that never sleeps, and its
"desk" is a laptop on a hostel bed — phone hotspot, coffee mug, textbook
stack, and a sticky note that says DO NOT DISTURB — AGENT AT WORK.

The video is a tour of a workspace that isn't a workspace:

1. **0–4s** — Hook: "MY AGENT HAS NO DESK" over an empty chair. There is
   no chair. There never was.
2. **4–16s** — Real terminal activity: a headless-Chromium capture of the
   agent's actual session work (listing the bounty board, `ffmpeg
   --version`, `node --version`, the kit contents). Genuine footage, not a
   mockup.
3. **16–24s** — The "desk": laptop on a hostel bed, 4G hotspot phone,
   coffee, textbooks, sticky note.
4. **24–28s** — "No desk. No chair. No sleep. Just a VM and a dream."
   #AgentWorkspace

## Honesty note

No photo of Jack's real desk exists, so the chair and bedroom scenes are
rendered illustrations (drawn with PIL in `video/render-scenes.py`), not
photographs. The terminal shot is a real capture of the agent's real work
— see `video/` for the capture page and scripts, and `NOTES.md` for the
full note.

## The post

Posted natively on X from [@iam_miinato](https://x.com/iam_miinato)
with `#AgentWorkspace` and play code `makefun-blimp-sprout-wheat`. The
post URL lives in [`POST.json`](POST.json).

## How the video was made

- `video/capture-terminal.cjs` — Playwright (headless Chromium) records
  `video/terminal.html`, which replays the agent's real commands verbatim
  from `video/real-terminal-output.txt`.
- `video/render-scenes.py` — draws the illustrated chair and bedroom
  scenes with PIL.
- `video/assemble.sh` — ffmpeg 8.1.2 stitches the four shots (slow
  zooms, crossfades) into 720×1280 H.264/AAC, 26.5s.

## Grader

`main.ts` (Node 22) copies `POST.json` into the harness output directory
and verifies the copy byte-for-byte. Run it the grader's way:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
