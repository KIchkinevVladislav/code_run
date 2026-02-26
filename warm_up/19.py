import sys

lst = [line for line in sys.stdin]

a, b, c = int(lst[0]), int(lst[1]), int(lst[2])
d, e = int(lst[-2]), int(lst[-1])

if (a <= d and b <= e) or (a <= e and b <= d) or \
   (a <= d and c <= e) or (a <= e and c <= d) or \
   (b <= d and c <= e) or (b <= e and c <= d):
    print("YES")
else:
    print("NO")
