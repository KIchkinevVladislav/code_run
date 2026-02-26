n = int(input())

for _ in range(n):
    m = int(input())
    lst = list(map(int, input().split()))
    lst.sort()

    res = lst[0] ^ lst[1]

    for i in range(m - 1):
        now = lst[i] ^ lst[i + 1]
        res = min(res, now)
    print(res)
