# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""Loan rules: checking out, returning, and late fees."""

from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal
from typing import Iterable, List, Optional

from .models import Book, Loan

LOAN_DAYS = 14
FEE_PER_DAY = Decimal("0.25")
MAX_FEE = Decimal("10.00")


class LoanError(Exception):
    """Raised when a loan rule is broken."""


def open_loan_for(book_id: str, loans: Iterable[Loan]) -> Optional[Loan]:
    for loan in loans:
        if loan.book_id == book_id and loan.is_open:
            return loan
    return None


def checkout(book: Book, member: str, loans: List[Loan], today: date) -> Loan:
    if not member.strip():
        raise LoanError("member name is required")
    if open_loan_for(book.book_id, loans):
        raise LoanError(f"{book.book_id} is already on loan")
    loan = Loan(
        book_id=book.book_id,
        member=member.strip(),
        borrowed_on=today,
        due_on=today + timedelta(days=LOAN_DAYS),
    )
    loans.append(loan)
    return loan


def return_book(book_id: str, loans: List[Loan], today: date) -> Loan:
    loan = open_loan_for(book_id, loans)
    if loan is None:
        raise LoanError(f"{book_id} is not on loan")
    loan.returned_on = today
    return loan


def days_overdue(loan: Loan, today: date) -> int:
    end = loan.returned_on or today
    if end >= loan.due_on:
        return (end - loan.due_on).days + 1
    return 0


def late_fee(loan: Loan, today: date) -> Decimal:
    fee = FEE_PER_DAY * days_overdue(loan, today)
    return min(fee, MAX_FEE)


def overdue_loans(loans: Iterable[Loan], today: date) -> List[Loan]:
    return [loan for loan in loans if loan.is_open and days_overdue(loan, today) > 0]
