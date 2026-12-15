# Primorial-GCD Brent Sigma

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Wanxt27/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Wanxt27/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of positive divisors for up to 128 integers below 2^62, for the
make.fun bounty above. One primorial gcd screens small factors,
deterministic Miller-Rabin (exact below 2^64) clears primes, and
Pollard-Brent with batched gcd splits the rest; sigma follows from
the factorization. Run: `python3 -P -s main.py` reads the only file
in `/input` and writes the matching `.out` in `/output`.
