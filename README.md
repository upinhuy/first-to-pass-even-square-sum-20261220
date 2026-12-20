# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/upinhuy/first-to-pass-even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/upinhuy/first-to-pass-even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the [First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) bounty on [make.fun](https://make.fun/r/hv9zk8y5) (referral code `hv9zk8y5`).

## What it does

`main.py` reads the single line of integers from the one file in the
input directory and writes the sum of the squares of its even
integers to the matching file in the output directory.

- Parity is read from each integer's last digit, so no big integer is
  built for odd values.
- Even values (including `0` and negative evens such as `-2`) are
  squared with Python's exact integers — inputs may have up to 1,000
  digits, so floating point and fixed-width arithmetic would be wrong.
- With no even integer on the line, the answer is `0`.

## Run

```sh
python3 -P -s main.py
```

with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` set (they fall back to
`/input` and `/output`). Python 3.13, standard library only.
