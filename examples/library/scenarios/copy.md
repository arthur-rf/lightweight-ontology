[← Scenarios index](README.md) · [Copy](../copy.md)

# Copy scenarios

**Status:** active

| Ref | Given | When | Then |
| --- | --- | --- | --- |
| loan:A1, loan:R3, copy:lifecycle | an `available` copy, and two members with no loans | both borrow it at the same time | one loan is `active` and the copy is `borrowed`; the other request is refused |
| loan:A1, copy:lifecycle | a `lost` copy, and a member with no loans | the member borrows it | refused; the copy stays `lost` |
