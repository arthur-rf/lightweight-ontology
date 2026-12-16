# Database provider

**Status:** done

A database provider is a plug-in library that lets EF Core access one kind of database, while EF Core itself holds what is common to all databases.

**Also known as:** provider

**Source:** [Database providers](https://learn.microsoft.com/en-us/ef/core/providers/), [DbContext configuration](https://learn.microsoft.com/en-us/ef/core/dbcontext-configuration/), [Npgsql provider](https://www.npgsql.org/efcore/), [NuGet](https://www.nuget.org/packages/Npgsql.EntityFrameworkCore.PostgreSQL)

## Variants

- **SQL Server**: package `Microsoft.EntityFrameworkCore.SqlServer`, configured with `UseSqlServer`, maintained by Microsoft.
- **PostgreSQL**: package `Npgsql.EntityFrameworkCore.PostgreSQL`, configured with `UseNpgsql`, maintained by the Npgsql team.

## Relations

- is used by zero or more [DbContext](dbcontext.md) instances
- translates zero or more [Queries](query.md) into the language of its database
- is the target of zero or more [Migrations](migration.md)

## Rules

- LINQ and change tracking belong to EF Core, not to a database provider.
- Features specific to one database belong to its database provider, not to EF Core.
- Database providers are separate so that the code stays the same when the database changes, except for the [differences between databases](#actions), and each database provider covers only what is specific to its own (our interpretation; the official pages describe the split but state no reason).
- The database provider and EF Core must have the same major version.

## Actions

- **switch from SQL Server to PostgreSQL**: the developer does these steps on EF Core 10, which requires .NET 10 (combined from the sources above; there is no official checklist):
  1. Replace the package `Microsoft.EntityFrameworkCore.SqlServer` with `Npgsql.EntityFrameworkCore.PostgreSQL`, version 10.x.
  2. Replace `UseSqlServer(...)` with `UseNpgsql(...)` and use a PostgreSQL connection string.
  3. Adapt the code to the differences listed below.
  4. [Recreate the migrations](migration.md#actions) for PostgreSQL.

Differences to adapt in step 3:

- **Raw SQL and column types**: rewrite those written in SQL Server syntax.
- **[Row version](https://www.npgsql.org/efcore/modeling/concurrency.html)**: PostgreSQL has no auto-updating column for it, so map a `uint` property with `IsRowVersion()`, which uses the system column `xmin`.
- **[Date and time](https://www.npgsql.org/doc/types/datetime.html)**: writing a `DateTime` that is not UTC to a `timestamp with time zone` column throws an exception.
- **[Text comparison](https://www.npgsql.org/efcore/misc/collations-and-case-sensitivity.html)**: PostgreSQL is case-sensitive by default, so use `EF.Functions.ILike`, `citext`, or a collation where case must be ignored.

## Example

```csharp
// Before
options.UseSqlServer(connectionString);

// After
options.UseNpgsql(connectionString);
```
