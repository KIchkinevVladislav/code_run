n = int(input())

dict_ = {}

for _ in range(n):
    k, v = input().strip().split()
    dict_[k] = v
    dict_[v] = k

print(
    dict_[input()]
)
