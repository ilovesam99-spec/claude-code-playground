# Open issues

The team's backlog for Shelf. The course works through them in order.

## SHELF-1: Members are charged a late fee on the due date

**Type:** bug

A member returned a book on its due date and was charged 0.25. The policy says a book is late from the day after the due date.

To reproduce:

```bash
python3 -m shelf.cli --data /tmp/shelf.json add-book b1 "Example" "Writer"
python3 -m shelf.cli --data /tmp/shelf.json --today 2026-03-02 checkout b1 sam
python3 -m shelf.cli --data /tmp/shelf.json --today 2026-03-16 return b1
```

Expected: `b1 returned`. Actual: `b1 returned, late fee 0.25`.

## SHELF-2: Let members renew a loan

**Type:** feature

Add a `renew <book_id>` command.

- Renewing moves the due date 14 days later than the current due date.
- A loan can be renewed once. A second renewal is refused with an error.
- An overdue loan cannot be renewed.
- The renewal must survive a save and load. Data files written before this change must still load.

## SHELF-3: Show a member's loan history

**Type:** feature

Add a `history <member>` command that lists every loan for that member, oldest first, with the book title, the dates, and the late fee for each, followed by the total fees. Member names should match regardless of case.
