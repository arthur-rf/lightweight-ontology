# Member

**Status:** active

A person registered with the library to borrow [copies](copy.md).

**Also known as:** reader

## Relations

- has zero or more [Loans](loan.md)

## What it does

**Borrows a [copy](copy.md)**

- **[R1]** The member borrows a copy when it is `available`, they have no overdue
  [loan](loan.md), and they have fewer than five `active` loans.

**Renews a [loan](loan.md)**

- **[R2]** The member renews their own loan once, while it is `active` and not overdue.

**Reports a loss**

- **[R3]** The member reports their own loan as lost, while it is `active`.
