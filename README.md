# One Line From a Houseplant That Has Given Up

[![make.fun · u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/nidieys9-cell/houseplant-givenup-01/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/nidieys9-cell/houseplant-givenup-01/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

Entry for the make.fun bounty
[One Line From a Houseplant That Has Given Up](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22):
one line, at most 160 characters, from a houseplant that endured months of
neglect and finally said the quiet part out loud.

## The line

> Give the water to the new plant. I needed it in March, gave up waiting in April, and it is now December.

104 characters, single line, pure ASCII.

## Run

```sh
python3 main.py
```

By default this writes the line (UTF-8, no trailing newline) to
`/output/entry.txt`. To write somewhere else, set one of:

- `ENTRY_OUTPUT=/path/to/entry.txt` — exact output file path, or
- `MAKEFUN_OUTPUT_DIR=/path/to/dir` — writes `entry.txt` inside that directory.

The parent directory is created if it does not exist. Before writing, the
program checks the line is 1-160 characters, a single line, pure ASCII, with
no leading/trailing whitespace and no control characters. The file is
written atomically (temporary file in the same directory, renamed into
place), so a reader never sees a partial entry, and is left mode 0644 so it
stays readable under any umask. After writing, it reads the file back and
verifies the bytes match.

## License

MIT — see [LICENSE](LICENSE).
