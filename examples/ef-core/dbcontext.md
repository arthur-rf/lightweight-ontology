# DbContext

**Status:** done

A DbContext class defines the model and sets for a database, and each DbContext instance is one short session with the database used to query and save entities as a single unit of work.

**Also known as:** context

**Source:** [DbContext configuration](https://learn.microsoft.com/en-us/ef/core/dbcontext-configuration/), [DbContext API](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.dbcontext), [Modeling](https://learn.microsoft.com/en-us/ef/core/modeling/), [Transactions](https://learn.microsoft.com/en-us/ef/core/saving/transactions)

## Properties

- **options** (`DbContextOptions`): the configuration of the DbContext, including its database provider and connection string.
- **model** (`Model`): the description of how entity types map to the database.
- **sets** (`DbSet<TEntity>`): one property per entity type that the application queries or saves through the DbContext.

## Relations

- uses exactly one [Database provider](database-provider.md) per instance
- has one [Change tracker](change-tracker.md) per instance
- maps one or more [Entity](entity.md) types through its model per class
- runs zero or more [Queries](query.md) per instance
- has zero or more [Migrations](migration.md) per class

## Life cycle

- An instance starts when it is created and ends when it is disposed.

## Rules

- A DbContext instance is not thread-safe and does not support parallel operations.

## Actions

- **SaveChanges** (`SaveChanges` / `SaveChangesAsync`): the application calls it to write all pending changes found by the [Change tracker](change-tracker.md); if the database provider supports transactions, all pending changes share one transaction unless explicit transaction control is configured, and any failure rolls all of them back; otherwise, any change written before a failure remains saved.

## Example

```csharp
public class LibraryContext(DbContextOptions<LibraryContext> options) : DbContext(options)
{
    public DbSet<Book> Books => Set<Book>();
}
```
