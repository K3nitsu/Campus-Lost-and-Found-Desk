"""Data structures used by the campus lost and found desk."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


@dataclass
class FoundItem:
    item_id: int
    name: str
    location: str
    claimed: bool = False


@dataclass
class Link(Generic[T]):
    value: T
    next: Link[T] | None = None


class ReportQueue:
    def __init__(self) -> None:
        self._head: Link[FoundItem] | None = None
        self._tail: Link[FoundItem] | None = None

    def enqueue(self, item: FoundItem) -> None:
        node = Link(item)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node

    def front(self) -> FoundItem | None:
        return self._head.value if self._head else None

    def dequeue(self) -> FoundItem | None:
        if self._head is None:
            return None
        item = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        return item

    def __iter__(self) -> Iterator[FoundItem]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next


class ClaimStack:
    def __init__(self) -> None:
        self._top: Link[FoundItem] | None = None

    def push(self, item: FoundItem) -> None:
        self._top = Link(item, self._top)

    def peek(self) -> FoundItem | None:
        return self._top.value if self._top else None

    def pop(self) -> FoundItem | None:
        if self._top is None:
            return None
        item = self._top.value
        self._top = self._top.next
        return item


class UnclaimedList:
    def __init__(self) -> None:
        self._head: Link[FoundItem] | None = None
        self._tail: Link[FoundItem] | None = None

    def append(self, item: FoundItem) -> None:
        node = Link(item)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node

    def remove(self, item_id: int) -> None:
        previous = None
        current = self._head
        while current is not None and current.value.item_id != item_id:
            previous, current = current, current.next
        if current is None:
            raise KeyError(item_id)
        if previous is None:
            self._head = current.next
        else:
            previous.next = current.next
        if current is self._tail:
            self._tail = previous

    def __iter__(self) -> Iterator[FoundItem]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next


@dataclass
class TreeNode:
    item: FoundItem
    left: TreeNode | None = None
    right: TreeNode | None = None


class ItemDirectory:
    def __init__(self) -> None:
        self._root: TreeNode | None = None

    def insert(self, item: FoundItem) -> None:
        node = TreeNode(item)
        if self._root is None:
            self._root = node
            return
        current = self._root
        while True:
            if item.item_id == current.item.item_id:
                raise ValueError(f"Duplicate item ID: {item.item_id}")
            if item.item_id < current.item.item_id:
                if current.left is None:
                    current.left = node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    return
                current = current.right

    def search(self, item_id: int) -> FoundItem | None:
        current = self._root
        while current is not None:
            if item_id == current.item.item_id:
                return current.item
            current = current.left if item_id < current.item.item_id else current.right
        return None

    def delete(self, item_id: int) -> bool:
        parent = None
        node = self._root
        while node is not None and node.item.item_id != item_id:
            parent = node
            node = node.left if item_id < node.item.item_id else node.right
        if node is None:
            return False

        # Replace a two-child node's item with its in-order successor.
        if node.left is not None and node.right is not None:
            successor_parent = node
            successor = node.right
            while successor.left is not None:
                successor_parent, successor = successor, successor.left
            node.item = successor.item
            parent, node = successor_parent, successor

        child = node.left if node.left is not None else node.right
        if parent is None:
            self._root = child
        elif parent.left is node:
            parent.left = child
        else:
            parent.right = child
        return True

    def in_order(self) -> Iterator[FoundItem]:
        pending: list[TreeNode] = []
        node = self._root
        while node is not None or pending:
            while node is not None:
                pending.append(node)
                node = node.left
            node = pending.pop()
            yield node.item
            node = node.right
