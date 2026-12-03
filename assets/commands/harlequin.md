# TAGLINE

terminal-based SQL IDE supporting multiple database backends

# TLDR

**Connect to DuckDB database**

```harlequin [database.db]```

**Connect to SQLite database**

```harlequin -a sqlite [database.sqlite]```

**Connect to PostgreSQL**

```harlequin -a postgres -h [localhost] -p [5432] -U [user] -d [database]```

**Connect to MySQL**

```harlequin -a mysql -h [localhost] -p [3306] -U [user] --database [database]```

**Open in-memory DuckDB**

```harlequin```

**Query Parquet files**

```harlequin [data.parquet]```

**Connect with connection string**

```harlequin "postgresql://[user]:[pass]@[host]/[db]"```

**Set read-only mode**

```harlequin --read-only [database.db]```

# SYNOPSIS

**harlequin** [_options_] [_connection_]

# PARAMETERS

**-a**, **--adapter** _name_
> Database adapter: duckdb (default), sqlite, postgres, mysql, bigquery.

**-h**, **--host** _host_
> Database host.

**-p**, **--port** _port_
> Database port.

**-U**, **--user** _user_
> Database username.

**-d**, **--database** _name_
> اسم قاعدة البيانات.

**--password** _password_
> Database password.

**--read-only**
> Open connection in read-only mode.

**-t**, **--theme** _theme_
> Color theme name (any Textual theme).

**--limit** _rows_
> Default result row limit.

**-f**, **--profile** _name_
> Load a named profile from config file.

**--no-download-tzdata**
> Skip downloading timezone data for DuckDB.

**--help**
> يعرض معلومات المساعدة.

**--version**
> يعرض معلومات الإصدار.

# KEYBOARD COMMANDS

**Ctrl+Enter**
> Execute query.

**Ctrl+j**
> Execute query (alternative).

**Ctrl+o**
> افتح ملف الاستعلام.

**Ctrl+s**
> احفظ الاستعلام إلى ملف.

**F1-F10**
> التبديل بين علامات التبويب الاستعلام.

**Ctrl+n**
> علامة تبويب للاستعلام جديد.

**Ctrl+w**
> أغلق اللسان الحالي.

**Ctrl+e**
> Export results.

**Ctrl+q**
> إنهاء التنفيذ.

# DESCRIPTION

**harlequin** is a terminal-based SQL IDE supporting multiple database backends. It provides a rich interface for writing queries, exploring schemas, and viewing results.

The interface shows a schema browser, query editor with syntax highlighting, and results pane. Multiple query tabs enable working on several queries simultaneously.

DuckDB is the default adapter, enabling direct querying of Parquet, CSV, and JSON files. Other adapters connect to traditional databases like PostgreSQL, MySQL, and SQLite.

Query results display in a scrollable table with export options. History and autocomplete assist query writing. The schema browser shows tables, columns, and types.

Configuration via config file or environment variables sets defaults for themes, limits, and connection preferences.

# CAVEATS

Some adapters require additional packages. Large result sets may impact terminal performance. Keyboard shortcuts may conflict with terminal emulator bindings. Features vary by adapter.

# HISTORY

Harlequin was created by **Ted Conbeer** and first released in **2023**. Built with Textual framework, it provides a modern terminal SQL experience. The project grew from frustration with CLI database tools lacking visual feedback. It emphasizes the DuckDB ecosystem while supporting traditional databases. Active development continues with new adapters and features.

# INSTALL

```brew: brew install harlequin```

```nix: nix profile install nixpkgs#harlequin```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[duckdb](/man/duckdb)(1), [psql](/man/psql)(1), [mysql](/man/mysql)(1), [sqlite3](/man/sqlite3)(1)
