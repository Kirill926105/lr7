# test.py
from collision import isCollisionRect, RectCorrectError

print("=== ТЕСТ ЗАДАНИЯ 3 ===")

# Тест 1: Пересекаются
rect1 = [(-3.4, 1), (9.2, 10)]
rect2 = [(-7.4, 0), (13.2, 12)]
print(f"1. Пересекаются ли {rect1} и {rect2}:")
print(f"   Результат: {isCollisionRect(rect1, rect2)} (ожидается: True)")

# Тест 2: Не пересекаются
rect3 = [(1, 1), (2, 2)]
rect4 = [(3, 0), (13, 1)]
print(f"\n2. Пересекаются ли {rect3} и {rect4}:")
print(f"   Результат: {isCollisionRect(rect3, rect4)} (ожидается: False)")

# Тест 3: Ошибка (некорректный прямоугольник)
rect5 = [(1, 1), (2, 2)]
rect6 = [(3, 17), (13, 1)]  # y1 > y2 - некорректно
print(f"\n3. Тест ошибки с {rect6}:")
try:
    isCollisionRect(rect5, rect6)
    print("Ошибка не вызвана!")
except RectCorrectError as e:
    print(f"Ошибка поймана: {e}")