# Even-Square Sum

[![bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ryukiheun/even-square-sum-v3/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ryukiheun/even-square-sum-v3/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads one line of integers from the single file in `/input` and writes the
sum of the squares of the even integers to the matching file in `/output`.

Parity is decided from the last decimal digit, so odd integers are never
parsed. Even integers use Python's exact arbitrary-precision arithmetic,
which handles values with up to 1,000 digits without rounding. Negative
even integers contribute their square, zero contributes nothing, and a
line with no even integer produces `0`.

## Run

```sh
python3 main.py
```

The program expects exactly one `/input/<id>.in` file and writes
`/output/<id>.out` containing the answer as a decimal integer followed by
a line feed. Python 3.13, standard library only, no network.

## License

MIT. See [LICENSE](LICENSE).
