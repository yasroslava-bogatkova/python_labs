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
 
## Односвязный список (linked_list.py)

Структура представляет собой цепочку объектов `Node`, где каждый элемент содержит полезную нагрузку (`value`) и указатель на следующий узел (`next`). Конец цепочки обозначается ссылкой на `None`, а пустой список задаётся как `head = None`. Поскольку элементы не лежат в памяти подряд, переход к нужному индексу требует последовательного обхода от начала за $O(n)$. Все функции, способные сменить первый элемент, возвращают актуальную голову — её необходимо переприсваивать (например: `head = ll_prepend(head, 10)`).

| Функция | Назначение и поведение | Асимптотика |
| :--- | :--- | :--- |
| `ll_from_list(values)` | Формирует связный список из переданной последовательности, сохраняя порядок элементов. | $O(n)$ |
| `ll_to_list(head)` | Обходит узлы от головы до конца и возвращает обычный `list` со значениями. | $O(n)$ |
| `ll_length(head)` | Возвращает общее число элементов, подсчитанное проходом по ссылкам. | $O(n)$ |
| `ll_prepend(head, value)` | Создаёт новый узел в начале списка и возвращает его как новую голову. | $O(1)$ |
| `ll_append(head, value)` | Проходит до последнего узла и прикрепляет новый элемент в хвост. | $O(n)$ |
| `ll_insert(head, idx, value)` | Встраивает элемент на позицию `idx` (`0 <= idx <= len`). При выходе за границы вызывает `IndexError`. | $O(1)$ в начало, до $O(n)$ в середину/конец |
| `ll_remove(head, value)` | Исключает первый найденный узел со значением `value`; при его отсутствии бросает `ValueError`. | до $O(n)$ |
| `ll_reverse(head)` | Переворачивает цепочку на месте за счёт перенаправления ссылок `next` без создания новых узлов. | $O(n)$ по времени, $O(1)$ по памяти |
| `ll_repr(head)` | Формирует наглядную строку вида `[1] -> [2] -> None` (для пустого списка — `"None"`). | $O(n)$ |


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
1. **Таблица результатов бенчмарка:**
   ![](/images/lab10/bench.png)


2. **Примеры использования структур в интерпретаторе:**
   ![](/images/lab10/structures.png)

3. **Представление списка `ll_repr` до и после `ll_reverse`:**
   ![](/images/lab10/before_after.png)

