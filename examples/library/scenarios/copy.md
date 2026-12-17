[← Subject map](../README.md) · [Copy](../copy.md)

# Copy scenarios

**Status:** active

| Ref | Given | When | Then |
| --- | --- | --- | --- |
| member:R1, loan:R8, copy:R2 | an `available` copy, and two members with no loans | both borrow it at the same time | one loan is `active` and the copy is `borrowed`; the other request is refused |
| member:R1, copy:R4 | a `lost` copy, and a member with no loans | the member borrows it | refused; the copy stays `lost` |
