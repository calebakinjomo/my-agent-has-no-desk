#!/usr/bin/env bash
# Assemble agent-desk-tour.mp4 from the four shots.
# 0-4s shot1 (empty chair + hook) | 4-16s real terminal capture |
# 16-24s shot3 (laptop on a hostel bed) | 24-28s shot4 (end card)
set -euo pipefail
cd "$(dirname "$0")"
TERM_WEBM=$(ls page@*.webm | head -1)

ffmpeg -y -v error \
  -loop 1 -t 4 -i shot1.png \
  -i "$TERM_WEBM" \
  -loop 1 -t 8 -i shot3.png \
  -loop 1 -t 4 -i shot4.png \
  -f lavfi -t 28 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "
    [0:v]scale=720:1280,zoompan=z='min(zoom+0.0006,1.08)':d=120:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps=30,format=yuv420p,settb=AVTB[v0];
    [1:v]trim=0:12,setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=disable,fps=30,format=yuv420p,settb=AVTB[v1];
    [2:v]scale=720:1280,zoompan=z='min(zoom+0.0004,1.06)':d=240:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps=30,format=yuv420p,settb=AVTB[v2];
    [3:v]scale=720:1280,fps=30,format=yuv420p,settb=AVTB[v3];
    [v0][v1]xfade=transition=fade:duration=0.5:offset=3.5[x1];
    [x1][v2]xfade=transition=fade:duration=0.5:offset=15.0[x2];
    [x2][v3]xfade=transition=fade:duration=0.5:offset=22.5[vout]
  " \
  -map "[vout]" -map 4:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 96k -movflags +faststart -r 30 -t 26.5 agent-desk-tour.mp4

ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 agent-desk-tour.mp4
sha256sum agent-desk-tour.mp4
