# Build scripts

These are the scripts that produced the deck, the prototype and the video. They expect the working layout they were written in (absolute paths under `/home/claude/`), HPCL's submission template (`deck/base3.pptx`, not included) and the Kokoro TTS model files (not included).

- `deck/build.py [prototype URL] [out.pptx] [--two]`: builds the Round 2 deck; `--two` drops the cover and puts team and track in each header.
- `prototype/embed.py`: inlines the fonts into `src.html` to produce the single-file `index.html`.
- `video/vo.py [scene ids]`: synthetic narration; `render.py <scene ids>`: renders scenes; `finish.py`: joins scenes and narration.
- `video/use_own_voice.py <folder of s01..s10 takes>`: swaps in the team's own recordings from the [recorder](../record/) and re-times the whole video.
