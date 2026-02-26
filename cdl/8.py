n = int(input())
n_colors = list(map(int, input().split()))

m = int(input())
m_colors = list(map(int, input().split()))

best = [n_colors[0], m_colors[0]]
min_diff = abs(n_colors[0] - m_colors[0])

i = 0
j = 0

while i < n and j < m:
    current_diff = abs(n_colors[i] - m_colors[j])

    if current_diff < min_diff:
        min_diff = current_diff
        best = [n_colors[i], m_colors[j]]

    if current_diff == 0:
        break

    if n_colors[i] < m_colors[j]:
        i += 1
    else:
        j += 1

print(*best)
