# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация
## Структура записи `Student`
Модель представлена словарём с фиксированным набором ключей:
```python
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
```

| Поле | Тип | Описание и правила валидации |
| :--- | :--- | :--- |
| `fio` | `str` | ФИО студента; непустая строка после `.strip()` |
| `birthdate` | `str` | Дата рождения в формате ISO `YYYY-MM-DD`; проверяется существование даты и отсутствие дат из будущего |
| `group` | `str` | Учебная группа (например, `БИВТ-26-6-1`); непустая строка |
| `gpa` | `float` | Средний балл в диапазоне `0 <= gpa <= 5` (`int` допустим и приводится к `float`, `bool` запрещён) |

---
## Задание А (модуль models.py)
 - Создание и проверка записей (make_student, validate_student): формирует словарь студента (fio, birthdate, group, gpa) и проверяет корректность типов, границ GPA (0–5) и даты с помощью datetime.date, сравнения множеств (set) и исключений ValueError.
 - Расчет возраста и вывод (student_age, format_student): вычисляет полные годы через сравнение объектов date и форматирует карточку студента («Фамилия И.О. (группа), возраст, GPA») с помощью строковых методов и f-строк.
 - Конвертация данных (student_to_dict, student_from_dict): безопасно копирует и восстанавливает записи из словарей с проверкой обязательных ключей.
 - Сохранение и загрузка (students_to_json, students_from_json): записывает и читает список студентов в формате JSON с помощью стандартного модуля json и pathlib.Path (автоматически создает директории, поддерживает кириллицу и указывает номер битой записи при ошибке).

## Задание B (модуль serialize.py)
 - Сохранение в файл (students_to_json): преобразует записи в словари через student_to_dict, автоматически создает недостающие директории с помощью pathlib.Path.mkdir и записывает читаемый JSON с поддержкой кириллицы (json.dump с ensure_ascii=False и отступами).
 - Чтение из файла (students_from_json): загружает данные через json.load, проверяет структуру корневого списка и восстанавливает каждую запись с помощью student_from_dict.
 - Обработка ошибок (ValueError, JSONDecodeError): защищает от некорректных входных типов при записи, перехватывает синтаксические ошибки JSON при чтении и указывает точный порядковый номер проблемной записи.

### Политика обработки битых записей: `strict`
В работе реализована политика **`strict`**: при обнаружении первой же некорректной записи (неверный формат, отсутствующий ключ, несуществующая дата или `gpa` вне диапазона `0..5`) программа немедленно прерывает загрузку и выбрасывает исключение `ValueError` с указанием порядкового номера проблемной записи и причины ошибки.

## Примеры JSON-файлов (`data/lab08/`)
### Входной файл (`students_input.json`)
![](/images/lab08/input.png)

### Выходной файл после сериализации (`students_output.json`)
![](/images/lab08/output.png)

### Файл с битыми записями (`students_bad.json`)
![](/images/lab08/bad_input.png)


## Примеры запуска и скриншоты

### 1. Проверка создания, форматирования и расчёта возраста (`models.py`)
```bash
py -c "from src.lab08.models import make_student, format_student, student_age; from datetime import date; s = make_student('Иванов Иван Иванович', '2007-09-20', 'БИВТ-26-6-1', 4.3); print(format_student(s)); print('До ДР:', student_age(s, date(2026, 9, 19)), 'После ДР:', student_age(s, date(2026, 9, 20)))"
``` 
``` bash
 py -m src.lab08.models
```
![](/images/lab08/first_test.png)

### 2. Чтение валидного JSON и сохранение результата (`serialize.py`)
```bash
py -c "from src.lab08.serialize import students_from_json, students_to_json; from src.lab08.models import format_student; data = students_from_json('data/lab08/students_input.json'); print('\n'.join(format_student(s) for s in data)); students_to_json(data, 'data/lab08/students_output.json')"
```
``` bash
py -m src.lab08.serialize
```
![](/images/lab08/second_test.png)

### 3. Обработка битого файла `students_bad.json` (политика `strict`)
```bash
py -c "from src.lab08.serialize import students_from_json; print(students_from_json('data/lab08/students_bad.json'))"
```
![](/images/lab08/third_test.png)
![](/images/lab05/json2csv.png)
 