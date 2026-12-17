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

## Life cycle

- A copy starts as `available`.
- `available` changes to `borrowed` when a [loan](loan.md) starts.
- `borrowed` changes to `available` when its `active` loan is returned.
- `borrowed` changes to `lost` when its `active` loan is reported as lost. `lost` is final.
