# TAGLINE

SQLite CLI with auto-completion

# TLDR

**اتصل بقاعدة البيانات**

```litecli [database.db]```

**إنشاء قاعدة بيانات جديدة**

```litecli [new.db]```

**Execute query**

```litecli [database.db] -e "[SELECT * FROM table]"```

**Use specific output format**

```litecli [database.db] --table```

**Connect to in-memory database**

```litecli :memory:```

**Run SQL file**

```litecli [database.db] < [script.sql]```

# SYNOPSIS

**litecli** [_options_] [_database_]

# PARAMETERS

_DATABASE_
> SQLite database file path.

**-e**, **--execute** _QUERY_
> تنفيذ الاستعلام والخروج.

**--table**
> Output as table format.

**--csv**
> Output as CSV.

**--auto-vertical-output**
> Automatically switch to vertical output for wide rows.

**-l**, **--list-dsn**
> List configured DSNs.

**--llm-api-key** _KEY_
> API key for AI-assisted SQL features.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**litecli** is a SQLite CLI with auto-completion. It provides syntax highlighting and intelligent suggestions.

The tool offers a better interactive experience than sqlite3 with multiline editing and history.

# CAVEATS

Python-based. Requires pip install. For SQLite databases only.

# HISTORY

litecli was inspired by **pgcli** and **mycli**, bringing similar enhanced CLI features to SQLite.

# INSTALL

```dnf: sudo dnf install litecli```

```apk: sudo apk add litecli```

```brew: brew install litecli```

```nix: nix profile install nixpkgs#litecli```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[sqlite3](/man/sqlite3)(1), [mycli](/man/mycli)(1), [pgcli](/man/pgcli)(1)

