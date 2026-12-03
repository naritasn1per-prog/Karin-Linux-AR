# TAGLINE

Ruby version manager for multiple installations

# TLDR

**Install Ruby version**

```rvm install [3.2.0]```

**سرد الإصدارات المثبّتة**

```rvm list```

**استخدم إصدارًا محددًا**

```rvm use [3.2.0]```

**عيّن الإصدار الافتراضي**

```rvm use [3.2.0] --default```

**Create gemset**

```rvm gemset create [myproject]```

**Use version with gemset**

```rvm use [3.2.0]@[myproject]```

**سرد الإصدارات المتاحة**

```rvm list known```

# SYNOPSIS

**rvm** [_options_] _command_ [_args_...]

# DESCRIPTION

**rvm** (Ruby Version Manager) manages multiple Ruby installations and gemsets. It handles Ruby installation, version switching, and isolated gem environments.

The tool modifies shell environment to switch between Ruby versions and provides gemsets for project-specific gem isolation.

# PARAMETERS

**install** _version_
> Install Ruby version.

**use** _version_
> Switch to version.

**list**
> يسرد الإصدارات المثبّتة.

**list known**
> يسرد الإصدارات المتاحة.

**gemset create** _name_
> Create gemset.

**gemset use** _name_
> Use gemset.

**gemset list**
> List gemsets.

**--default**
> Set as default.

**implode**
> Remove RVM completely.

# CAVEATS

Modifies shell initialization. Can conflict with system Ruby. Gemsets add complexity. Some prefer rbenv's simpler approach.

# HISTORY

**RVM** was created by **Wayne E. Seguin** in **2009** to simplify Ruby version management. It became the dominant Ruby version manager before rbenv offered a simpler alternative. Now maintained by **Michal Papis**.

# INSTALL

```dnf: sudo dnf install rvm```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[ruby](/man/ruby)(1), [gem](/man/gem)(1), [rbenv](/man/rbenv)(1), [bundler](/man/bundler)(1)
