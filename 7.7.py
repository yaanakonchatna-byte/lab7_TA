import time
import random
import matplotlib.pyplot as plt

# Ітеративна версія heapify, щоб не було помилок на мільйонах елементів
def max_heapify(A, n, i):
    while True:
        l = 2 * i + 1
        r = 2 * i + 2
        largest = i
        if l < n and A[l] > A[largest]:
            largest = l
        if r < n and A[r] > A[largest]:
            largest = r
        if largest != i:
            A[i], A[largest] = A[largest], A[i]
            i = largest
        else:
            break

def build_max_heap(A):
    n = len(A)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(A, n, i)

def heapsort(A):
    n = len(A)
    build_max_heap(A)
    for i in range(n - 1, 0, -1):
        A[0], A[i] = A[i], A[0]
        max_heapify(A, i, 0)

def get_execution_time(arr):
    start = time.time()
    heapsort(arr)
    return time.time() - start

# Збільшені розміри для отримання часу в секундах
# Якщо буде занадто довго, зменш останнє число (наприклад, до 2 000 000)
sizes = [100000, 300000, 600000, 900000, 1200000, 1500000, 1800000]

best_case = []
avg_case = []
worst_case = []

print("Виконую заміри для великих масивів. Зачекайте...")

for n in sizes:
    # Середній випадок
    arr_avg = [random.randint(0, n) for _ in range(n)]
    t_avg = get_execution_time(arr_avg)
    avg_case.append(t_avg)
    
    # Найкращий (вже відсортований)
    arr_best = list(range(n))
    best_case.append(get_execution_time(arr_best))
    
    # Найгірший (зворотний)
    arr_worst = list(range(n, 0, -1))
    worst_case.append(get_execution_time(arr_worst))
    
    print(f"Розмір {n} оброблено. Поточний час (середній): {t_avg:.2f} сек.")

# Вивід таблиці
print("\nТаблиця результатів:")
print(f"{'Розмір':>10} | {'Найкращий':>10} | {'Середній':>10} | {'Найгірший':>10}")
for i in range(len(sizes)):
    print(f"{sizes[i]:10} | {best_case[i]:10.4f} | {avg_case[i]:10.4f} | {worst_case[i]:10.4f}")

# Побудова графіків
plt.figure(figsize=(10, 6))
plt.plot(sizes, best_case, 'o-', label='Найкращий випадок')
plt.plot(sizes, avg_case, 's-', label='Середній випадок')
plt.plot(sizes, worst_case, '^-', label='Найгірший випадок')
plt.title('Практична складність Heapsort (великі дані)')
plt.xlabel('Кількість елементів (n)')
plt.ylabel('Час виконання (секунди)')
plt.legend()
plt.grid(True)
plt.show()