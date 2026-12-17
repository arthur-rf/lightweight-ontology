# Storage

**Status:** active

What the application calls to keep files, wherever they are. What is specific to one place
belongs to a [Driver](driver.md).

## Relations

- uses exactly one [Driver](driver.md), chosen by configuration

## Rules

- **[R1]** The application calls only the storage, never a [driver](driver.md).

## Actions

All done by the application, which identifies each file by a key.

- **[A1] save**: refused if the key is already in use.
- **[A2] read**: refused if no file has the key.
- **[A3] delete**: refused if no file has the key.
- **[A4] create a temporary link**: refused if no file has the key,
  or if the [driver](driver.md) does not support links.
