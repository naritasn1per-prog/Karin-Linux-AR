# TAGLINE

Generate Tarsnap encryption keys

# TLDR

**توليد مفتاح جديد**

```tarsnap-keygen --keyfile [/root/tarsnap.key] --user [email@example.com] --machine [hostname]```

**توليد مع عبارة المرور**

```tarsnap-keygen --keyfile [/root/tarsnap.key] --user [email@example.com] --machine [hostname] --passphrased```

# SYNOPSIS

**tarsnap-keygen** [_options_]

# PARAMETERS

**--keyfile** _path_
> Output key file path.

**--user** _email_
> Tarsnap account email.

**--machine** _name_
> معرّف اسم الآلة.

**--passphrased**
> تشفير المفتاح مع عبارة المرور.

# DESCRIPTION

**tarsnap-keygen** generates encryption keys for Tarsnap backup service. Creates machine-specific keys for encrypted, deduplicated backups. Keys are required for tarsnap operations.

# CAVEATS

Keep the key file secure and backed up. Losing the key means losing access to backups.

# INSTALL

```pacman: sudo pacman -S tarsnap```

```brew: brew install tarsnap```

```nix: nix profile install nixpkgs#tarsnap```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[tarsnap](/man/tarsnap)(1)

