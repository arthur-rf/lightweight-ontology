# Change tracker

**Status:** done

The change tracker is the part of a [DbContext](dbcontext.md) that records the state and the original values of each entity whose state is not `Detached`.

**Source:** [Change tracking](https://learn.microsoft.com/en-us/ef/core/change-tracking/), [Change detection](https://learn.microsoft.com/en-us/ef/core/change-tracking/change-detection), [Identity resolution](https://learn.microsoft.com/en-us/ef/core/change-tracking/identity-resolution)

## Variants

- **Snapshot** (default): compares current values with a copy taken when tracking started.
- **Notification entities**: the entity reports its own changes through `INotifyPropertyChanging` and `INotifyPropertyChanged`.
- **Change-tracking proxies**: EF Core generates the notification code in a subclass of the entity.

## Relations

- belongs to one [DbContext](dbcontext.md) instance
- tracks zero or more [Entities](entity.md)

## How it works

With the default variant:

1. When an entity is first tracked, the change tracker stores a snapshot of its property values.
2. The application changes properties directly on the object, which EF Core does not notice at that moment.
3. Unless `AutoDetectChangesEnabled` is `false`, `SaveChanges` calls `DetectChanges`, which compares current values with the snapshot, marks each different property as modified, and updates the entity's [state](entity.md#life-cycle).
4. `SaveChanges` writes the entities as their [state](entity.md#properties) defines.

## Rules

- A change tracker holds at most one instance per entity type and key: a tracking query returns the existing instance, while `Add`, `Attach`, `Update`, or `Remove` with another one throws `InvalidOperationException`.
- Changes made through EF Core methods, such as `Add`, are known without `DetectChanges`.

## Example

```csharp
var book = await dbContext.Books.SingleAsync(b => b.Id == 1); // Unchanged, snapshot taken
book.Title = "New title";                                   // not noticed yet
await dbContext.SaveChangesAsync();                           // detected, then updated
```
