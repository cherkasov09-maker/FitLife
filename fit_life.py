user_name = input("Добрый день, как Вас зовут? : ")
user_age = int(input("Сколько вам лет? : "))
user_weight = float(
    input("Сколько Вы весите (в кг)? (например 74.5) : ")
    )
user_height = float(
    input("Какой у Вас рост в метрах? (например 1.75) : ")
    )

bmi = round(user_weight / (user_height ** 2), 1)
water_needed = round(float(user_weight * 0.03), 1)

print(f"Привет, {user_name}!")
print("Добро пожаловать в Фитнес-трекер FitLife.")
print(
    f"Тебе {user_age} лет/года и твой Индекс Массы Тела равен: {bmi}."
    )
print(f"Твоя суточная норма воды равна: {water_needed} литров.")
print("Расчет окончен. Будьте здоровы!")
