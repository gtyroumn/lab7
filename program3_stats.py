import csv
import matplotlib.pyplot as plt
import matplotlib
from datetime import date, datetime

matplotlib.rcParams['font.family'] = 'DejaVu Sans'

CSV_FILE = "employees.csv"


def calculate_age(birth_date_str):
    """Розраховує повну кількість років на поточну дату."""
    try:
        birth_date = datetime.strptime(birth_date_str, "%d.%m.%Y").date()
        today = date.today()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age
    except:
        return 0


def get_age_category(age):
    if age < 18:
        return "До 18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "Старше 70"


def main():
    # Читаємо CSV
    try:
        employees = []
        with open(CSV_FILE, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                employees.append(row)
        print("OK. Файл успішно прочитано!")
    except FileNotFoundError:
        print(f"Помилка: файл '{CSV_FILE}' не знайдено!")
        return
    except Exception as e:
        print(f"Помилка при відкритті CSV файлу: {e}")
        return

    # ─── 1. Підрахунок за статтю ──────────────────────────────────
    gender_counts = {"Жіноча": 0, "Чоловіча": 0}
    for emp in employees:
        gender = emp.get("Стать", "")
        if gender in gender_counts:
            gender_counts[gender] += 1

    print("\n--- Кількість за статтю ---")
    for gender, count in gender_counts.items():
        print(f"  {gender}: {count}")

    # Діаграма 1 — стать (кругова)
    fig1, ax1 = plt.subplots(figsize=(7, 5))
    ax1.pie(
        gender_counts.values(),
        labels=gender_counts.keys(),
        autopct="%1.1f%%",
        colors=["#FF9999", "#66B2FF"],
        startangle=90
    )
    ax1.set_title("Розподіл співробітників за статтю")
    plt.tight_layout()
    plt.savefig("chart1_gender.png", dpi=100)
    plt.show()
    print("Діаграма 1 збережена: chart1_gender.png")

    # ─── 2. Підрахунок за віковими категоріями ────────────────────
    age_categories = ["До 18", "18-45", "45-70", "Старше 70"]
    age_counts = {cat: 0 for cat in age_categories}

    for emp in employees:
        age = calculate_age(emp.get("Дата народження", ""))
        cat = get_age_category(age)
        age_counts[cat] += 1

    print("\n--- Кількість за віковими категоріями ---")
    for cat, count in age_counts.items():
        print(f"  {cat}: {count}")

    # Діаграма 2 — вікові категорії (стовпчаста)
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    bars = ax2.bar(age_counts.keys(), age_counts.values(),
                   color=["#FFD700", "#90EE90", "#87CEEB", "#DDA0DD"])
    ax2.set_title("Розподіл співробітників за віковими категоріями")
    ax2.set_xlabel("Вікова категорія")
    ax2.set_ylabel("Кількість осіб")
    for bar in bars:
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 str(int(bar.get_height())), ha='center', va='bottom')
    plt.tight_layout()
    plt.savefig("chart2_age.png", dpi=100)
    plt.show()
    print("Діаграма 2 збережена: chart2_age.png")

    # ─── 3. Підрахунок за статтю і віком ─────────────────────────
    gender_age = {
        "Жіноча":   {cat: 0 for cat in age_categories},
        "Чоловіча": {cat: 0 for cat in age_categories}
    }

    for emp in employees:
        gender = emp.get("Стать", "")
        age = calculate_age(emp.get("Дата народження", ""))
        cat = get_age_category(age)
        if gender in gender_age:
            gender_age[gender][cat] += 1

    print("\n--- Кількість за статтю і віком ---")
    for gender, cats in gender_age.items():
        print(f"  {gender}:")
        for cat, count in cats.items():
            print(f"    {cat}: {count}")

    # Діаграма 3 — стать і вік (групована стовпчаста)
    fig3, ax3 = plt.subplots(figsize=(10, 6))
    x = range(len(age_categories))
    width = 0.35

    female_vals = [gender_age["Жіноча"][cat] for cat in age_categories]
    male_vals = [gender_age["Чоловіча"][cat] for cat in age_categories]

    bars1 = ax3.bar([i - width/2 for i in x], female_vals, width,
                    label="Жіноча", color="#FF9999")
    bars2 = ax3.bar([i + width/2 for i in x], male_vals, width,
                    label="Чоловіча", color="#66B2FF")

    ax3.set_title("Розподіл за статтю і віковими категоріями")
    ax3.set_xlabel("Вікова категорія")
    ax3.set_ylabel("Кількість осіб")
    ax3.set_xticks(list(x))
    ax3.set_xticklabels(age_categories)
    ax3.legend()

    for bar in bars1:
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 str(int(bar.get_height())), ha='center', va='bottom', fontsize=9)
    for bar in bars2:
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 str(int(bar.get_height())), ha='center', va='bottom', fontsize=9)

    plt.tight_layout()
    plt.savefig("chart3_gender_age.png", dpi=100)
    plt.show()
    print("Діаграма 3 збережена: chart3_gender_age.png")


if __name__ == "__main__":
    main()