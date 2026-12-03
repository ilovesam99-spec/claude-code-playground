# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""Data types for books and loans."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from typing import Optional


@dataclass
class Book:
    book_id: str
    title: str
    author: str

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(book_id=data["book_id"], title=data["title"], author=data["author"])


@dataclass
class Loan:
    book_id: str
    member: str
    borrowed_on: date
    due_on: date
    returned_on: Optional[date] = None

    @property
    def is_open(self) -> bool:
        return self.returned_on is None

    def to_dict(self) -> dict:
        return {
            "book_id": self.book_id,
            "member": self.member,
            "borrowed_on": self.borrowed_on.isoformat(),
            "due_on": self.due_on.isoformat(),
            "returned_on": self.returned_on.isoformat() if self.returned_on else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Loan":
        returned = data.get("returned_on")
        return cls(
            book_id=data["book_id"],
            member=data["member"],
            borrowed_on=date.fromisoformat(data["borrowed_on"]),
            due_on=date.fromisoformat(data["due_on"]),
            returned_on=date.fromisoformat(returned) if returned else None,
        )
