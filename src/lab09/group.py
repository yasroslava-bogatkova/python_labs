import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = list(STUDENT_FIELDS)


def _normalize_row(row: dict) -> dict:
    """Привести gpa к float перед передачей в student_from_dict из ЛР8."""
    data = dict(row)
    if "gpa" in data:
        try:
            data["gpa"] = float(data["gpa"])
        except (TypeError, ValueError) as exc:
            raise ValueError("gpa must be a number") from exc
    return student_from_dict(data)


def ensure_storage(path: str | Path) -> None:
    """Создать файл с заголовком и недостающие каталоги, если файла ещё нет."""
    file_path = Path(path)
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)


def load_students(path: str | Path) -> list[dict]:
    """Прочитать все записи из CSV с проверкой заголовка и валидацией строк."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Файл хранилища не найден: {file_path}")

    with file_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            raise ValueError(
                f"Неверный заголовок CSV. Ожидалось {HEADER}, получено {reader.fieldnames}"
            )

        rows = []
        for line_num, row in enumerate(reader, start=2):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(
                    f"Некорректное количество колонок в строке {line_num}"
                )
            rows.append(_normalize_row(row))
        return rows


def save_students(path: str | Path, students: list[dict]) -> None:
    """Перезаписать CSV-файл целиком."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def add_student(path: str | Path, student: dict) -> None:
    """Провалидировать и добавить студента в конец хранилища."""
    ensure_storage(path)
    normalized = _normalize_row(student)
    validate_student(normalized)

    rows = load_students(path)
    rows.append(normalized)
    save_students(path, rows)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Получить список всех студентов с опциональной сортировкой."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(
            f"Недопустимое поле сортировки: {sort_by}. Доступны: None, 'fio', 'gpa'"
        )

    rows = load_students(path)
    if sort_by == "fio":
        return sorted(rows, key=lambda r: r["fio"].lower())
    if sort_by == "gpa":
        return sorted(rows, key=lambda r: r["gpa"], reverse=True)
    return rows


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Найти всех студентов, у которых substr входит в ФИО без учёта регистра."""
    rows = load_students(path)
    query = substr.lower()
    return [r for r in rows if query in r["fio"].lower()]


def remove_student(path: str | Path, fio: str) -> int:
    """Удалить все записи с указанным ФИО и вернуть количество удалённых."""
    rows = load_students(path)
    filtered = [r for r in rows if r["fio"] != fio]
    removed_count = len(rows) - len(filtered)
    if removed_count > 0:
        save_students(path, filtered)
    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновить поля первой найденной записи с указанным ФИО."""
    allowed_fields = set(HEADER) - {"fio"}
    unknown = set(fields.keys()) - allowed_fields
    if unknown:
        raise KeyError(f"Неизвестные или недопустимые для обновления поля: {unknown}")

    rows = load_students(path)
    for i, r in enumerate(rows):
        if r["fio"] == fio:
            updated = {**r, **fields}
            updated = _normalize_row(updated)
            validate_student(updated)
            rows[i] = updated
            save_students(path, rows)
            return True
    return False
