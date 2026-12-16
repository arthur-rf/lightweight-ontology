[← Scenarios index](README.md) · [Loan](../loan.md)

# Loan scenarios

**Status:** done

| Given | When | Then |
| --- | --- | --- |
| a member with four `active` loans, none overdue, and an `available` copy | the member borrows the copy on 1 March | the loan is `active`, its due date is 15 March, and the copy is `borrowed` |
| a member with five `active` loans | the member borrows another copy | refused; the copy stays `available` |
| a member with one overdue loan | the member borrows another copy | refused; the copy stays `available` |
| a member with an `active` loan for one copy of a book | the member borrows another copy of the same book | open |
| an `active` loan never renewed, with its due date today, 15 March | the member renews it | the due date is 29 March |
| an `active` loan already renewed once | the member renews it | refused; the due date does not change |
| an `active` loan with due date 15 March | the member renews it on 16 March | refused; the loan stays overdue |
| an overdue loan | the member returns the copy | the loan is `returned`, the copy is `available`, and this loan no longer stops the member from borrowing |
| an `active` loan | someone other than the member brings the copy back | open |
| an overdue loan | the member reports the copy as lost | the loan and the copy are `lost`, and this loan no longer stops the member from borrowing |
| a `returned` loan | the member renews it | refused; nothing changes |
| a `returned` loan | the member returns it again | refused; nothing changes |
| a `returned` loan | the member reports it as lost | refused; nothing changes |
| a `lost` loan | the member finds the copy and returns it | refused; the loan and the copy stay `lost` |
| an `available` copy | borrowing fails after the loan starts and before the copy is `borrowed` | open |
