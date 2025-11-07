#Задание 7. Словарь и ключ
#Создай словарь с 3 ключами.
#Попроси пользователя ввести ключ для доступа.
#Обработай KeyError, если ключа нет в словаре.

user_dict = {
    "name" : "Ku4eraviy",
    "age" : 20,
    "password" : "12345"
}
user_input = input("Enter key(name, age, password ): ")
try:
    print(user_dict[user_input])
except KeyError:
    print("Ну ты и дэбил!!!!")