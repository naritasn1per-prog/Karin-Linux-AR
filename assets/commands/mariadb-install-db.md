# TAGLINE

initializes the MariaDB data directory and system tables

# TLDR

**Initialize MariaDB data directory**

```mariadb-install-db```

**Initialize with specific user**

```mariadb-install-db --user=[mysql]```

**Initialize with custom data directory**

```mariadb-install-db --datadir=[/var/lib/mysql]```

**Initialize with specific base directory**

```mariadb-install-db --basedir=[/usr]```

# SYNOPSIS

**mariadb-install-db** [_options_]

# PARAMETERS

**--user** _user_
> مستخدم لملفات قاعدة البيانات.

**--datadir** _dir_
> مسار مجلد البيانات.

**--basedir** _dir_
> MariaDB base directory.

**--defaults-file** _file_
> ملف الإعدادات.

**--auth-root-authentication-method** _method_
> Root authentication method.

**--skip-test-db**
> Don't create test database.

# DESCRIPTION

**mariadb-install-db** initializes the MariaDB data directory and system tables. Required before first server start. Creates privilege tables and default databases. Replaces mysql_install_db in MariaDB.

# INSTALL

```apt: sudo apt install mariadb-server-core```

```dnf: sudo dnf install mariadb```

```pacman: sudo pacman -S mariadb```

```apk: sudo apk add mariadb```

```zypper: sudo zypper install mariadb```

```brew: brew install mariadb```

```nix: nix profile install nixpkgs#mariadb```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[mariadb](/man/mariadb)(1)

