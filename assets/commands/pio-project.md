# TAGLINE

inspects PlatformIO project configuration and metadata

# TLDR

**Show project configuration**

```pio project config```

**اعرض بيانات المشروع الوصفية**

```pio project metadata -e [uno]```

**Initialize project data**

```pio project init```

# SYNOPSIS

**pio project** _command_ [_options_]

# PARAMETERS

**config**
> Show project configuration.

**metadata**
> Show project metadata.

**init**
> يهيّئ المشروع.

**-e**, **--environment** _name_
> Target environment.

**-d**, **--project-dir** _dir_
> Project directory.

**--json-output**
> يعرض المخرجات بتنسيق JSON.

# DESCRIPTION

**pio project** inspects PlatformIO project configuration and metadata. Shows parsed platformio.ini settings, resolved dependencies, and build information.

# INSTALL

```aur: yay -S pio```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[pio-init](/man/pio-init)(1), [pio-run](/man/pio-run)(1)

