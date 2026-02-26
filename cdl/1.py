from typing import OrderedDict

n = int(input())

prices = [int(input()) for _ in range(n)]

prices = [0] + prices

inf = 10 ** 9

# dp[i][j] - минимальные затраты за первые i дней,
# когда после i дней осталось j купонов
dp = [[inf] * (n + 2) for _ in range(n + 1)]

# parent[i][j] - хранит (prev_i, prev_j, used_coupon) для восстановления
parent = [[None] * (n + 2) for _ in range(n + 1)]

dp[0][0] = 0

for i in range(n):
    for j in range(n + 1):
        if dp[i][j] == inf:
            continue

        cost = prices[i + 1]  # стоимость в день i+1

        # Вариант 1: платим деньгами
        if cost > 100:
            new_j = j + 1
        else:
            new_j = j

        if dp[i + 1][new_j] > dp[i][j] + cost:
            dp[i + 1][new_j] = dp[i][j] + cost
            parent[i + 1][new_j] = (i, j, False)  # False - не использовали купон

        # Вариант 2: используем купон (если есть)
        if j > 0:
            new_j = j - 1
            if dp[i + 1][new_j] > dp[i][j]:
                dp[i + 1][new_j] = dp[i][j]
                parent[i + 1][new_j] = (i, j, True)  # True - использовали купон

# Ищем оптимальный ответ
min_cost = inf
best_j = 0

for j in range(n + 1):
    if dp[n][j] < min_cost:
        min_cost = dp[n][j]
        best_j = j
    elif dp[n][j] == min_cost and j > best_j:
        best_j = j

K1 = best_j  # оставшиеся купоны

# Восстанавливаем дни использования купонов
used_coupon_days = []
i, j = n, best_j

while i > 0:
    prev_i, prev_j, used = parent[i][j]
    if used:
        used_coupon_days.append(i)  # день i использован купон
    i, j = prev_i, prev_j

# Дни должны быть в возрастающем порядке
used_coupon_days.sort()
K2 = len(used_coupon_days)

# Вывод результатов
print(min_cost)
print(K1, K2)
for day in used_coupon_days:
    print(day)
