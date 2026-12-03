# TAGLINE

GNOME image viewer and browser

# TLDR

**افتح متصفح الصور**

```gthumb```

**افتح مجلداً محدداً**

```gthumb [/path/to/photos]```

**افتح صورة محددة**

```gthumb [image.jpg]```

**Start slideshow**

```gthumb --slideshow [folder]```

**استيراد من الكاميرا**

```gthumb --import-photos```

# SYNOPSIS

**gthumb** [_options_] [_files_]

# PARAMETERS

_FILES_
> الملفات أو المجلدات لفتحها.

**--slideshow**
> Start slideshow.

**--import-photos**
> Import from device.

**--fullscreen**
> Start in fullscreen.

**-n**, **--new-window**
> افتح نافذة جديدة.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**gThumb** is a GNOME image viewer and browser. It supports viewing, organizing, and editing photos with features like slideshows and batch operations.

The application handles common image formats and provides tools for resizing, cropping, and color adjustment. It integrates with GNOME desktop.

# CAVEATS

GNOME dependencies. Some features require plugins. Memory usage scales with library size.

# HISTORY

gThumb was created by **Paolo Bacchilega** as an image viewer for the **GNOME** desktop environment.

# INSTALL

```apt: sudo apt install gthumb```

```dnf: sudo dnf install gthumb```

```pacman: sudo pacman -S gthumb```

```apk: sudo apk add gthumb```

```zypper: sudo zypper install gthumb```

```nix: nix profile install nixpkgs#gthumb```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[eog](/man/eog)(1), [feh](/man/feh)(1)
