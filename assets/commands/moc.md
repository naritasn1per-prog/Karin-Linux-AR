# TAGLINE

terminal audio player

# TLDR

**Start MOC**

```mocp```

**ابدأ الخادم فقط**

```mocp -S```

**Play file**

```mocp -l [file.mp3]```

**أضف إلى قائمة التشغيل**

```mocp -a [file.mp3]```

**Play/pause**

```mocp -G```

**Next track**

```mocp -f```

**Stop server**

```mocp -x```

# SYNOPSIS

**mocp** [_options_] [_files_]

# PARAMETERS

_FILES_
> ملفات صوتية لتشغيلها.

**-S**
> Start server.

**-l** _FILE_
> Play file.

**-a** _FILE_
> أضف إلى قائمة التشغيل.

**-G**
> Toggle play/pause.

**-f**
> Next track.

**-x**
> Stop server.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**moc** (Music On Console) is a terminal audio player. It uses a client-server architecture.

The tool plays in background. Supports many formats via plugins. ncurses interface.

# CAVEATS

Server runs separately. ncurses interface. Plugin-based format support.

# HISTORY

MOC was created to provide a console-based **music player** with background playback support.

# INSTALL

```apt: sudo apt install qtchooser```

```dnf: sudo dnf install qtchooser```

```apk: sudo apk add qt5-qtbase-dev```

```zypper: sudo zypper install moc```

```brew: brew install moc```

```nix: nix profile install nixpkgs#moc```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[mpd](/man/mpd)(1), [cmus](/man/cmus)(1), [mpv](/man/mpv)(1)

