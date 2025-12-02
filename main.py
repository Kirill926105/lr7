from collision import (
    isCorrectRect,
    isCollisionRect,
    intersectionAreaRect,
    intersectionAreaMultiRect,
    RectCorrectError
)

def main():
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ ПАКЕТА COLLISION")
    print("=" * 50)
    
    # Примеры из ТЗ для каждой функции
    
    print("\n1. isCorrectRect - примеры из задания 2:")
    print(f"   isCorrectRect([(-3.4, 1), (9.2, 10)]) = {isCorrectRect([(-3.4, 1), (9.2, 10)])}")
    print(f"   isCorrectRect([(-7, 9), (3, 6)]) = {isCorrectRect([(-7, 9), (3, 6)])}")
    
    print("\n2. isCollisionRect - примеры из задания 3:")
    # Пример 1: пересекаются
    rect1 = [(-3.4, 1), (9.2, 10)]
    rect2 = [(-7.4, 0), (13.2, 12)]
    print(f"   isCollisionRect([(-3.4, 1), (9.2, 10)], [(-7.4, 0), (13.2, 12)]) = {isCollisionRect(rect1, rect2)}")
    
    # Пример 2: не пересекаются
    rect3 = [(1, 1), (2, 2)]
    rect4 = [(3, 0), (13, 1)]
    print(f"   isCollisionRect([(1, 1), (2, 2)], [(3, 0), (13, 1)]) = {isCollisionRect(rect3, rect4)}")
    
    # Пример 3: ошибка (некорректный прямоугольник)
    print("   isCollisionRect([(1, 1), (2, 2)], [(3, 17), (13, 1)]) - должна вызвать ошибку:")
    try:
        isCollisionRect([(1, 1), (2, 2)], [(3, 17), (13, 1)])
    except RectCorrectError as e:
        print(f"   Поймана ошибка: {e}")
    
    print("\n3. intersectionAreaRect - примеры из задания 4:")
    # Пример 1: площадь пересечения
    rect5 = [(-3, 1), (9, 10)]
    rect6 = [(-7, 0), (13, 12)]
    area1 = intersectionAreaRect(rect5, rect6)
    print(f"   intersectionAreaRect([(-3, 1), (9, 10)], [(-7, 0), (13, 12)]) = {area1:.2f}")
    
    # Пример 2: не пересекаются
    area2 = intersectionAreaRect(rect3, rect4)
    print(f"   intersectionAreaRect([(1, 1), (2, 2)], [(3, 0), (13, 1)]) = {area2}")
    
    # Пример 3: ошибка
    print("   intersectionAreaRect([(1, 1), (2, 2)], [(3, 17), (13, 1)]) - должна вызвать ошибку:")
    try:
        intersectionAreaRect([(1, 1), (2, 2)], [(3, 17), (13, 1)])
    except Exception as e:
        print(f"   Поймана ошибка: {type(e).__name__}: {e}")
    
    print("\n4. intersectionAreaMultiRect - примеры из задания 5:")
    rectangles = [
        [(-3, 1), (9, 10)],
        [(-7, 0), (13, 12)],
        [(0, 0), (5, 5)],
        [(2, 2), (7, 7)]
    ]
    total = intersectionAreaMultiRect(rectangles)
    print(f"   intersectionAreaMultiRect(4 прямоугольников) = {total:.2f}")
    
    print("\n" + "=" * 50)
    print("ВСЕ ПРИМЕРЫ ИЗ ТЗ ПРОДЕМОНСТРИРОВАНЫ")
    print("=" * 50)

if __name__ == "__main__":
    main()