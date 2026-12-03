# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""Saves the library to a JSON file."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List

from .models import Book, Loan

DEFAULT_PATH = Path(os.environ.get("SHELF_DATA", "shelf-data.json"))


@dataclass
class Library:
    books: Dict[str, Book] = field(default_factory=dict)
    loans: List[Loan] = field(default_factory=list)


def load(path: Path = DEFAULT_PATH) -> Library:
    if not path.exists():
        return Library()
    data = json.loads(path.read_text(encoding="utf-8"))
    books = {b["book_id"]: Book.from_dict(b) for b in data.get("books", [])}
    loans = [Loan.from_dict(item) for item in data.get("loans", [])]
    return Library(books=books, loans=loans)


def save(library: Library, path: Path = DEFAULT_PATH) -> None:
    data = {
        "books": [b.to_dict() for b in library.books.values()],
        "loans": [loan.to_dict() for loan in library.loans],
    }
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)
