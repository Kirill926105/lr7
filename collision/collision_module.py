def isCorrectRect(rect):
    try:
            (x1, y1), (x2, y2) = rect
            return x1 < x2 and y1 < y2
    except (TypeError, ValueError):
            return False

def isCollisionRect(rect1, rect2):
    from . import RectCorrectError
    
    # Проверка корректности
    if not isCorrectRect(rect1):
        raise RectCorrectError("1й прямоугольник некоректный")
    if not isCorrectRect(rect2):
        raise RectCorrectError("2й прямоугольник некоректный")
    
    # Координаты
    (ax1, ay1), (ax2, ay2) = rect1
    (bx1, by1), (bx2, by2) = rect2
    
    # Проверка пересечения
    # Прямоугольники НЕ пересекаются если:
    # один полностью слева/справа/сверху/снизу от другого
    if ax2 <= bx1 or bx2 <= ax1 or ay2 <= by1 or by2 <= ay1:
        return False
    return True

def intersectionAreaRect(rect1, rect2):
    from . import RectCorrectError
    
    if not isCorrectRect(rect1):
        raise RectCorrectError("1й прямоугольник некоректный")
    if not isCorrectRect(rect2):
        raise RectCorrectError("2й прямоугольник некоректный")
    
    if not isCollisionRect(rect1, rect2):
        return 0
    
    (ax1, ay1), (ax2, ay2) = rect1
    (bx1, by1), (bx2, by2) = rect2
    
    x_left = max(ax1, bx1)
    x_right = min(ax2, bx2)
    y_bottom = max(ay1, by1)
    y_top = min(ay2, by2)
    
    return (x_right - x_left) * (y_top - y_bottom)

def intersectionAreaMultiRect(rectangles):
    from . import RectCorrectError
    
    # Если список пустой
    if not rectangles:
        return 0
    
    # Проверка всех прямоугольников на корректность
    for i, rect in enumerate(rectangles, 1):
        if not isCorrectRect(rect):
            raise RectCorrectError(f"Прямоугольник {i} некоректный")
    
    # Находим общее пересечение всех прямоугольников
    # 1. Левая граница - максимальная из всех левых границ
    x_left = max(rect[0][0] for rect in rectangles)
    # 2. Правая граница - минимальная из всех правых границ  
    x_right = min(rect[1][0] for rect in rectangles)
    # 3. Нижняя граница - максимальная из всех нижних границ
    y_bottom = max(rect[0][1] for rect in rectangles)
    # 4. Верхняя граница - минимальная из всех верхних границ
    y_top = min(rect[1][1] for rect in rectangles)
    
    # Если нет общего пересечения
    if x_left >= x_right or y_bottom >= y_top:
        return 0
    
    # Вычисляем площадь общего пересечения
    width = x_right - x_left
    height = y_top - y_bottom
    
    return width * height