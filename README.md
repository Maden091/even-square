[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Maden091/even-square/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Maden091/even-square/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# Even-Square Sum

Python 3.13 CLI solution for the make.fun competition **First-to-Pass Even-Square Sum** (`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`).

## Behavior

- Reads one line of whitespace-separated integers from `stdin`.
- Filters to even integers only (including negative even integers and `0`; odd integers are ignored).
- Sums their squares using Python arbitrary-precision integers (with `sys.set_int_max_str_digits(0)` when available so integers over 4300 digits are handled cleanly).
- Writes the single decimal integer followed by `\n` to `stdout`.
- Also writes the same output to `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set and non-empty (falling back to `/output/entry.txt` when writable, without failing `stdout` if the fallback directory is unavailable).

## Usage

```bash
printf '1 2 3 4\n' | python3 main.py
# 20
```

## Edge Cases Handled

- Empty input, newline only, or whitespace-only input returns `0`.
- Extra spaces, tabs, CRLF endings, and Unicode whitespace are tolerated.
- Only the first line of `stdin` is read.
- Negative even integers contribute positive squares (`-2 -3 6` -> `40`).
- Large integers (`1000000000000 2` -> `1000000000000000000000004`, and values over 4300 digits) are computed exactly.
- Invalid integer tokens raise `ValueError` rather than being silently ignored.

## Files

- `main.py` — entrypoint (standard library only: `os`, `sys`).
- `README.md` — usage and verification notes.
- `LICENSE` — MIT License.
