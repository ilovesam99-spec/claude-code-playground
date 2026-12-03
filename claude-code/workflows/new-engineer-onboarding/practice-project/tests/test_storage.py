# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
import tempfile
import unittest
from datetime import date
from pathlib import Path

from shelf import storage
from shelf.loans import checkout
from shelf.models import Book


class StorageTests(unittest.TestCase):
    def test_round_trip(self):
        library = storage.Library()
        book = Book("b1", "Example Title", "A. Writer")
        library.books[book.book_id] = book
        checkout(book, "sam", library.loans, date(2026, 3, 2))

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            storage.save(library, path)
            loaded = storage.load(path)

        self.assertEqual(loaded.books, library.books)
        self.assertEqual(loaded.loans, library.loans)

    def test_missing_file_gives_empty_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            loaded = storage.load(Path(tmp) / "nope.json")
        self.assertEqual(loaded.books, {})
        self.assertEqual(loaded.loans, [])


if __name__ == "__main__":
    unittest.main()
