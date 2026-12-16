# EF Core

How EF Core 10 reads and saves data, and how it works with different databases.

## Questions

1. What is a DbContext, and what does it relate to?
2. How does EF Core know what changed when `SaveChanges` is called?
3. In which states can an entity be?
4. When should `AsNoTracking` be used?
5. Why is the database provider separate?
6. How does an application switch from SQL Server to PostgreSQL?

## Concepts

| Concept | Status | Pending |
| --- | --- | --- |
| [DbContext](dbcontext.md) | done | |
| [Entity](entity.md) | done | |
| [Change tracker](change-tracker.md) | done | |
| [Query](query.md) | done | |
| [Database provider](database-provider.md) | done | |
| [Migration](migration.md) | done | |

## Out of scope

- Copying data between databases: changing the database provider does not move data.
- Transactions: no question above depends on controlling one explicitly.
- Model configuration and dependency injection registration: no question above depends on them.
