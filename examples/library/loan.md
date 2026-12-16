# Loan

**Status:** done

The period in which a member keeps a copy of a book.

## Properties

- **status**: `active`, `returned`, or `lost`
- **due date**: the last day to return the copy before the loan is overdue

## Relations

- belongs to one [Member](member.md)
- is for one [Copy](copy.md)

## Life cycle

- A loan starts as `active` when a member borrows a copy.
- `active` changes to `returned` when the copy is returned.
- `active` changes to `lost` when the member reports the copy as lost.
- `returned` and `lost` are final.

## Rules

- The due date is 14 days after the day of borrowing, until a renewal moves it.
- A loan is overdue when it is `active` and its due date has passed; on the due date
  itself it is not overdue.

## Actions

- **borrow**: done by the member; refused if the copy is not `available`, or if the member
  has an overdue loan or five or more `active` loans
- **renew**: done by the member; moves the due date to 14 days after the current due date;
  refused if the loan is overdue, not `active`, or already renewed once
- **return**: refused if the loan is not `active`
- **report as lost**: done by the member; refused if the loan is not `active`

## Open questions

- Can a member borrow two copies of the same book at once?
- Is a return refused when someone other than the member brings the copy back?
- If borrowing fails after the loan starts and before the copy is `borrowed`, is the loan
  undone?
