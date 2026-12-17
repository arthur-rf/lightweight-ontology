[← Examples](../README.md)

# Library

How members borrow copies of books from the library, from borrowing to return or loss.

**Scenarios:** [Loan](scenarios/loan.md), [Copy](scenarios/copy.md)

## Questions

1. When can a member borrow a copy, and when is it refused? → [Member](member.md) R1; open
2. When is a loan overdue? → [Loan](loan.md) R2, R4
3. When can a loan be renewed, and what does renewing change? → [Member](member.md) R2; [Loan](loan.md) R3
4. What changes when a copy is returned or lost? → [Loan](loan.md) R5, R6, R7; [Copy](copy.md) R3, R4
5. What happens when requests are simultaneous or fail halfway? → [Loan](loan.md) R8, R9

## Concepts

| Concept | Status |
| --- | --- |
| [Loan](loan.md) | active |
| [Copy](copy.md) | active |
| [Member](member.md) | active |
| [Book](book.md) | active |

**Pending:** [open questions](open-questions.md)

## Out of scope

- Fines, reservations, registering members, and the catalog: the subject covers only
  borrowing.
