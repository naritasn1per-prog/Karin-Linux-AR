# TAGLINE

extracts RCS keywords from files

# TLDR

**Show RCS keywords**

```ident [file]```

**معالجة عدة ملفات**

```ident [file1] [file2]```

**الوضع الصامت**

```ident -q [file]```

**Show version keyword only**

```ident -V [file]```

# SYNOPSIS

**ident** [_options_] [_files_]

# PARAMETERS

_FILES_
> Files to scan.

**-q**
> الوضع الصامت.

**-V**
> Show version only.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**ident** extracts RCS keywords from files. It finds and displays embedded version control information like $Id$ and $Revision$.

The tool scans binary and text files for RCS keyword patterns. It's used to identify file versions in builds.

# CAVEATS

Part of RCS package. Keywords must be expanded. Historical tool.

# HISTORY

ident is part of **RCS** (Revision Control System), predating modern version control systems.

# INSTALL

```apt: sudo apt install rcs```

```dnf: sudo dnf install rcs```

```pacman: sudo pacman -S rcs```

```apk: sudo apk add rcs```

```zypper: sudo zypper install rcs```

```brew: brew install rcs```

```nix: nix profile install nixpkgs#rcs```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[rcs](/man/rcs)(1), [ci](/man/ci)(1), [co](/man/co)(1)
