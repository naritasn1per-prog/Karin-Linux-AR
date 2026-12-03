# TAGLINE

Elixir version manager

# TLDR

**سرد الإصدارات المثبّتة**

```exenv versions```

**سرد الإصدارات المتاحة**

```exenv install --list```

**Install a version**

```exenv install [1.14.0]```

**Set global version**

```exenv global [1.14.0]```

**عيّن الإصدار المحلي**

```exenv local [1.14.0]```

**اعرض النسخة الحالية**

```exenv version```

**Rehash shims**

```exenv rehash```

# SYNOPSIS

**exenv** _command_ [_args_]

# SUBCOMMANDS

**versions**
> يسرد الإصدارات المثبّتة.

**version**
> اعرض النسخة الحالية.

**install**
> Install a version.

**uninstall**
> Uninstall a version.

**global**
> Set global version.

**local**
> Set directory-local version.

**shell**
> Set shell-specific version.

**rehash**
> Rehash exenv shims.

**which**
> Show path to executable.

# DESCRIPTION

**exenv** manages multiple Elixir versions. Allows switching between versions per-project or globally. Similar to rbenv for Ruby.

# CONFIGURATION

**~/.exenv/version**
> Global default Elixir version.

**.exenv-version**
> Directory-local Elixir version file, written by `exenv local`.

# SEE ALSO

[elixir](/man/elixir)(1), [mix](/man/mix)(1), [rbenv](/man/rbenv)(1)

# RESOURCES

```[Source code](https://github.com/mururu/exenv)```

<!-- verified: 2026-07-15 -->
