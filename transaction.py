from datetime import datetime


class Transaction:
    """One record: what happened, how much, and the balance afterwards."""

    def __init__(self, kind, amount, balance_after):
        self.kind = kind
        self.amount = amount
        self.balance_after = balance_after
        self.timestamp = datetime.now()

    def __str__(self):
        return (
            f"{self.timestamp:%Y-%m-%d %H:%M} | {self.kind:<8} | "
            f"{self.amount:>10.2f} | {self.balance_after:>10.2f}"
        )


class TransactionHistory:
    """A custom collection you can loop over (an iterator)."""

    def __init__(self):
        self._items = []
        self._index = 0

    def add(self, transaction):
        self._items.append(transaction)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        self._index = 0          # start from the beginning each time
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration  # tells the for-loop "no more items"
        item = self._items[self._index]
        self._index += 1
        return item


def statement_lines(history, kind=None):
    """Generator: gives one formatted line at a time, optionally filtered."""
    for transaction in history:
        if kind is None or transaction.kind == kind:
            yield str(transaction)