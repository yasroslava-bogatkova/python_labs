# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

## 1. Модуль хранилища и CRUD (group.py)
Все функции принимают путь к CSV-файлу (`path`) первым аргументом. 
* **Служебные функции:**
  * `ensure_storage(path)` — проверяет наличие CSV-файла; при отсутствии создаёт нужные директории и записывает заголовок `fio,birthdate,group,gpa`.
  * `load_students(path) -> list[dict]` — считывает записи через `csv.DictReader`, проверяет корректность заголовка и количества колонок, преобразует и валидирует каждую строку через `student_from_dict` (включая приведение `gpa` к типу `float`).
  * `save_students(path, students)` — перезаписывает файл целиком через `csv.DictWriter` в кодировке `utf-8`.
* **CRUD-операции:**
  * `add_student(path, student)` — проверяет запись через `validate_student` и сохраняет нового студента в конец файла.
  * `list_students(path, sort_by=None) -> list[dict]` — возвращает список студентов с опциональной сортировкой по `fio` или `gpa`.
  * `find_students(path, substr) -> list[dict]` — выполняет регистронезависимый поиск по подстроке в `fio`.
  * `remove_student(path, fio) -> int` — удаляет все записи с точным совпадением `fio` и возвращает количество удалённых строк.
  * `update_student(path, fio, **fields) -> bool` — обновляет указанные поля у первой найденной записи с валидацией итогового результата.

## 2. Консольная утилита (cli_students.py)
Утилита поддерживает общий параметр `--db` (по умолчанию `data/lab09/students.csv`) и подкоманды:
* `add` — добавление новой записи;
* `list` — вывод списка (с флагом `--sort fio|gpa` или без него);
* `find` — поиск по подстроке (`--q`);
* `update` — изменение полей существующей записи;
* `remove` — удаление студента по ФИО.

При возникновении ошибок валидации или некорректных аргументов программа выводит сообщение об ошибке в `stderr` и завершается с кодом возврата `1`.



Запуск команд выполняется из корневой директории репозитория:

```bash
# Добавление студента
py -m src.lab09.cli_students add --fio "Смирнов Дмитрий" --birthdate 2007-03-15 --group БИВТ-26-6-2 --gpa 4.5

# Вывод списка студентов (без сортировки и с сортировкой по GPA)
py -m src.lab09.cli_students list
py -m src.lab09.cli_students list --sort gpa

# Поиск по подстроке в ФИО
py -m src.lab09.cli_students find --q "иван"

# Обновление данных студента
py -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 4.7

# Удаление студента
py -m src.lab09.cli_students remove --fio "Сидоров Алексей"
```


### 1. Добавление студента
![](/images/lab09/added_person.png)

### 2. Вывод списка (без сортировки и с сортировкой)
![](/images/lab09/list.png)
![](/images/lab09/sortedbygpa.png)

### 3. Поиск, обновление и удаление записей
![](/images/lab09/search.png)
![](/images/lab09/update.png)
![](/images/lab09/remove.png)

### 4. Обработка ошибки валидации (неверный GPA)
![](/images/lab09/gpa_mistake.png)

