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

## What it does

**Starts**

- **[R1]** The loan starts as `active`, with `renewed` as `no`, when a [member](member.md) borrows a
  [copy](copy.md).
- **[R2]** The loan is due 14 days after the day of borrowing.

**Is renewed**

- **[R3]** When the member renews it, the loan is due 14 days after its current due date, and
  `renewed` changes to `yes`.

**Becomes overdue**

- **[R4]** An `active` loan is overdue from the day after its due date.

**Ends**

- **[R5]** An `active` loan becomes `returned` when anyone brings its copy back.
- **[R6]** An `active` loan becomes `lost` when its member reports it as lost.
- **[R7]** A `returned` or `lost` loan never changes again.

**Always**

- **[R8]** Simultaneous requests about loans follow the same limits as requests made one after
  another.
- **[R9]** A request about a loan that fails halfway changes nothing.
