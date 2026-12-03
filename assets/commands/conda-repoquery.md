# TAGLINE

advanced package query tool

# TLDR

**البحث عن الحزم**

```conda repoquery search [package_name]```

**أظهر تبعيات الحزمة**

```conda repoquery depends [package_name]```

**Show what depends on a package**

```conda repoquery whoneeds [package_name]```

# SYNOPSIS

**conda** **repoquery** _subcommand_ [_options_] [_query_]

# SUBCOMMANDS

**search**
> Search for packages.

**depends**
> أظهر تبعيات الحزمة.

**whoneeds**
> إظهار التبعيات العكسية.

# CONFIGURATION

**~/.condarc**
> إعدادات conda على مستوى المستخدم للقنوات وإعدادات الحزم وخيارات محلّل التبعيات.

**/opt/conda/.condarc**
> إعدادات conda على مستوى النظام.

# DESCRIPTION

**conda repoquery** provides advanced package querying capabilities using libmamba. It can search repositories and analyze dependency relationships.

# CAVEATS

Requires libmamba solver. May not be available in older conda versions.

# SEE ALSO

[conda](/man/conda)(1), [conda-search](/man/conda-search)(1)

# RESOURCES

```[Source code](https://github.com/conda/conda)```

```[Homepage](https://docs.conda.io)```

```[Documentation](https://docs.conda.io/projects/conda/en/stable/commands/index.html)```

<!-- verified: 2026-06-23 -->
