# TAGLINE

extracts printable GPG key data

# TLDR

**Extract secret from GPG key**

```paperkey --secret-key [secret.gpg] --output [paperkey.txt]```

**استعادة من النسخ الاحتياطي للورق**

```paperkey --pubring [public.gpg] --secrets [paperkey.txt] --output [restored.gpg]```

**Output in base16**

```paperkey --secret-key [secret.gpg] --output-type base16```

# SYNOPSIS

**paperkey** [_options_]

# PARAMETERS

**--secret-key** _FILE_
> ملف المفتاح السري.

**--pubring** _FILE_
> Public keyring for restore.

**--secrets** _FILE_
> Paper backup file.

**--output** _FILE_
> ملف المخرجات.

**--output-type** _TYPE_
> Output format (raw, base16).

# DESCRIPTION

**paperkey** extracts printable GPG key data. Creates paper backups.

The tool enables offline key storage. Requires public key to restore.

# CAVEATS

Requires public key for restore. Print and store securely.

# HISTORY

paperkey was created for **paper-based GPG key** backup and recovery.

# INSTALL

```apt: sudo apt install paperkey```

```dnf: sudo dnf install paperkey```

```pacman: sudo pacman -S paperkey```

```zypper: sudo zypper install paperkey```

```brew: brew install paperkey```

```nix: nix profile install nixpkgs#paperkey```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[gpg](/man/gpg)(1), [gpg2](/man/gpg2)(1)

