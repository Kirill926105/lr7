def isCorrectRect(rect):
    try:
            (x1, y1), (x2, y2) = rect
            return x1 < x2 and y1 < y2
    except (TypeError, ValueError):
            return False