n, m, k = input().strip().split()
n, m, k = int(n), int(m), int(k)

#  n - количество строк,  m - количество чисел в строке первой (столбцы)
#  m - количество строк,  k - количество чисел в строке второй (столбцы)

matrix_1 = [
    [int(x) for x in input().strip().split()]
    for _ in range(n)
]

matrix_2 = [
    [int(x) for x in input().strip().split()]
    for _ in range(m)
]

# Умножение
new_matrix = [
    [
        0 for _ in range(k)
    ] for _ in range(n)
]

for i in range(n):
    for j in range(k):
        for t in range(m):
            new_matrix[i][j] += matrix_1[i][t] * matrix_2[t][j]

res = [
    [
        0 for _ in range(n)
    ] for _ in range(k)
]

# Транспортирование
for a in range(k):
    for b in range(n):
        res[a][b] = new_matrix[b][a]

for line in res:
    print(*line)
