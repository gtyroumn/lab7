import csv
import random
from faker import Faker
from datetime import date

fake = Faker(locale='uk_UA')

# ─── Словники по батькові ─────────────────────────────────────────
male_patronymics = [
    "Олександрович", "Іванович", "Миколайович", "Петрович", "Васильович",
    "Андрійович", "Сергійович", "Михайлович", "Олексійович", "Юрійович",
    "Володимирович", "Дмитрович", "Ігорович", "Павлович", "Романович",
    "Тарасович", "Богданович", "Євгенович", "Максимович", "Степанович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Миколаївна", "Петрівна", "Василівна",
    "Андріївна", "Сергіївна", "Михайлівна", "Олексіївна", "Юріївна",
    "Володимирівна", "Дмитрівна", "Ігорівна", "Павлівна", "Романівна",
    "Тарасівна", "Богданівна", "Євгенівна", "Максимівна", "Степанівна"
]

# ─── Посади ───────────────────────────────────────────────────────
positions = [
    "Менеджер", "Розробник", "Аналітик", "Бухгалтер", "Директор",
    "Маркетолог", "Дизайнер", "Юрист", "Економіст", "Програміст",
    "Тестувальник", "Адміністратор", "Консультант", "Інженер", "Технолог"
]


def generate_employee(gender):
    """Генерує одного співробітника вказаної статі."""
    if gender == "Жіноча":
        last_name = fake.last_name_female()
        first_name = fake.first_name_female()
        patronymic = random.choice(female_patronymics)
    else:
        last_name = fake.last_name_male()
        first_name = fake.first_name_male()
        patronymic = random.choice(male_patronymics)

    birth_date = fake.date_of_birth(minimum_age=13, maximum_age=78)
    # Обмежуємо роки 1946-2011
    while birth_date.year < 1946 or birth_date.year > 2011:
        birth_date = fake.date_of_birth(minimum_age=13, maximum_age=78)

    return {
        "Прізвище": last_name,
        "Ім'я": first_name,
        "По батькові": patronymic,
        "Стать": gender,
        "Дата народження": birth_date.strftime("%d.%m.%Y"),
        "Посада": random.choice(positions),
        "Місто проживання": fake.city(),
        "Адреса проживання": fake.address().replace("\n", ", "),
        "Телефон": fake.phone_number(),
        "Email": fake.email()
    }


def main():
    total = 500
    female_count = int(total * 0.4)  # 40% жіночої
    male_count = total - female_count  # 60% чоловічої

    # Генеруємо записи
    employees = []
    for _ in range(female_count):
        employees.append(generate_employee("Жіноча"))
    for _ in range(male_count):
        employees.append(generate_employee("Чоловіча"))

    # Перемішуємо в довільному порядку
    random.shuffle(employees)

    # Записуємо в CSV
    filename = "employees.csv"
    fieldnames = ["Прізвище", "Ім'я", "По батькові", "Стать",
                  "Дата народження", "Посада", "Місто проживання",
                  "Адреса проживання", "Телефон", "Email"]

    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)

    print(f"OK. Файл '{filename}' створено успішно!")
    print(f"Всього записів: {len(employees)}")
    print(f"Жіночої статі: {female_count} ({female_count/total*100:.0f}%)")
    print(f"Чоловічої статі: {male_count} ({male_count/total*100:.0f}%)")


if __name__ == "__main__":
    main()