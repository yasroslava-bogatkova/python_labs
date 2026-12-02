import json
from pathlib import Path

from .models import format_student, student_from_dict, student_to_dict


def students_to_json(students, path):
    """Сохраняет список студентов в JSON."""
    if isinstance(students, (str, bytes, dict)):
        raise ValueError("students must be an iterable of student records")

    data = [student_to_dict(s) for s in students]

    """ Создаем папку, если ее еще нет"""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)


    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data,file,ensure_ascii=False,indent=2)


def students_from_json(path):
    """
    Читает список студентов из JSON.
    """
    file_path = Path(path)

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Некорректный формат JSON: {error}") from error

    """Проверяем, что в JSON находится список"""
    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of students")

    students = []

    for index, item in enumerate(data, start=1):
        try:
            student = student_from_dict(item)
            students.append(student)
        except (ValueError, TypeError) as error:
            raise ValueError(f"Запись №{index}: {error}") from error

    return students

# if __name__ == "__main__":
#     input_path = "data/lab08/students_input.json"
#     output_path = "data/lab08/students_output.json"
#     bad_path = "data/lab08/student_bad.json"

#     print("=== 1. Чтение валидного JSON ===")
#     students = students_from_json(input_path)
#     for st in students:
#         print(" -", format_student(st))

#     print("\n=== 2. Сохранение в выходной JSON ===")
#     students_to_json(students, output_path)
#     print(f"Успешно сохранено {len(students)} записей в {output_path}")

#     print("\n=== 3. Проверка битого JSON (политика strict) ===")
#     try:
#         students_from_json(bad_path)
#     except ValueError as err:
#         print(f"[OK] Ошибка перехвачена -> {err}")