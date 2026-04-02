import matplotlib.pyplot as plt

def draw_heap_simple(arr, title):
    n = len(arr)
    if n == 0: return
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_title(title)
    
    # Розрахунок координат для вузлів дерева
    pos = {}
    def get_coords(idx, x, y, layer_width):
        if idx < n:
            pos[idx] = (x, y)
            left = 2 * idx + 1
            right = 2 * idx + 2
            get_coords(left, x - layer_width / 2, y - 1, layer_width / 2)
            get_coords(right, x + layer_width / 2, y - 1, layer_width / 2)

    get_coords(0, 0, 0, 8)

    # Малювання зв'язків та вузлів
    for i in range(n):
        x, y = pos[i]
        left = 2 * i + 1
        right = 2 * i + 2
        
        for child in [left, right]:
            if child < n:
                cx, cy = pos[child]
                ax.plot([x, cx], [y, cy], color='gray', zorder=1)
        
        # Малюємо коло вузла
        circle = plt.Circle((x, y), 0.3, color='skyblue', ec='black', zorder=2)
        ax.add_patch(circle)
        ax.text(x, y, str(arr[i]), ha='center', va='center', fontweight='bold')

    ax.set_aspect('equal')
    ax.axis('off')
    plt.show()

# Твій масив із завдання №3
my_array = [12, 5, 18, 2, 25, 7, 14, 9, 1, 10]

# Малюємо початковий стан
draw_heap_simple(my_array, "Початковий масив як дерево (Завдання 2)")

# Процедура з файлу (Max-Heapify)
def heapify(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

# Побудова купи
for i in range(len(my_array) // 2 - 1, -1, -1):
    heapify(my_array, len(my_array), i)

# Малюємо результат побудови купи
draw_heap_simple(my_array, "Масив після побудови купи (Max-Heap)")