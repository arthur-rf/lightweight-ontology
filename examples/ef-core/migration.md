# Migration

**Status:** done

A migration is a versioned change to the database schema that brings it in line with the [model](dbcontext.md#properties) of a [DbContext](dbcontext.md).

**Source:** [Migrations](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/), [Managing migrations](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/managing), [Migrations with multiple providers](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/providers)

## Properties

- **operations** (`Up`, `Down`): the schema changes to apply and to revert.

## Relations

- belongs to one [DbContext](dbcontext.md) class
- is scaffolded for one [Database provider](database-provider.md)

## How it works

1. `dotnet ef migrations add <Name>` compares the current [model](dbcontext.md#properties) with the model snapshot (the saved copy of the model from the previous migration) and writes the differences as a migration.
2. `dotnet ef database update` applies the migrations that the database's history table does not list, and records them there.

## Rules

- The tools scaffold a migration only for the database provider configured in the DbContext.
- Supporting two database providers requires one set of migrations for each.

## Actions

- **recreate for another database provider**: after changing the database provider, the developer does these steps, which apply when the old database provider is no longer used:
  1. Copy any custom migration code that is still needed, because the next step loses it.
  2. Delete the `Migrations` folder, including the model snapshot.
  3. Run `dotnet ef migrations add InitialCreate`.
  4. Run `dotnet ef database update` against the new, empty database.
