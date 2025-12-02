from collision import intersectionAreaRect, isCollisionRect, RectCorrectError

def input_rectangle(number):
    print(f"\n{'='*40}")
    print(f"ВВОД ПРЯМОУГОЛЬНИКА {number}")
    print('='*40)
    
    try:
        print("Левый нижний угол:")
        x1 = float(input("  x1: "))
        y1 = float(input("  y1: "))
        
        print("\nПравый верхний угол:")
        x2 = float(input("  x2: "))
        y2 = float(input("  y2: "))
        
        return [(x1, y1), (x2, y2)]
    except ValueError:
        print("Ошибка! Введите числа.")
        return input_rectangle(number)

def main():
    print("="*50)
    print("ЗАДАНИЕ 4: ВЫЧИСЛЕНИЕ ПЛОЩАДИ ПЕРЕСЕЧЕНИЯ")
    print("="*50)
    
    print("\nВычисление площади пересечения двух прямоугольников")
    print("   Если прямоугольники не пересекаются, площадь = 0")
    
    # Ввод
    rect1 = input_rectangle(1)
    rect2 = input_rectangle(2)
    
    print("\n" + "="*40)
    print("РАСЧЕТ И РЕЗУЛЬТАТ")
    print("="*40)
    
    try:
        # Проверяем пересекаются ли
        intersect = isCollisionRect(rect1, rect2)
        
        print(f"\nАНАЛИЗ:")
        print(f"Прямоугольник 1: {rect1}")
        print(f"Прямоугольник 2: {rect2}")
        
        if intersect:
            print("Прямоугольники пересекаются")
            
            # Вычисляем площадь
            area = intersectionAreaRect(rect1, rect2)
            
            # Детальный расчет
            (x1, y1), (x2, y2) = rect1
            (x3, y3), (x4, y4) = rect2
            
            print("\nДЕТАЛЬНЫЙ РАСЧЕТ:")
            print(f"   Область пересечения по X: от max({x1}, {x3}) до min({x2}, {x4})")
            print(f"   Область пересечения по Y: от max({y1}, {y3}) до min({y2}, {y4})")
            
            x_left = max(x1, x3)
            x_right = min(x2, x4)
            y_bottom = max(y1, y3)
            y_top = min(y2, y4)
            
            width = x_right - x_left
            height = y_top - y_bottom
            
            print(f"\n   Ширина пересечения: {x_right} - {x_left} = {width:.2f}")
            print(f"   Высота пересечения: {y_top} - {y_bottom} = {height:.2f}")
            print(f"   Площадь: {width:.2f} × {height:.2f} = {area:.2f}")
            
            print(f"\nИТОГОВАЯ ПЛОЩАДЬ ПЕРЕСЕЧЕНИЯ: {area:.2f}")
            
        else:
            print("Прямоугольники НЕ пересекаются")
            print("ПЛОЩАДЬ ПЕРЕСЕЧЕНИЯ: 0.00")
            
    except RectCorrectError as e:
        print(f"\nОШИБКА: {e}")
        print("Проверьте корректность введенных координат.")

if __name__ == "__main__":
    main()