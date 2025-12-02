Лабораторная работа №10

Пакет для работы с прямоугольниками collision

Что сделано:

Создан пакет collision с 4 функциями:

isCorrectRect() - проверка корректности прямоугольника

isCollisionRect() - проверка пересечения двух прямоугольников

intersectionAreaRect() - площадь пересечения двух прямоугольников

intersectionAreaMultiRect() - площадь пересечения нескольких прямоугольников

Все функции работают по ТЗ:

Принимают данные в формате [(x1, y1), (x2, y2)]

Проверяют корректность входных данных

Вызывают исключения при ошибках

Возвращают понятные результаты

Содержание пакета collision
__init__.py
python
class RectCorrectError(ValueError):
    """Исключение для некорректных прямоугольников"""
    pass

from .collision_module import (
    isCorrectRect,
    isCollisionRect,
    intersectionAreaRect,
    intersectionAreaMultiRect
)
collision_module.py - 4 функции:
1. Проверка корректности:

python
isCorrectRect([(-3.4, 1), (9.2, 10)])  # True
isCorrectRect([(-7, 9), (3, 6)])       # False
2. Проверка пересечения:

python
isCollisionRect([(-3.4, 1), (9.2, 10)], [(-7.4, 0), (13.2, 12)])  # True
isCollisionRect([(1, 1), (2, 2)], [(3, 0), (13, 1)])              # False
3. Площадь пересечения двух:

python
intersectionAreaRect([(-3, 1), (9, 10)], [(-7, 0), (13, 12)])  # ≈132.0
4. Площадь пересечения нескольких:

python
rectangles = [
    [(-3, 1), (9, 10)],
    [(-7, 0), (13, 12)],
    [(0, 0), (5, 5)]
]
intersectionAreaMultiRect(rectangles)  # 9.0
🚀 Как использовать
1. Импортировать функции:
python
from collision import (
    isCorrectRect,
    isCollisionRect,
    intersectionAreaRect,
    intersectionAreaMultiRect,
    RectCorrectError
)
2. Запустить демонстрацию:
bash
python main.py
3. Файл main.py содержит:
Примеры использования всех 4 функций

Демонстрацию работы с корректными данными

Примеры обработки ошибок

Показаны все случаи из ТЗ

Обработка ошибок
При некорректных данных функции вызывают исключения:

python
# Пример ошибки:
try:
    isCollisionRect([(1, 1), (2, 2)], [(3, 17), (13, 1)])
except RectCorrectError as e:
    print(f"Ошибка: {e}")  # "1й прямоугольник некоректный"

