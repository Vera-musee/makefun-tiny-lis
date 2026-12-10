[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Vera-musee/makefun-tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Vera-musee/makefun-tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

# Tiny LIS

Shortest Python solution for the longest strictly increasing subsequence length. Standard library only, deterministic.

`main.py` reads the single case file in `/input` and writes the answers to `/output/<id>.out`. For each test case it keeps the smallest possible tail of an increasing subsequence of each length and places each number with binary search (`bisect_left`, so equal numbers never both count).

Verified on the kit's 3 public examples: all match the reference outputs. The 50,000-number example runs in ~63 ms (cap 4000 ms) and gives identical bytes on repeated runs.
