# Entity

**Status:** done

An entity is an object whose type is mapped to the database by the [model](dbcontext.md#properties) of a [DbContext](dbcontext.md).

**Source:** [EntityState](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.entitystate), [Explicit tracking](https://learn.microsoft.com/en-us/ef/core/change-tracking/explicit-tracking), [Basic save](https://learn.microsoft.com/en-us/ef/core/saving/basic), [Identity resolution](https://learn.microsoft.com/en-us/ef/core/change-tracking/identity-resolution), [EF Core 10 source: `InternalEntryBase.AcceptChanges`](https://github.com/dotnet/efcore/blob/release/10.0/src/EFCore/ChangeTracking/Internal/InternalEntryBase.cs)

## Properties

- **key**: the value that identifies the entity in the database.
- **state** (`EntityState`): the entity's situation in one DbContext instance, with exactly one of these values:
  - `Detached`: not tracked; `SaveChanges` ignores it.
  - `Added`: tracked and not yet in the database; `SaveChanges` inserts it.
  - `Unchanged`: tracked, in the database, with no change detected; `SaveChanges` does nothing to it unless it detects one.
  - `Modified`: tracked, in the database, with at least one property marked as modified; `SaveChanges` updates it.
  - `Deleted`: tracked, in the database, and marked for deletion; `SaveChanges` deletes it.

## Relations

- its type is mapped by one or more [DbContext](dbcontext.md) models
- is tracked by zero or one [Change tracker](change-tracker.md) per DbContext instance
- is returned by zero or more [Queries](query.md)

## Life cycle

- `Detached` changes to `Unchanged` when its type has a key and either a tracking query returns the entity or `Attach` is called with a key that is not store-generated or has a value, unless [another instance with the same type and key is already tracked](change-tracker.md#rules).
- `Detached` changes to `Added` when its type has a key and either `Add` is called or `Attach` or `Update` is called with a store-generated key that has no value, unless [another instance with the same type and key is already tracked](change-tracker.md#rules).
- `Detached` changes to `Modified` when its type has a key, `Update` is called, and the key is not store-generated or has a value, unless [another instance with the same type and key is already tracked](change-tracker.md#rules).
- `Unchanged` changes to `Modified` when a changed property value is detected.
- `Unchanged` or `Modified` changes to `Deleted` when `Remove` is called.
- `Detached` changes to `Deleted` when its type has a key and `Remove` is called, unless [another instance with the same type and key is already tracked](change-tracker.md#rules).
- `Added` changes to `Detached` when `Remove` is called.
- `Added` or `Modified` changes to `Unchanged` when `SaveChanges` succeeds.
- `Deleted` changes to `Detached` when `SaveChanges` succeeds.

## Rules

- An entity type without a key is never tracked, so its objects are always `Detached`.

## Actions

- **save a detached entity without loading it first**: the application calls `Update` and then `SaveChanges`, which writes every property, changed or not.
- **save only the changed values of a detached entity**: the application loads the tracked entity, calls `dbContext.Entry(tracked).CurrentValues.SetValues(detached)`, and then calls `SaveChanges`.
