[← Scenarios index](README.md) · [Copy](../copy.md)

# Copy scenarios

**Status:** done

| Given | When | Then |
| --- | --- | --- |
| an `available` copy | two members borrow it at the same time | one loan starts and the copy is `borrowed`; the other is refused |
| a `borrowed` copy | another member borrows it | refused; the current loan does not change |
| a `lost` copy | a member borrows it | refused; the copy stays `lost` |
| a copy `borrowed` by a second member after the first returned it | the first member returns their old loan again | refused; the copy stays `borrowed` and the second loan stays `active` |
| two books in the catalog where one already has a copy numbered `1` | a copy of the second book is registered with number `1` | open |
| an `available` copy that is missing from the shelf | the library notices that it is missing | open |
