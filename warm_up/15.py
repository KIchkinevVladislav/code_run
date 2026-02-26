import sys

lst = []

def solution():
    if all(x == y for x, y in zip(lst, lst[1:])):
        return "CONSTANT"

    if all(x < y for x, y in zip(lst, lst[1:])):
        return "ASCENDING"

    if all(x > y for x, y in zip(lst, lst[1:])):
        return "DESCENDING"

    if all(x <= y for x, y in zip(lst, lst[1:])):
        return "WEAKLY ASCENDING"

    if all(x >= y for x, y in zip(lst, lst[1:])):
        return "WEAKLY DESCENDING"

    return "RANDOM"


for line in sys.stdin:
    if line.strip() == "-2000000000":
        break

    lst.append(int(line))

print(solution())
