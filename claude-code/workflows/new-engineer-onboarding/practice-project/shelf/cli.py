# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""Command line interface: python -m shelf.cli <command> ..."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path
from typing import List, Optional

from . import storage
from .loans import LoanError, checkout, late_fee, overdue_loans, return_book
from .models import Book


def _today(value: Optional[str]) -> date:
    return date.fromisoformat(value) if value else date.today()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="shelf", description="Team library loan tracker")
    parser.add_argument("--data", type=Path, default=storage.DEFAULT_PATH, help="data file")
    parser.add_argument("--today", help="override today's date (YYYY-MM-DD), for testing")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add-book", help="add a book to the shelf")
    add.add_argument("book_id")
    add.add_argument("title")
    add.add_argument("author")

    sub.add_parser("list", help="list books and who has them")

    out = sub.add_parser("checkout", help="lend a book to a member")
    out.add_argument("book_id")
    out.add_argument("member")

    ret = sub.add_parser("return", help="return a book")
    ret.add_argument("book_id")

    sub.add_parser("overdue", help="list overdue loans and fees")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    today = _today(args.today)
    library = storage.load(args.data)

    try:
        if args.command == "add-book":
            if args.book_id in library.books:
                raise LoanError(f"{args.book_id} already exists")
            library.books[args.book_id] = Book(args.book_id, args.title, args.author)
            print(f"added {args.book_id}")
        elif args.command == "list":
            for book in sorted(library.books.values(), key=lambda b: b.book_id):
                holder = next(
                    (l.member for l in library.loans if l.book_id == book.book_id and l.is_open),
                    None,
                )
                status = f"on loan to {holder}" if holder else "available"
                print(f"{book.book_id}  {book.title} ({book.author})  {status}")
        elif args.command == "checkout":
            book = library.books.get(args.book_id)
            if book is None:
                raise LoanError(f"no book with id {args.book_id}")
            loan = checkout(book, args.member, library.loans, today)
            print(f"{loan.book_id} lent to {loan.member}, due {loan.due_on.isoformat()}")
        elif args.command == "return":
            loan = return_book(args.book_id, library.loans, today)
            fee = late_fee(loan, today)
            print(f"{loan.book_id} returned" + (f", late fee {fee}" if fee else ""))
        elif args.command == "overdue":
            for loan in overdue_loans(library.loans, today):
                print(f"{loan.book_id}  {loan.member}  due {loan.due_on}  fee {late_fee(loan, today)}")
    except LoanError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    storage.save(library, args.data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
