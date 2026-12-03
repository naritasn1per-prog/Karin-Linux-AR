# TAGLINE

OpenPGP and PIV smartcard management

# TLDR

**List available smartcards**

```gpg-card list```

**Display card information**

```gpg-card info```

**Change PIN**

```gpg-card passwd```

**Set cardholder name**

```gpg-card name```

**Fetch public key from card URL**

```gpg-card fetch```

**توليد مفاتيح على بطاقة**

```gpg-card generate```

**Reset card to factory defaults**

```gpg-card factory-reset```

# SYNOPSIS

**gpg-card** [_options_] [_command_ [_args_]]

# SUBCOMMANDS

**list**
> List available cards and readers.

**info**
> Display card information.

**name**
> Set cardholder name.

**lang**
> تعيين تفضيل اللغة.

**url**
> Set public key URL.

**fetch**
> Fetch key from URL on card.

**passwd**
> Change PIN, Admin PIN, or Reset Code.

**generate**
> توليد مفاتيح على بطاقة.

**keytocard**
> Transfer key to card.

**forcesig**
> Toggle signature PIN requirement.

**factory-reset**
> Reset card to factory defaults.

# DESCRIPTION

**gpg-card** is a GnuPG tool for managing OpenPGP and PIV smartcards. It provides an interactive interface for configuring cards, managing PINs, generating keys, and transferring keys to smartcards.

Introduced in GnuPG 2.3 as a replacement for the older **gpg --card-edit** workflow, it offers a more streamlined command-line experience for smartcard operations.

# INSTALL

```apt: sudo apt install scdaemon```

```apk: sudo apk add gnupg-utils```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[gpg](/man/gpg)(1)
