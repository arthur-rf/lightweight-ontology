# Loan

**Status:** active

The record of one [Member](member.md) borrowing one [Copy](copy.md), kept after the copy is
returned or lost.

## Properties

- **status**: `active`, `returned`, or `lost`
- **due date**: the last day to return the [copy](copy.md)
- **renewed**: `yes` or `no`

## Relations

- belongs to one [Member](member.md)
- is for one [Copy](copy.md)

## Life cycle

- A loan starts as `active`, with `renewed` as `no`, when a [member](member.md) borrows a
  [copy](copy.md).
- `active` changes to `returned` when the loan is returned.
- `active` changes to `lost` when the loan is reported as lost.
- `returned` and `lost` are final.

## Rules

- **[R1]** The due date is 14 days after the day of borrowing, until a renewal moves it.
- **[R2]** A loan is overdue when it is `active` and its due date has passed; on the due
  date itself it is not overdue.
- **[R3]** Simultaneous requests follow the same limits as requests made one after another.
- **[R4]** An action that fails halfway changes nothing.

## Actions

- **[A1] borrow**: done by the [member](member.md); refused if:
  - the [copy](copy.md) is not `available`;
  - the member has an overdue loan;
  - the member has five or more `active` loans.
- **[A2] renew**: done by the loan's member; moves the due date to 14 days after the current
  one and changes `renewed` to `yes`; refused if the loan is overdue, not `active`, or
  already renewed.
- **[A3] return**: done by anyone who brings the loan's copy back; refused if that loan is
  not `active`.
- **[A4] report as lost**: done by the loan's member; refused if the loan is not `active`.

## Open questions

- Can a [member](member.md) borrow two [copies](copy.md) of the same [book](book.md) at once?
