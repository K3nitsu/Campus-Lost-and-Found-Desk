"""Shared report, claim, and directory operations."""

from .structures import ClaimStack, FoundItem, ItemDirectory, ReportQueue, UnclaimedList


class LostAndFoundDesk:
    def __init__(self) -> None:
        self.reports = ReportQueue()
        self.unclaimed = UnclaimedList()
        self.claims = ClaimStack()
        self.directory = ItemDirectory()
        self._next_id = 101

    def report(self, name: str, location: str) -> FoundItem:
        name, location = name.strip(), location.strip()
        if not name or not location:
            raise ValueError("Item name and found location are required.")
        item = FoundItem(self._next_id, name, location)
        self.reports.enqueue(item)
        self._next_id += 1
        return item

    def process_next(self) -> FoundItem | None:
        item = self.reports.dequeue()
        if item is not None:
            self.directory.insert(item)
            self.unclaimed.append(item)
        return item

    def claim(self, item_id: int) -> FoundItem:
        item = self.find(item_id)
        if item.claimed:
            raise ValueError(f"Item #{item_id} is already claimed.")
        self.unclaimed.remove(item_id)
        item.claimed = True
        self.claims.push(item)
        return item

    def undo_claim(self) -> FoundItem | None:
        item = self.claims.pop()
        if item is not None:
            item.claimed = False
            self.unclaimed.append(item)
        return item

    def find(self, item_id: int) -> FoundItem:
        item = self.directory.search(item_id)
        if item is None:
            raise ValueError(f"Item #{item_id} not found.")
        return item

    def delete(self, item_id: int) -> None:
        item = self.find(item_id)
        if item.claimed:
            raise ValueError("Undo the item's claim before deleting its record.")
        self.unclaimed.remove(item_id)
        self.directory.delete(item_id)
