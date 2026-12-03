# TAGLINE

server-side music player

# TLDR

**Start MPD**

```mpd```

**التشغيل باستخدام ملف إعدادات**

```mpd [~/.config/mpd/mpd.conf]```

**Kill running MPD**

```mpd --kill```

**التشغيل في المقدّمة**

```mpd --no-daemon```

**عرض الإصدار**

```mpd --version```

**مخرجات مفصّلة**

```mpd --verbose```

# SYNOPSIS

**mpd** [_options_] [_config_file_]

# PARAMETERS

_CONFIG_FILE_
> مسار ملف الإعدادات.

**--kill**
> Kill running MPD instance.

**--no-daemon**
> يشغّل العملية في المقدّمة.

**--verbose**
> يفعّل المخرجات المفصّلة.

**--version**
> يعرض معلومات الإصدار.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**mpd** (Music Player Daemon) is a server-side music player. It plays audio and manages playlists.

The tool runs as a daemon. Clients like mpc or ncmpcpp connect to control playback.

# CAVEATS

Server-side only. Requires client to control. Configuration needed for audio output.

# HISTORY

MPD was created as a **flexible music server** allowing multiple client interfaces and remote control.

# INSTALL

```apt: sudo apt install mpd```

```dnf: sudo dnf install mpd```

```pacman: sudo pacman -S mpd```

```apk: sudo apk add mpd```

```zypper: sudo zypper install mpd```

```brew: brew install mpd```

```nix: nix profile install nixpkgs#mpd```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[mpc](/man/mpc)(1), [ncmpcpp](/man/ncmpcpp)(1), [pulseaudio](/man/pulseaudio)(1)

