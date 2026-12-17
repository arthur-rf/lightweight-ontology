[← Subject map](../README.md) · [Loan](../loan.md)

# Loan scenarios

**Status:** active

| Ref | Given | When | Then |
| --- | --- | --- | --- |
| loan:A1, loan:R1, loan:lifecycle, copy:lifecycle | a member with four `active` loans, none overdue, and an `available` copy of another book | the member borrows the copy on 1 March | the loan is `active`, its due date is 15 March, and the copy is `borrowed` |
| loan:A1 | a member with five `active` loans, none overdue, and an `available` copy of another book | the member borrows the copy | refused; the copy stays `available` |
| loan:A1, loan:R2 | a member with one overdue loan, and an `available` copy of another book | the member borrows the copy | refused; the copy stays `available` |
| loan:A1, loan:R3 | a member with four `active` loans, none overdue, and two `available` copies of two other books | the member borrows both at the same time | one new loan is `active`; the other request is refused and its copy stays `available` |
| loan:A1, loan:R4 | a member with no loans, and an `available` copy | borrowing fails halfway | there is no loan and the copy stays `available` |
| open | a member with one `active` loan, not overdue, and another `available` copy of the same book | the member borrows that copy | open |
| loan:A2, loan:R2 | an `active` loan not renewed, with due date 15 March | its member renews it on 15 March | the due date is 29 March and `renewed` is `yes` |
| loan:A2, loan:R2 | an `active` loan not renewed, with due date 15 March | its member renews it on 16 March | refused; the loan stays overdue |
| loan:A2 | an `active` loan already renewed, not overdue | its member renews it | refused; the due date does not change |
| loan:A2 | an `active` loan not renewed, not overdue | another member renews it | refused; the due date does not change |
| loan:A2 | a `returned` loan not renewed | its member renews it | refused; the loan stays `returned` |
| loan:A3, copy:lifecycle | an overdue loan | someone other than its member brings the copy back | the loan is `returned` and the copy is `available` |
| loan:A3 | a `returned` loan whose copy is now `borrowed` under a newer loan | the older loan is returned again | refused; the copy stays `borrowed` and the newer loan stays `active` |
| loan:A4, copy:lifecycle | an overdue loan | its member reports it as lost | the loan and the copy are `lost` |
| loan:A4 | an `active` loan | another member reports it as lost | refused; the loan stays `active` |
| loan:A4, loan:lifecycle | a `returned` loan | its member reports it as lost | refused; the loan stays `returned` |
| loan:A3, loan:lifecycle | a `lost` loan | its member brings the copy back | refused; the loan and the copy stay `lost` |
