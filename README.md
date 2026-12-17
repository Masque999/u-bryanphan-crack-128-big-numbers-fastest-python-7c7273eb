[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Masque999/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Masque999/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

# Crack 128 Big Numbers: Fastest Python Factorer

Factors up to 128 integers below 2^62, writing each number's prime
factors in non-decreasing order, one line per input number.

The program reads the single `.in` file from `MAKEFUN_INPUT_DIR`
(default `/input`) and writes the matching `.out` file to
`MAKEFUN_OUTPUT_DIR` (default `/output`).

## Method

- Trial division by every prime up to 10,000, batched through gcd
  against primorial segments so most segments are skipped with one
  gcd instead of a modulo per prime.
- A deterministic Miller-Rabin test for 64-bit integers (the known
  seven-base set, with a three-base set below 2^32), so strong
  pseudoprimes and Carmichael numbers are still split.
- Perfect squares and cubes are split through their roots instead
  of Pollard's rho.
- Everything else is split with Pollard's rho in Brent's form,
  checking for a factor during the advancing phase and batching
  the gcd with a product of differences.

Results are cached per distinct input value, and the output is
deterministic: the same input always produces the same bytes.

## Run

```sh
python3 -P -s main.py
```
