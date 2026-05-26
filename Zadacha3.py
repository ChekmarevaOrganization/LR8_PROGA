def coin_change(coins, S):
    dp = [float('inf')] * (S + 1)
    dp[0] = 0

    for i in range(1, S + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[S] if dp[S] != float('inf') else -1

print(coin_change([1, 2, 2], 18))