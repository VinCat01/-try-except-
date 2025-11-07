#Задание 8. Деление внутри функции
#Напиши функцию safe_divide(a, b), которая делит a на b.
#Обработай возможные ошибки и возвращай либо результат, либо строку с объяснением ошибки.

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return ("Не дели на ноль, идиот!!!")


try:
    num_1 = int(input("Введите первое число: "))
    num_2 = int(input("Введите второе число: "))
    print(safe_divide(num_1, num_2))
except ValueError:
    print("Неверный тип данных")

