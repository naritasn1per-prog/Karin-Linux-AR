# TAGLINE

Simplified CLI for HashiCorp Vault

# TLDR

**اكتب سرًا**

```safe set [secret/path] [key]=[value]```

**اقرأ سر**

```safe get [secret/path]```

**قائمة بجميع المسارات السرية كشجرة**

```safe tree```

**حذف سر**

```safe rm [secret/path]```

**Target a Vault server**

```safe target [https://vault-url] [alias]```

**Authenticate against the current Vault**

```safe auth [ldap|token|github]```

**انسخ سرًا إلى مسار جديد**

```safe cp [secret/old/path] [secret/new/path]```

**توليد كلمة مرور عشوائية**

```safe gen [secret/path] [key]```

# SYNOPSIS

**safe** _command_ [_options_] [_args_]

# PARAMETERS

**set** (alias: **write**)
> Write or update a secret at a path.

**get** (alias: **read**)
> Read and display a secret.

**rm** (alias: **delete**)
> حذف واحد أو أكثر من المسارات السرية.

**tree**
> Print a tree listing of all reachable keys.

**paths**
> Print a flat listing of all reachable keys.

**target**
> Set or list Vault targets.

**auth**
> Authenticate against the currently targeted Vault.

**export**
> تصدير الأسرار إلى ملف النسخ الاحتياطي.

**import**
> استورد الأسرار من ملف النسخ الاحتياطي.

**cp** (alias: **copy**)
> Copy a secret from one path to another.

**mv** (alias: **move**)
> Move a secret from one path to another.

**gen**
> توليد سر عشوائي.

**ssh**
> Generate a new SSH RSA keypair.

**rsa**
> Generate a new RSA keypair.

# DESCRIPTION

**safe** is a user-friendly command-line interface for HashiCorp Vault that simplifies common secret management operations. It wraps the Vault API with intuitive commands for reading, writing, and organizing secrets without needing to understand the full Vault CLI syntax.

The tool supports multiple authentication methods including LDAP, GitHub tokens, and direct token authentication. Once targeted and authenticated against a Vault server, secrets can be managed using simple commands like **set**, **get**, and **rm**. The **tree** command provides a hierarchical view of all secret paths for easy browsing.

Secrets can be exported and imported for backup purposes or migration between Vault instances. The **target** command manages connections to multiple Vault servers, allowing quick switching between environments.

# CAVEATS

Requires Vault access. Authentication needed. Permissions vary.

# HISTORY

**safe** was created by Stark & Wayne as a user-friendly CLI for HashiCorp Vault, simplifying secret management operations.

# INSTALL

```nix: nix profile install nixpkgs#safe```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[vault](/man/vault)(1), [pass](/man/pass)(1), [aws](/man/aws)(1)
