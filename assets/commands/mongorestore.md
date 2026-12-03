# TAGLINE

restores MongoDB data from mongodump output

# TLDR

**Restore from dump directory**

```mongorestore [dump/]```

**استعادة قاعدة بيانات محددة**

```mongorestore --db=[database] [dump/database/]```

**استعد إلى المضيف البعيد**

```mongorestore --host=[hostname] --port=[27017] [dump/]```

**استعادة مع قطرة**

```mongorestore --drop [dump/]```

**Restore from archive**

```mongorestore --archive=[backup.archive]```

# SYNOPSIS

**mongorestore** [_options_] [_directory_]

# PARAMETERS

**--db** _name_
> اسم قاعدة بيانات الهدف.

**--collection** _name_
> Target collection.

**--drop**
> Drop collections before restore.

**--host** _host_
> MongoDB host.

**--archive** _file_
> Restore from archive file.

**--gzip**
> Decompress gzipped input.

# DESCRIPTION

**mongorestore** restores MongoDB data from mongodump output. Part of MongoDB Database Tools. Restores BSON files to MongoDB collections. Supports full and selective restoration.

# INSTALL

```apk: sudo apk add mongodb-tools```

```nix: nix profile install nixpkgs#mongodb-tools```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[mongodump](/man/mongodump)(1), [mongoexport](/man/mongoexport)(1)

