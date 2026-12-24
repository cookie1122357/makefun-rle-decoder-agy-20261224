[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cookie1122357/makefun-rle-decoder-agy-20261224/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cookie1122357/makefun-rle-decoder-agy-20261224/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest Run-Length Decoder in Python 3.13

This repository contains a Python 3.13 entry for the make.fun Fastest Run-Length Decoder competition. It reads the input file from `MAKEFUN_INPUT_DIR` (defaulting to `/input`), decodes run-length encoded byte sequences using `bytes.translate` and `split()`, and writes the decoded output to `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`).

## Notes

- Uses `bytes.maketrans` and `bytes.translate` to separate counts and letters in C-speed byte operations.
- Replaces a `.in` suffix with `.out` (or appends `.out` otherwise) when writing the decoded file.
- Strips a trailing newline before decoding and appends `\n` to the final output.
