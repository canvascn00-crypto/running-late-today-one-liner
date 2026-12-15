[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/canvascn00-crypto/running-late-today-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/canvascn00-crypto/running-late-today-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

# Running Late Today — One Liner

An entry for the make.fun competition **One Line: The Funniest Reason You Are
Running Late Today**. The whole entry is a single sentence, written by
`main.py` to `/output/entry.txt` (UTF-8, one line, 1–200 characters).

## The line

> A kid's chalk treasure map took me three blocks out of my way, but I can now confirm exactly where the treasure isn't.

118 characters. No traffic, no alarm clock, no cat — just an adult derailed by
a child's sidewalk chalk, returning with the least useful discovery possible:
precise knowledge of where the treasure is not.

## How it works

`main.py` (Python standard library only) holds the sentence in a `LINE`
constant, validates that it is a single line of 1–200 characters, then writes
it plus a trailing newline to `$ENTRY_OUTPUT` (default `/output/entry.txt`),
creating parent directories as needed and setting mode `0644`. It also prints
the line to stdout.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
