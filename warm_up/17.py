n, m, b = input().split()

n, m, b = int(n), int(m), int(b)

cor = [
    input().split()
    for _ in range(b)
]

map_ = [
    [0 for _ in range(m)]
    for _ in range(n)
]


if cor:
    for i in cor:
        map_[int(i[0]) - 1][int(i[1]) - 1] = "*"

    for i in range(n):
        for j in range(m):
            if map_[i][j] == "*":
                # Подсчет вокруг
                # сверху
                if i != 0:
                    if map_[i - 1][j] != "*":
                        map_[i - 1][j] += 1
                    if j != 0 and map_[i - 1][j - 1] != "*":
                        map_[i - 1][j - 1] += 1
                    if j != m - 1 and map_[i - 1][j + 1] != "*":
                        map_[i - 1][j + 1] += 1

                # Cнизу
                if i != n - 1:
                    if map_[i + 1][j] != "*":
                        map_[i + 1][j] += 1
                    if j != 0 and map_[i + 1][j - 1] != "*":
                        map_[i + 1][j - 1] += 1
                    if j != m - 1 and map_[i + 1][j + 1] != "*":
                        map_[i + 1][j + 1] += 1

                # Бока
                if j != 0:
                    if map_[i][j - 1] != "*":
                        map_[i][j - 1] += 1
                if j != m - 1:
                    if map_[i][j + 1] != "*":
                        map_[i][j + 1] += 1

for line in map_:
    print(*line)
