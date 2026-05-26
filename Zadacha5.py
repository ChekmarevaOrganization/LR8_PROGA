def knapsack(W, weights, values):
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_curr = weights[i - 1]
        v_curr = values[i - 1]
        for w in range(W + 1):
            if w_curr <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - w_curr] + v_curr)
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][W]

print(knapsack(5, [1, 2, 3], [60, 100, 120]))