import argparse
import sys
from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)

DEFAULT_DB = "data/lab09/students.csv"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI для управления базой данных студентов (CSV)"
    )
    parser.add_argument(
        "--db",
        default=DEFAULT_DB,
        help=f"Путь к CSV-файлу хранилища (по умолчанию: {DEFAULT_DB})",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда add
    p_add = subparsers.add_parser("add", help="Добавить нового студента")
    p_add.add_argument("--fio", required=True, help="ФИО студента")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", required=True, help="Средний балл (float)")

    # Команда list
    p_list = subparsers.add_parser("list", help="Вывести список студентов")
    p_list.add_argument(
        "--sort",
        choices=["fio", "gpa"],
        default=None,
        help="Поле сортировки (fio или gpa)",
    )

    # Команда find
    p_find = subparsers.add_parser("find", help="Поиск студентов по подстроке в ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # Команда remove
    p_remove = subparsers.add_parser("remove", help="Удалить студента по точному ФИО")
    p_remove.add_argument("--fio", required=True, help="ФИО студента")

    # Команда update
    p_update = subparsers.add_parser("update", help="Обновить данные студента")
    p_update.add_argument("--fio", required=True, help="ФИО студента для обновления")
    p_update.add_argument("--birthdate", help="Новая дата рождения")
    p_update.add_argument("--group", help="Новая учебная группа")
    p_update.add_argument("--gpa", help="Новый средний балл")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(args.db, student)
            print(f"Студент '{args.fio}' успешно добавлен.")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст.")
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено.")
            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            deleted = remove_student(args.db, args.fio)
            print(f"Удалено записей: {deleted}")

        elif args.command == "update":
            fields = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if not fields:
                raise ValueError("Не указано ни одного поля для обновления.")

            updated = update_student(args.db, args.fio, **fields)
            if updated:
                print(f"Данные студента '{args.fio}' обновлены.")
            else:
                print(f"Студент '{args.fio}' не найден.")

    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
