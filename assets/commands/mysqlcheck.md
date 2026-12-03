# TAGLINE

checks, repairs, and optimizes MySQL tables

# TLDR

**تحقق من جميع الجداول في قاعدة البيانات**

```mysqlcheck -u [user] -p [database]```

**تحقق من جميع قواعد البيانات**

```mysqlcheck -u [user] -p --all-databases```

**Repair tables**

```mysqlcheck -u [user] -p --repair [database]```

**Optimize tables**

```mysqlcheck -u [user] -p --optimize [database]```

**Analyze tables**

```mysqlcheck -u [user] -p --analyze [database]```

**Check specific table**

```mysqlcheck -u [user] -p [database] [table]```

**Auto repair**

```mysqlcheck -u [user] -p --auto-repair [database]```

# SYNOPSIS

**mysqlcheck** [_options_] [_database_] [_tables_]

# PARAMETERS

_DATABASE_
> اسم قاعدة البيانات.

_TABLES_
> Specific tables to check.

**--all-databases**
> تحقق من جميع قواعد البيانات.

**--repair**
> Repair corrupted tables.

**--optimize**
> Optimize tables.

**--analyze**
> Analyze tables.

**--auto-repair**
> Auto repair issues.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**mysqlcheck** checks, repairs, and optimizes MySQL tables. It maintains database integrity.

The tool runs CHECK, REPAIR, ANALYZE, and OPTIMIZE. Essential for database maintenance.

# CAVEATS

May lock tables. Backup before repair. Some engines don't support all operations.

# HISTORY

mysqlcheck is part of the **MySQL** distribution for table maintenance and repair operations.

# INSTALL

```apk: sudo apk add mariadb-client```

```zypper: sudo zypper install mariadb-client```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[mysql](/man/mysql)(1), [mysqladmin](/man/mysqladmin)(1), [mysqldump](/man/mysqldump)(1)

