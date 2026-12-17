# Storage

**Status:** active

What the application calls to keep files, wherever they are. What is specific to one place
belongs to a [Driver](driver.md).

## Relations

- uses exactly one [Driver](driver.md), chosen by configuration

## What it does

The application identifies each file by a key.

**Keeps files**

- **[R1]** The application calls only the storage, never a [driver](driver.md).
- **[R2]** The storage saves a file, unless its key is already in use.
- **[R3]** The storage reads or deletes a file only if its key exists.

**Shares files**

- **[R4]** The storage creates a temporary link to a file if its key exists and the driver supports
  links.
