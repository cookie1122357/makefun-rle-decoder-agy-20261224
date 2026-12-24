[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cookie1122357/makefun-rle-decoder-agy-20261224/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/cookie1122357/makefun-rle-decoder-agy-20261224/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest Run-Length Decoder in Python 3.13

A fast run-length decoder entry for the make.fun competition. It reads the encoded input file from `MAKEFUN_INPUT_DIR` and writes the decoded output to `MAKEFUN_OUTPUT_DIR`.

## Notes

- Uses `bytes.maketrans` and `bytes.translate` for fast separation of counts and characters.
- Replaces a `.in` suffix with `.out` (or appends `.out` otherwise) when writing to the output directory.
