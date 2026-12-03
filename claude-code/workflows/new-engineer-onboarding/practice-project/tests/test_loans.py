# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
import unittest
from datetime import date, timedelta
from decimal import Decimal

from shelf.loans import LoanError, checkout, late_fee, overdue_loans, return_book
from shelf.models import Book

DAY_ONE = date(2026, 3, 2)


class CheckoutTests(unittest.TestCase):
    def setUp(self):
        self.book = Book("b1", "Example Title", "A. Writer")
        self.loans = []

    def test_checkout_sets_due_date_two_weeks_out(self):
        loan = checkout(self.book, "sam", self.loans, DAY_ONE)
        self.assertEqual(loan.due_on, DAY_ONE + timedelta(days=14))

    def test_cannot_check_out_a_book_twice(self):
        checkout(self.book, "sam", self.loans, DAY_ONE)
        with self.assertRaises(LoanError):
            checkout(self.book, "alex", self.loans, DAY_ONE)

    def test_member_name_is_required(self):
        with self.assertRaises(LoanError):
            checkout(self.book, "   ", self.loans, DAY_ONE)

    def test_return_closes_the_loan(self):
        checkout(self.book, "sam", self.loans, DAY_ONE)
        loan = return_book("b1", self.loans, DAY_ONE + timedelta(days=3))
        self.assertFalse(loan.is_open)


class FeeTests(unittest.TestCase):
    def setUp(self):
        self.loans = []
        self.loan = checkout(Book("b1", "T", "A"), "sam", self.loans, DAY_ONE)

    def test_no_fee_before_due_date(self):
        self.assertEqual(late_fee(self.loan, self.loan.due_on - timedelta(days=1)), Decimal("0"))

    def test_fee_is_capped(self):
        self.assertEqual(late_fee(self.loan, self.loan.due_on + timedelta(days=365)), Decimal("10.00"))

    def test_overdue_list_skips_returned_loans(self):
        return_book("b1", self.loans, DAY_ONE)
        self.assertEqual(overdue_loans(self.loans, DAY_ONE + timedelta(days=60)), [])


if __name__ == "__main__":
    unittest.main()
