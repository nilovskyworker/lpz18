print("=== Задание 1 ===")

phones = [3421, 8973, 4521, 6734, 9012, 5678, 1234, 7890, 3456, 6789, 4321, 8765]
my_imei = 5678

def linear_search(arr, target):
    for i in range(len(arr)):
        print(f"  Проверяю элемент [{i}] = {arr[i]}")
        if arr[i] == target:
            print(f"  НАШЁЛ! это индекс {i}")
            return i
    return -1

idx = linear_search(phones, my_imei)
print(f"Итог: индекс {idx}")

print()

print("=== Задание 2 ===")

max_questions = 10
print(f"Максимум вопросов для 1-1000: {max_questions}")

print()

print("=== Задание 3 ===")

times = [45, 15, 60, 30, 10, 90, 25, 50, 35, 20, 55, 40, 70, 5, 80]

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    comparisons = 0
    swaps = 0
    for i in range(n):
        for j in range(n - 1 - i):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
        print(f"  Шаг {i+1}: {a}")
    print(f"  Всего сравнений: {comparisons}, обменов: {swaps}")
    return a

print("Пузырёк:")
bubble_sort(times)

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    print(f"  pivot={pivot}: {left} + {middle} + {right}")
    return quick_sort(left) + middle + quick_sort(right)

print("\nБыстрая сортировка:")
qs = quick_sort(times)
print(f"  Результат: {qs}")

print()

print("=== Задание 4 ===")

suspects = [
    {"name": "Иван Петров", "height": 180, "drink": "чай", "glasses": False},
    {"name": "Анна Сидорова", "height": 165, "drink": "кофе", "glasses": True},
    {"name": "Петр Иванов", "height": 175, "drink": "кофе", "glasses": False},
    {"name": "Мария Кузнецова", "height": 170, "drink": "кофе", "glasses": False},
    {"name": "Ольга Смирнова", "height": 168, "drink": "чай", "glasses": True},
    {"name": "Дмитрий Васильев", "height": 185, "drink": "кофе", "glasses": False},
    {"name": "Елена Попова", "height": 172, "drink": "чай", "glasses": False},
    {"name": "Алексей Соколов", "height": 178, "drink": "кофе", "glasses": True},
]

step1 = list(filter(lambda s: s["height"] > 170, suspects))
print("Рост > 170:", [s["name"] for s in step1])

step2 = list(filter(lambda s: s["drink"] == "кофе", step1))
print("+ Любит кофе:", [s["name"] for s in step2])

step3 = list(filter(lambda s: not s["glasses"], step2))
print("+ Без очков:", [s["name"] for s in step3])

print()

print("=== Задание 5 ===")

products = [
    {"name": "Ноутбук", "price": 50000, "sales": 150},
    {"name": "Мышь", "price": 1500, "sales": 800},
    {"name": "Клавиатура", "price": 3000, "sales": 400},
    {"name": "Монитор", "price": 20000, "sales": 100},
    {"name": "Наушники", "price": 5000, "sales": 600},
    {"name": "Коврик", "price": 800, "sales": 1200},
    {"name": "Веб-камера", "price": 4000, "sales": 250},
    {"name": "Микрофон", "price": 6000, "sales": 180},
]

by_sales = sorted(products, key=lambda p: p["sales"], reverse=True)
print("По продажам:")
for p in by_sales:
    print(f"  {p['name']}: {p['sales']} продаж")
print(f"  Самый популярный: {by_sales[0]['name']}")

by_price = sorted(products, key=lambda p: p["price"])
print("\nПо цене:")
for p in by_price:
    print(f"  {p['name']}: {p['price']} руб")
print(f"  Самый дешёвый: {by_price[0]['name']}")
print(f"  Самый дорогой: {by_price[-1]['name']}")

prices = sorted([p["price"] for p in products])

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    steps = 0
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        print(f"  Шаг {steps}: проверяю индекс {mid} значение {arr[mid]}")
        if arr[mid] == target:
            print(f"  Нашёл за {steps} шагов!")
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print("\nБинарный поиск цены 5000:")
binary_search(prices, 5000)

print()

print("=== Задание 6 ===")

print("""
Таблица сравнения:

Алгоритм          | Сложность  | Для 10 млн  | Плюсы
Линейный поиск    | O(n)       | 10 млн опер | Простой, не требует сортировки
Бинарный поиск    | O(log n)   | ~24 опер    | Очень быстрый но данные должны быть отсортированы
Пузырёк           | O(n^2)     | 10^14 опер  | Проще некуда, но ооочень медленный
Быстрая сортировка| O(n log n) | ~2*10^8 опер| Быстрый, работает на месте
sorted()          | O(n log n) | ~2*10^8 опер| Встроенный, оптимизирован на C

Дополнительно:
- Сортировка вставками — берём элемент и вставляем в нужное место в отсортированной части
- Сортировка слиянием — делим пополам, сортируем каждую часть и сливаем
- Интерполяционный поиск — как бинарный но ищем не по середине а пропорционально
- Поиск в ширину/глубину — для графов (например поиск маршрута в метро)
""")

print("=== Бонус: Алгоритм «Театральный поиск» ===")

print("""
Название: Театральный поиск (Row-and-Seat Search)

Ситуация: В театре полная темнота, все зрители сидят на местах.
Нужно найти человека по номеру ряда и места, но подсветить можно только
телефоном, и он светит слабо.

Пошагово:
1. Идёшь по проходу до середины зала (деление пополам — бинарный по рядам)
2. Считаешь ряды наощупь (на каждом кресле есть номер)
3. Когда нашёл ряд, идёшь вдоль него, считая кресла (линейный поиск)
4. Если ряд слишком длинный, можно прикинуть визуально где примерно
   середина и начать оттуда

Сложность: O(log N + M) где N — количество рядов, M — мест в ряду
(гибрид бинарного и линейного поиска)
""")