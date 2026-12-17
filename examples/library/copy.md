# Copy

**Status:** active

One physical item of a [Book](book.md), which the library lends to
[members](member.md).

**Also known as:** volume

## Properties

- **status**: `available`, `borrowed`, or `lost`

## Relations

- is of one [Book](book.md)
- has zero or more [Loans](loan.md), at most one of them `active`

## What it does

**Is lent**

- **[R1]** A copy starts as `available`.
- **[R2]** An `available` copy becomes `borrowed` when a [loan](loan.md) of it starts.

**Comes back, or not**

- **[R3]** A `borrowed` copy becomes `available` when its `active` loan is returned.
- **[R4]** A `borrowed` copy becomes `lost` when its `active` loan is reported as lost, and never
  changes again.
