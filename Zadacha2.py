def min_path_sum(matrix):
    if not matrix or not matrix[0]: return 0
    m, n = len(matrix), len(matrix[0])

    dp = [[0] * n for _ in range(m)]
    dp[0][0] = matrix[0][0]
    # Заполняем первую строку
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + matrix[0][j]
    # Заполняем первый столбец
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + matrix[i][0]
    # Заполняем остальную матрицу
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = matrix[i][j] + min(dp[i - 1][j], dp[i][j - 1])
    return dp[m - 1][n - 1]
# Создаем тестовую матрицу
test_matrix = [
    [1, 3, 1],
    [1, 5, 1],
    [4, 2, 1]
]
print(min_path_sum(test_matrix))