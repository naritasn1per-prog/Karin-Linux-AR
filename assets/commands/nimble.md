# TAGLINE

nim package manager

# TLDR

**تثبيت حزمة**

```nimble install [package]```

**بناء المشروع**

```nimble build```

**Run project**

```nimble run```

**Initialize project**

```nimble init```

**البحث عن الحزم**

```nimble search [query]```

**سرد الحزم المثبّتة**

```nimble list --installed```

**Update packages**

```nimble refresh```

**تشغيل الاختبارات**

```nimble test```

# SYNOPSIS

**nimble** [_command_] [_options_]

# PARAMETERS

_COMMAND_
> Nimble command.

**install** _PKG_
> يثبّت الحزمة.

**build**
> Build current project.

**run**
> Build and run.

**init**
> Initialize new project.

**search** _QUERY_
> يبحث عن الحزم.

**test**
> يشغّل الاختبارات.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**nimble** is the Nim package manager. It installs dependencies and manages projects.

The tool handles package installation. Supports local and remote packages.

# CAVEATS

Requires Nim. Package registry based. nimble.directory for packages.

# HISTORY

Nimble was created as the **official package manager** for the Nim programming language.

# INSTALL

```apk: sudo apk add nimble```

```nix: nix profile install nixpkgs#nimble```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[nim](/man/nim)(1), [npm](/man/npm)(1), [cargo](/man/cargo)(1)

