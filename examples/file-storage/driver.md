# Driver

**Status:** active

The part that makes a [Storage](storage.md) work with one specific place to keep files.

**Also known as:** adapter, provider

## Properties

- **supports links**: `yes` or `no`

## Variants

- **Local disk**: keeps files in a folder; `supports links` is `no`.
- **Remote service**: keeps files on another server; `supports links` is `yes`.

## Implementations

- **S3**: a remote service.

## Relations

- is used by zero or more [Storages](storage.md)

## What it does

**Keeps files in one place**

- **[R1]** Every driver provides save, read, and delete. It provides temporary
  links exactly when `supports links` is `yes`.

**Reports problems**

- **[R2]** Every driver reports a key already in use, and a key that no file has, with the
  same errors as every other driver.
