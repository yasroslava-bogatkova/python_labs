from datetime import date, datetime

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def _parse_and_validate_date(birthdate_str):
    """Вспомогательная функция для строгой проверки даты YYYY-MM-DD."""
    if not isinstance(birthdate_str, str) or birthdate_str != birthdate_str.strip():
        raise ValueError("birthdate must be a trimmed string")

    try:
        b = date.fromisoformat(birthdate_str)
    except ValueError:
        raise ValueError("birthdate must have format YYYY-MM-DD")

    """ Отсекаем форматы вроде '2020-1-1' или '20200101'"""
    if b.isoformat() != birthdate_str:
        raise ValueError("birthdate must have format YYYY-MM-DD")

    if b > date.today():
        raise ValueError("birthdate cannot be in the future")

    return b


def validate_student(rec):
    """Проверяет готовую запись студента."""
    if not isinstance(rec, dict):
        raise ValueError("student must be a dictionary")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("student must contain exactly STUDENT_FIELDS")

    for field in ("fio", "group"):
        val = rec[field]
        if not isinstance(val, str) or not val.strip() or val != val.strip():
            raise ValueError(f"{field} must be a non-empty trimmed string")

    _parse_and_validate_date(rec["birthdate"])

    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number")

    if not (0 <= gpa <= 5):
        raise ValueError("gpa must be between 0 and 5")


def make_student(fio, birthdate, group, gpa):
    """Создает запись студента и проверяет все поля."""
    if not isinstance(fio, str) or not isinstance(group, str) or not isinstance(birthdate, str):
        raise ValueError("fio, group, and birthdate must be strings")

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number")

    student = {
        "fio": fio.strip(),
        "birthdate": birthdate.strip(),
        "group": group.strip(),
        "gpa": float(gpa),
    }

    validate_student(student)
    return student


def student_age(rec, today=None):
    """Вычисляет полный возраст студента."""
    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()
    elif type(today) is not date:  
        raise ValueError("today must be a datetime.date instance")

    if today < b:
        raise ValueError("today cannot be earlier than birthdate")

    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1

    return age


def _pluralize_years(age):
    """Возвращает правильное склонение для возраста."""
    if 11 <= age % 100 <= 14:
        return "лет"
    last_digit = age % 10
    if last_digit == 1:
        return "год"
    if 2 <= last_digit <= 4:
        return "года"
    return "лет"


def format_student(rec):
    """Формирует красивую строку с информацией о студенте."""
    validate_student(rec)

    fio_parts = rec["fio"].split()
    surname = fio_parts[0]
    initials = "".join(f"{part[0].upper()}." for part in fio_parts[1:])
    short_fio = f"{surname} {initials}".strip()

    age = student_age(rec)
    years_word = _pluralize_years(age)

    return f"{short_fio} ({rec['group']}), {age} {years_word}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    """Проверяет запись и возвращает ее копию."""
    validate_student(rec)
    return {field: rec[field] for field in STUDENT_FIELDS}


def student_from_dict(d):
    """Восстанавливает запись из словаря."""
    if not isinstance(d, dict):
        raise ValueError("input must be a dictionary")

    try:
        return make_student(fio=d["fio"],birthdate=d["birthdate"],group=d["group"],gpa=d["gpa"])
    except KeyError as error:
        raise ValueError(f"missing field: {error.args[0]}")

    
# if __name__ == "__main__":
#     print("=== 1. Создание и форматирование ===")
#     s1 = make_student("Иванов Иван Иванович", "2007-09-20", "БИВТ-26-6-1", 4)
#     print("Словарь:", s1)
#     print("Карточка:", format_student(s1))

#     print("\n=== 2. Проверка возраста (до и после дня рождения) ===")
#     print("На 2026-09-19 (ещё 18):", student_age(s1, today=date(2026, 9, 19)))
#     print("На 2026-09-20 (уже 19):", student_age(s1, today=date(2026, 9, 20)))

#     print("\n=== 3. Сериализация/десериализация одного словаря ===")
#     d_copy = student_to_dict(s1)
#     s_restored = student_from_dict(d_copy)
#     print("Новый объект в памяти?", s1 is not d_copy)
#     print("Восстановлено:", s_restored)

#     print("\n=== 4. Тесты ошибок валидации (ожидаем ValueError) ===")
#     bad_tests = [
#         ("Пустое ФИО", lambda: make_student("   ", "2007-05-14", "БИВТ-26-6-1", 4.5)),
#         ("Несуществующая дата", lambda: make_student("Петров П.П.", "2003-02-30", "БИВТ-26-6-1", 4.5)),
#         ("Дата в будущем", lambda: make_student("Петров П.П.", "2028-01-01", "БИВТ-26-6-1", 4.5)),
#         ("GPA больше 5", lambda: make_student("Петров П.П.", "2007-05-14", "БИВТ-26-6-1", 5.2)),
#         ("GPA как bool", lambda: make_student("Петров П.П.", "2007-05-14", "БИВТ-26-6-1", True)),
#         ("Лишний ключ в validate_student", lambda: validate_student({**s1, "extra": 1})),
#         ("Пропущен ключ в student_from_dict", lambda: student_from_dict({"fio": "Иванов И.И."})),
#         ("Неверный тип today в student_age", lambda: student_age(s1, today="2026-09-20")),
#     ]

#     for title, test_func in bad_tests:
#         try:
#             test_func()
#         except ValueError as err:
#             print(f"[OK] {title} -> ValueError: {err}")