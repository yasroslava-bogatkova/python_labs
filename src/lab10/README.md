# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## Модуль structures.py
* **Стек:** `stack_push(st, item)`, `stack_pop(st)` (выбрасывает `IndexError` на пустом стеке), `stack_peek(st)` (возвращает `None` на пустом стеке), `stack_is_empty(st)`.
* **Очередь:** `queue_enqueue(q, item)`, `queue_dequeue(q)` (выбрасывает `IndexError` на пустой очереди), `queue_peek(q)` (возвращает `None` на пустой очереди), `queue_is_empty(q)`.
* **Задача на стек:** `is_balanced(s)` — проверяет баланс скобок `()`, `[]`, `{}` за один проход со стеком.

```python
from collections import deque
from src.lab10.structures import (
    stack_push, stack_pop, queue_enqueue, queue_dequeue, is_balanced
)

st = []
stack_push(st, 10)
stack_push(st, 20)
print(stack_pop(st))          # 20

q = deque()
queue_enqueue(q, "first")
queue_enqueue(q, "second")
print(queue_dequeue(q))       # 'first'

print(is_balanced("([]{})"))  # True
print(is_balanced("([)]"))    # False
```

## Модуль linked_list.py
* `Node(value, next=None)` — узел односвязного списка (содержит только `__init__`).
* Функции над списком: `ll_from_list`, `ll_to_list`, `ll_length`, `ll_prepend`, `ll_append`, `ll_insert`, `ll_remove` (выбрасывает `ValueError`, если значение не найдено), `ll_reverse`, `ll_repr`.

```python
from src.lab10.linked_list import (
    ll_from_list, ll_prepend, ll_reverse, ll_repr
)

head = ll_from_list()
head = ll_prepend(head, 0)
print(ll_repr(head))             # -> -> -> -> None

head = ll_reverse(head)
print(ll_repr(head))             # -> -> -> -> None
```

---

## Бенчмарки и выводы (`src/lab10/bench.py`)

Запуск бенчмарка:
```bash
python -m src.lab10.bench
```


## Скриншоты работы

1. **Примеры использования структур в интерпретаторе:**
   ![Использование структур](images/lab10/structures_demo.png)
2. **Представление списка `ll_repr` до и после `ll_reverse`:**
   ![Разворот списка](images/lab10/linked_list_reverse.png)
3. **Таблица результатов бенчмарка:**
   ![Бенчмарк](images/lab10/bench_table.png)
