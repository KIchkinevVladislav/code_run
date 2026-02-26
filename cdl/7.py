n = int(input())

somebody = set()
every = set()

for i in range(n):
    m = int(input())

    languages = {input() for i in range(m)}

    somebody |= languages

    if i == 0:
        every = languages.copy()
    else:
        every &= languages

print(len(every))
print(*every, sep='\n')

print(len(somebody))
print(*somebody, sep='\n')
