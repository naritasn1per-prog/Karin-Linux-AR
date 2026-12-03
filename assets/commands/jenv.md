# TAGLINE

manages multiple Java JDK installations and sets JAVA_HOME automatically

# TLDR

**Add a JDK**

```jenv add [/path/to/java/home]```

**سرد الإصدارات المثبّتة**

```jenv versions```

**اعرض النسخة الحالية**

```jenv version```

**Set global Java version**

```jenv global [11.0.20]```

**Set local version for directory**

```jenv local [17.0.1]```

**Set version for current shell**

```jenv shell [11.0.20]```

**مكّن ملحق**

```jenv enable-plugin [export]```

**التحقّق من الإعدادات**

```jenv doctor```

# SYNOPSIS

**jenv** _command_ [_arguments_]

# SUBCOMMANDS

**add** _path_
> Add a JDK installation.

**versions**
> يسرد الإصدارات المتاحة.

**version**
> اعرض النسخة الحالية النشطة.

**global** _version_
> عيّن النسخة الافتراضية العالمية.

**local** _version_
> Set directory-specific version.

**shell** _version_
> Set version for current shell.

**enable-plugin** _name_
> Enable a plugin.

**disable-plugin** _name_
> عطّل ملحق.

**doctor**
> Verify configuration.

# DESCRIPTION

**jenv** manages multiple Java JDK installations and sets JAVA_HOME automatically. It does not install JDKs itself. Version priority: shell > local > global. Use the **export** plugin for JAVA_HOME support. Creates **.java-version** files for local versions.

# INSTALL

```pacman: sudo pacman -S jenv```

```brew: brew install jenv```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[java](/man/java)(1)

