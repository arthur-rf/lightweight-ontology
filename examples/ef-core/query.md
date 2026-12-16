# Query

**Status:** done

A query is a LINQ expression, started from a [DbContext](dbcontext.md), that reads data from the database.

**Source:** [Tracking vs. no-tracking queries](https://learn.microsoft.com/en-us/ef/core/querying/tracking), [How queries work](https://learn.microsoft.com/en-us/ef/core/querying/how-query-works)

## Variants

- **Tracking** (default, `AsTracking`): its entities are tracked, except [types without a key](entity.md#rules).
- **No-tracking** (`AsNoTracking`): its entities are `Detached`, and a database record with the same type and key appearing several times in the result becomes several entity instances.
- **No-tracking with identity resolution** (`AsNoTrackingWithIdentityResolution`): its entities are `Detached`, and a database record with the same type and key appearing several times in the result is one entity instance.

## Relations

- belongs to one [DbContext](dbcontext.md) instance
- is translated by one [Database provider](database-provider.md)
- returns zero or more [Entities](entity.md) or other values

## Rules

- A query is sent to the database only when its results are consumed, for example by `ToListAsync` or `foreach`.
- A result that contains no entities is never tracked, with or without `AsNoTracking`.

## When to use

- Use tracking when the entities will be changed and saved with the same DbContext instance.
- Otherwise, when the query returns entities whose types have a key, use `AsNoTracking`, which skips the work of tracking, or `AsNoTrackingWithIdentityResolution` if a database record appearing several times must be the same entity instance.

## Example

```csharp
var books = await dbContext.Books.AsNoTracking().ToListAsync(); // read only
```
