def max_heapify(A, n, i):
    """Підтримка властивості макс-купи"""
    l = 2 * i + 1
    r = 2 * i + 2
    largest = i

    if l < n and A[l] > A[largest]:
        largest = l

    if r < n and A[r] > A[largest]:
        largest = r

    if largest != i:
        A[i], A[largest] = A[largest], A[i]
        max_heapify(A, n, largest)

def build_max_heap(A):
    """Побудова купи з довільного масиву"""
    n = len(A)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(A, n, i)

def heapsort(A):
    """Основна процедура сортування"""
    n = len(A)
    # 1. Створюємо купу
    build_max_heap(A)
    
    # 2. Вилучаємо елементи по одному
    for i in range(n - 1, 0, -1):
        # Переносимо поточний корінь у кінець
        A[0], A[i] = A[i], A[0]
        # Відновлюємо властивість купи для зменшеного масиву
        max_heapify(A, i, 0)
    return A