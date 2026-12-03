# TAGLINE

GNOME window manager

# TLDR

**Start Mutter**

```mutter```

**Replace running window manager**

```mutter --replace```

**Run in wayland mode**

```mutter --wayland```

**تشغيل في وضع متداخل**

```mutter --nested```

**Display version**

```mutter --version```

# SYNOPSIS

**mutter** [_options_]

# PARAMETERS

**--replace**
> Replace running window manager.

**--wayland**
> Run as Wayland compositor.

**--nested**
> Run nested in another session.

**--version**
> يعرض معلومات الإصدار.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**mutter** is the GNOME window manager. It handles window management and compositing.

The tool supports both X11 and Wayland. Core component of GNOME Shell.

# CAVEATS

GNOME specific. Requires GPU compositing. Usually run via GNOME Shell.

# HISTORY

Mutter is derived from **Metacity** and became the standard GNOME window manager with GNOME 3.

# INSTALL

```apt: sudo apt install mutter```

```dnf: sudo dnf install mutter```

```pacman: sudo pacman -S mutter```

```apk: sudo apk add mutter```

```zypper: sudo zypper install mutter```

```nix: nix profile install nixpkgs#mutter```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[muffin](/man/muffin)(1)

