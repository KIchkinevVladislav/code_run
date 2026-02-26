lst = list(map(int, input().split()))

lst.sort()

option1 = lst[-3:]
option2 = [lst[0], lst[1], lst[-1]]

prod1 = option1[0] * option1[1] * option1[2]
prod2 = option2[0] * option2[1] * option2[2]

if prod1 >= prod2:
    print(*option1)
else:
    print(*option2)