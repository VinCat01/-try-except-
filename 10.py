#Задание 10. Обработка нескольких исключений
#Напиши программу, которая
#Просит ввести число,
#Делит 100 на это число,
#Преобразует результат в int.
#Обработай исключения:
#ZeroDivisionError
#ValueError
#Выведи понятные сообщения для каждого случая.

hangred = 100

try:
    user_num = input("Введите число: ")
    result = hangred / float(user_num)
    print(int(result))
except ValueError:
    print("Идиота кусок! Буква это не число!")
except ZeroDivisionError:
    print("(куча мата), не дели на ноль!")
