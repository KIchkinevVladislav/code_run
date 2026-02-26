n, m = input().strip().split()
n, m = int(n), int(m)


def get_nod(
        one: int,
        two: int,
):
    x = one % two

    return get_nod(two, x) if x != 0 else two


nod = get_nod(max(n, m), min(n, m))

print(
    *[
        nod,
        int((abs((n * m)) / nod))
    ]
)
