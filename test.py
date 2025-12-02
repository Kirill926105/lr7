from collision import intersectionAreaMultiRect, RectCorrectError

def input_rectangle(number):
    print(f"\nПРЯМОУГОЛЬНИК {number}")
    print("-"*30)
    
    try:
        print("Левый нижний угол:")
        x1 = float(input("  x1: "))
        y1 = float(input("  y1: "))
        
        print("Правый верхний угол:")
        x2 = float(input("  x2: "))
        y2 = float(input("  y2: "))
        
        # Проверка корректности
        if x1 >= x2 or y1 >= y2:
            print("Внимание: x1 должен быть < x2 и y1 < y2")
            print("   Попробуйте еще раз...")
            return input_rectangle(number)
            
        return [(x1, y1), (x2, y2)]
        
    except ValueError:
        print("Ошибка! Введите числа.")
        return input_rectangle(number)

def main():
    print("="*50)
    print("ЗАДАНИЕ 5: ПЛОЩАДЬ ПЕРЕСЕЧЕНИЯ НЕСКОЛЬКИХ ПРЯМОУГОЛЬНИКОВ")
    print("="*50)
    
    print("\nВведите количество прямоугольников:")
    try:
        n = int(input("Количество: "))
        if n <= 0:
            print("Количество должно быть больше 0!")
            return
    except ValueError:
        print("Ошибка! Введите целое число.")
        return
    
    rectangles = []
    print(f"\nТеперь введите координаты {n} прямоугольников:")
    
    for i in range(1, n + 1):
        rect = input_rectangle(i)
        rectangles.append(rect)
        print(f"Прямоугольник {i} добавлен: {rect}")
    
    print("\n" + "="*40)
    print("РАСЧЕТ ОБЩЕЙ ПЛОЩАДИ ПЕРЕСЕЧЕНИЯ")
    print("="*40)
    
    try:
        # Вычисляем площадь
        area = intersectionAreaMultiRect(rectangles)
        
        print(f"\nВВЕДЕННЫЕ ПРЯМОУГОЛЬНИКИ ({n} шт.):")
        for i, rect in enumerate(rectangles, 1):
            (x1, y1), (x2, y2) = rect
            print(f"  {i}. От ({x1:.2f}, {y1:.2f}) до ({x2:.2f}, {y2:.2f})")
        
        print("\nРАСЧЕТ:")
        if n > 0:
            # Находим общие границы
            x_left = max(rect[0][0] for rect in rectangles)
            y_bottom = max(rect[0][1] for rect in rectangles)
            x_right = min(rect[1][0] for rect in rectangles)
            y_top = min(rect[1][1] for rect in rectangles)
            
            print(f"  Общая левая граница: max(x1) = {x_left:.2f}")
            print(f"  Общая правая граница: min(x2) = {x_right:.2f}")
            print(f"  Общая нижняя граница: max(y1) = {y_bottom:.2f}")
            print(f"  Общая верхняя граница: min(y2) = {y_top:.2f}")
            
            if x_left >= x_right or y_bottom >= y_top:
                print("\n  НЕТ ОБЩЕГО ПЕРЕСЕЧЕНИЯ!")
                print("     Прямоугольники не имеют общей области")
            else:
                width = x_right - x_left
                height = y_top - y_bottom
                print(f"\n  Ширина общей области: {x_right:.2f} - {x_left:.2f} = {width:.2f}")
                print(f"  Высота общей области: {y_top:.2f} - {y_bottom:.2f} = {height:.2f}")
        
        print(f"\nИТОГОВАЯ ПЛОЩАДЬ ПЕРЕСЕЧЕНИЯ: {area:.2f}")
        
    except RectCorrectError as e:
        print(f"\nОШИБКА: {e}")
        print("Один из прямоугольников некорректен!")

if __name__ == "__main__":
    main()