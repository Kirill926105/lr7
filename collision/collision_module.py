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