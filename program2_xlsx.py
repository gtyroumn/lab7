import csv
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import date, datetime

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"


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
    """Повертає категорію за віком."""
    if age < 18:
        return "younger_18"
    elif age <= 45:
        return "18-45"
    elif age <= 70:
        return "45-70"
    else:
        return "older_70"


def style_header(ws, row, columns):
    """Стилізує заголовок таблиці."""
    fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    font = Font(bold=True, color="FFFFFF")
    for col, value in enumerate(columns, 1):
        cell = ws.cell(row=row, column=col, value=value)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center")


def main():
    # Читаємо CSV
    try:
        employees = []
        with open(CSV_FILE, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                employees.append(row)
    except FileNotFoundError:
        print(f"Помилка: файл '{CSV_FILE}' не знайдено!")
        return
    except Exception as e:
        print(f"Помилка при відкритті CSV файлу: {e}")
        return

    # Створюємо XLSX
    try:
        wb = openpyxl.Workbook()

        # ─── Аркуш "all" ──────────────────────────────────────────
        ws_all = wb.active
        ws_all.title = "all"

        all_columns = ["Прізвище", "Ім'я", "По батькові", "Стать",
                       "Дата народження", "Посада", "Місто проживання",
                       "Адреса проживання", "Телефон", "Email"]
        style_header(ws_all, 1, all_columns)

        for emp in employees:
            ws_all.append([emp.get(col, "") for col in all_columns])

        # Авторозмір колонок
        for col in ws_all.columns:
            max_len = max(len(str(cell.value or "")) for cell in col)
            ws_all.column_dimensions[col[0].column_letter].width = min(max_len + 2, 40)

        # ─── Вікові аркуші ────────────────────────────────────────
        age_sheets = {
            "younger_18": wb.create_sheet("younger_18"),
            "18-45":      wb.create_sheet("18-45"),
            "45-70":      wb.create_sheet("45-70"),
            "older_70":   wb.create_sheet("older_70"),
        }

        age_columns = ["№", "Прізвище", "Ім'я", "По батькові",
                       "Дата народження", "Вік"]

        for ws in age_sheets.values():
            style_header(ws, 1, age_columns)

        counters = {k: 1 for k in age_sheets}

        for emp in employees:
            age = calculate_age(emp.get("Дата народження", ""))
            category = get_age_category(age)
            ws = age_sheets[category]
            n = counters[category]
            ws.append([
                n,
                emp.get("Прізвище", ""),
                emp.get("Ім'я", ""),
                emp.get("По батькові", ""),
                emp.get("Дата народження", ""),
                age
            ])
            counters[category] += 1

        # Авторозмір для вікових аркушів
        for ws in age_sheets.values():
            for col in ws.columns:
                max_len = max(len(str(cell.value or "")) for cell in col)
                ws.column_dimensions[col[0].column_letter].width = min(max_len + 2, 30)

        wb.save(XLSX_FILE)
        print(f"OK. Файл '{XLSX_FILE}' створено успішно!")
        print(f"Всього записів: {len(employees)}")
        for cat, count in counters.items():
            print(f"  {cat}: {count - 1} осіб")

    except Exception as e:
        print(f"Помилка при створенні XLSX файлу: {e}")


if __name__ == "__main__":
    main()