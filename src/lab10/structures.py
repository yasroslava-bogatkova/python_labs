from collections import deque
from typing import Any


# === СТЕК (LIFO) на базе list ===

def stack_push(st: list, item: Any) -> None:
    """Добавить элемент на вершину стека."""
    st.append(item)


def stack_pop(st: list) -> Any:
    """Снять верхний элемент стека и вернуть его. Если стек пуст — IndexError."""
    if not st:
        raise IndexError("Невозможно выполнить pop: стек пуст")
    return st.pop()


def stack_peek(st: list) -> Any | None:
    """Вернуть верхний элемент стека без удаления (None, если стек пуст)."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """Вернуть True, если стек пуст, иначе False."""
    return len(st) == 0


# === ОЧЕРЕДЬ (FIFO) на базе collections.deque ===

def queue_enqueue(q: deque, item: Any) -> None:
    """Добавить элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Взять элемент из начала очереди и вернуть его. Если очередь пуста — IndexError."""
    if not q:
        raise IndexError("Невозможно выполнить dequeue: очередь пуста")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Вернуть первый элемент очереди без удаления (None, если очередь пуста)."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """Вернуть True, если очередь пуста."""
    return len(q) == 0


# === ЗАДАЧА НА СТЕК ===

def is_balanced(s: str) -> bool:
    """Проверить правильность скобочной последовательности (), [], {} одним проходом."""
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())
    st: list[str] = []

    for ch in s:
        if ch in opening:
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)

if __name__ == "__main__":
    st = []
    stack_push(st, 10)
    stack_push(st, 20)
    print("Вершина стека:", stack_peek(st))
    print("Сняли со стека:", stack_pop(st))

    q = deque()
    queue_enqueue(q, "первый")
    queue_enqueue(q, "второй")
    print("Из очереди:", queue_dequeue(q))

    print("Скобки ([]{}):", is_balanced("([]{})"))
    print("Скобки ([)]:", is_balanced("([)]"))
