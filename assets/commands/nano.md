# TAGLINE

simple text editor

# TLDR

**فتح ملف**

```nano [file.txt]```

**Open at specific line**

```nano +[10] [file.txt]```

**Open read-only**

```nano -v [file.txt]```

**مكّن أرقام الأسطر**

```nano -l [file.txt]```

**Disable line wrapping**

```nano -w [file.txt]```

**فتح مع النسخ الاحتياطي**

```nano -B [file.txt]```

**اضبط حجم اللسان**

```nano -T [4] [file.txt]```

# SYNOPSIS

**nano** [_options_] [_file_]

# PARAMETERS

_FILE_
> ملف إلى تحرير.

**+** _LINE_
> Start at line number.

**-v**
> View mode (read-only).

**-l**
> يعرض أرقام الأسطر.

**-w**
> Don't wrap long lines.

**-B**
> إنشاء ملفات النسخ الاحتياطي.

**-T** _NUM_
> Tab size.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**nano** is a simple text editor. It provides an easy-to-use terminal editor.

The tool shows shortcuts at bottom. Beginner-friendly alternative to vi/vim.

# CAVEATS

Less powerful than vim/emacs. Ctrl-based shortcuts. Config in ~/.nanorc.

# HISTORY

nano was created as a **free replacement** for the Pico editor, part of the GNU project since 2001.

# INSTALL

```apt: sudo apt install nano```

```dnf: sudo dnf install nano```

```pacman: sudo pacman -S nano```

```apk: sudo apk add nano```

```zypper: sudo zypper install nano```

```brew: brew install nano```

```nix: nix profile install nixpkgs#nano```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[vim](/man/vim)(1), [emacs](/man/emacs)(1), [pico](/man/pico)(1)

