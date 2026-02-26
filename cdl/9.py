import heapq
from collections import defaultdict

n = int(input())
tasks = defaultdict(list)

for _ in range(n):
    d, w = map(int, input().split())
    tasks[d].append(w)

heap = []
total_stress = 0

for day in range(1, 200001):
    for stress in tasks[day]:
        heapq.heappush(heap, stress)

    while len(heap) > day:
        total_stress += heapq.heappop(heap)

print(total_stress)


# from collections import defaultdict
#
# n = int(input())
#
# days_stress = defaultdict(list)
#
# for _ in range(n):
#     d, w = map(int, input().split())
#     days_stress[d].append(w)
#
# empty_days = 0
# stress_lst = []
#
# list_for_process = list(days_stress.keys())[::-1]
# next_day = list_for_process[0] + 1
#
# for correct_day in list_for_process:
#
#     # Есть ли пустые дни
#     if correct_day + 1 != next_day:
#         empty_days += next_day - correct_day - 1
#
#     # Если есть свободные дни, то выполним самые стрессовые задачи, которые раньше
#     while empty_days > 0 and stress_lst:
#         stress_lst.pop()
#         empty_days -= 1
#
#     # Заполяем стресс
#     # Решаем выполнять ли затачу текущего дня или выполнить будущие с большим стрессом
#     stress_lst.extend(days_stress[correct_day])
#     stress_lst.sort()
#
#     stress_lst.pop() if stress_lst else None
#
#     next_day = correct_day
#
# print(sum(stress_lst))

#
# from collections import defaultdict
#
# n = int(input())
#
# days_stress = defaultdict(list)
#
# for _ in range(n):
#     d, w = map(int, input().split())
#     days_stress[d].append(w)
#
# empty_days = 0
# stress_lst = []
#
# list_for_process = list(days_stress.keys())
#
# res = 0
#
# for correct_day in list_for_process:
#
#     stress_lst.extend(days_stress[correct_day])
#     stress_lst.sort(reverse=True)
#
#     while correct_day < len(stress_lst):
#         res += stress_lst.pop() if stress_lst else 0
#
# print(res)
