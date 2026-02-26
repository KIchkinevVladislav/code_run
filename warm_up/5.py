import math

a, b, c = input().split()
a, b, c = int(a), int(b), int(c)

d = b ** 2 - 4 * a * c

if d < 0:
    print(0)
elif d == 0:
    x = -b / (2 * a)
    print(1)
    print(round(x, 6))
else:
    sqrt_d = math.sqrt(d)
    x1 = (-b + sqrt_d) / (2 * a)
    x2 = (-b - sqrt_d) / (2 * a)
    print(2)
    print(*sorted([round(x1, 6), round(x2, 6)]))
