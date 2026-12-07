import random
from typing import List, Tuple, Optional, Dict

def optimal_change(coins: list[int], amount: int) -> list[int] | None:
    if amount == 0:
        return []
    coins = sorted(coins, reverse=True)
    dp = [None] * (amount + 1)
    dp[0] = 0                                  

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i-coin] is not None:
                if dp[i] is None or dp[i-coin] + 1 < dp[i]:
                    dp[i] = dp[i-coin] + 1

    if dp[amount] is None:
        return None

    solu = []
    i = amount
    while i > 0:
        for coin in coins:
            if i >= coin and dp[i-coin] is not None and dp[i-coin] == dp[i] - 1:
                solu.append(coin)
                i = i - coin
                break

    return solu

res = optimal_change(coins=[4, 3, 1], amount=6)

print(res)
