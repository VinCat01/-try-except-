#Задание 5. Математические операции
#Попроси ввести два числа и операцию (+, -, *, /).
#Обработай:

#деление на ноль,
#неверный ввод числа,
#неизвестную операцию.

while True:
    try:
        a = float(input("Введите первое число: "))
        break
    except ValueError:
        print("Ошибка введите число")

while True:
    try:
        b = float(input("Введите второе число: "))
        break
    except ValueError:
        print("Ошибка введите число")

while True:
    znak = input("Введите знак операции (+, -, *, /): ")

    try:
        if znak == "+":
            print(a + b)
        elif znak == "-":
            print(a - b)
        elif znak == "*":
            print(a * b)
        elif znak == "/":
            print(a / b)
        else:
            raise ValueError("Неверная операция. Допустимы знаки: '+', '-', '*', '/'.")
        break
    except ZeroDivisionError:
        print("Ошибка! Деление на ноль")
    except ValueError as e:
        print(e)



