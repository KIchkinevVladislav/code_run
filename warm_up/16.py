import math

a = int(input())
b = int(input())
c = int(input())

x = 3 * a + b - c

if x <= 0:
    print(0)
else:
    print(math.ceil(x / 3))
