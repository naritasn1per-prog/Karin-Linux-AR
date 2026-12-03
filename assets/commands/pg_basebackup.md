# TAGLINE

creates a base backup of a PostgreSQL cluster

# TLDR

**Create backup**

```pg_basebackup -D [backup_dir] -h [host] -U [user]```

**النسخ الاحتياطي مع التقدم**

```pg_basebackup -D [backup_dir] -P```

**Backup as tar**

```pg_basebackup -D [backup_dir] -Ft```

**Backup with WAL streaming**

```pg_basebackup -D [backup_dir] -X stream```

# SYNOPSIS

**pg_basebackup** [_options_]

# PARAMETERS

**-D**, **--pgdata** _dir_
> Backup destination.

**-h**, **--host** _host_
> مضيف خادم قاعدة البيانات.

**-U**, **--username** _user_
> Database user.

**-P**, **--progress**
> Show progress.

**-F**, **--format** _fmt_
> Output format (p=plain, t=tar).

**-X**, **--wal-method** _method_
> WAL inclusion (fetch, stream, none).

**-z**
> Compress tar output.

**-Z** _level_
> مستوى الضغط.

# DESCRIPTION

**pg_basebackup** creates a base backup of a PostgreSQL cluster. Foundation for point-in-time recovery and streaming replication setup. Includes all database files.

# INSTALL

```apk: sudo apk add postgresql17-client```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[pg_dump](/man/pg_dump)(1), [pg_restore](/man/pg_restore)(1)

