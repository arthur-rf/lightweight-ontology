# Copy

**Status:** done

One physical item of a [Book](book.md), which the library lends to members.

**Also known as:** volume

## Properties

- **number**: identifies the copy
- **status**: `available`, `borrowed`, or `lost`

## Relations

- is of one [Book](book.md)
- has zero or more [Loans](loan.md), at most one of them `active`

## Life cycle

- A copy starts as `available`.
- `available` changes to `borrowed` when a loan starts.
- `borrowed` changes to `available` when it is returned.
- `borrowed` changes to `lost` when it is reported as lost. `lost` is final.

## Open questions

- Is the number unique across the whole library, or only among the copies of one book?
- What status does an `available` copy take when it is missing from the shelf?
