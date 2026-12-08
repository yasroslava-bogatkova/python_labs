from typing import Any, Iterable


class Node:
    """Узел односвязного списка (только конструктор)."""

    def __init__(self, value: Any, next: "Node | None" = None):
        self.value = value
        self.next = next


def ll_from_list(values: Iterable[Any]) -> Node | None:
    """Собрать односвязный список из обычного list. ll_from_list([]) -> None."""
    head: Node | None = None
    tail: Node | None = None
    for val in values:
        new_node = Node(val)
        if head is None:
            head = new_node
            tail = new_node
        else:
            assert tail is not None
            tail.next = new_node
            tail = new_node
    return head


def ll_to_list(head: Node | None) -> list[Any]:
    """Вернуть список значений от головы к хвосту."""
    result: list[Any] = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    """Подсчитать количество узлов проходом от головы."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавить элемент в начало списка за O(1). Возвращает новую голову."""
    return Node(value, next=head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавить элемент в конец списка. Возвращает голову."""
    new_node = Node(value)
    if head is None:
        return new_node

    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставить элемент по индексу idx ∈ [0, len]. При индексе вне диапазона — IndexError."""
    if idx < 0:
        raise IndexError("Индекс не может быть отрицательным")

    if idx == 0:
        return ll_prepend(head, value)

    cur = head
    for _ in range(idx - 1):
        if cur is None:
            raise IndexError("Индекс выходит за пределы списка")
        cur = cur.next

    if cur is None:
        raise IndexError("Индекс выходит за пределы списка")

    cur.next = Node(value, next=cur.next)
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удалить первое вхождение значения value. Если не найдено — ValueError."""
    if head is None:
        raise ValueError(f"Значение {value!r} не найдено в списке")

    if head.value == value:
        return head.next

    prev = head
    cur = head.next
    while cur is not None:
        if cur.value == value:
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next

    raise ValueError(f"Значение {value!r} не найдено в списке")


def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть список на месте итеративно тремя ссылками prev / cur / nxt."""
    prev: Node | None = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """Вернуть строковое представление: [1] -> [2] -> [3] -> None; для пустого — None."""
    parts: list[str] = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    print("До разворота:", ll_repr(head))

    head = ll_reverse(head)
    print("После разворота:", ll_repr(head))
