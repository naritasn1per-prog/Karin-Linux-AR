# TAGLINE

compresses files using the Lempel-Ziv-Markov chain Algorithm

# TLDR

**Compress file**

```lzma [file]```

**فك ضغط ملف**

```lzma -d [file.lzma]```

**حافظ على الملف الأصلي**

```lzma -k [file]```

**Compress to stdout**

```lzma -c [file] > [file.lzma]```

**Set compression level**

```lzma -9 [file]```

**List** information about a compressed file

```lzma -l [file.lzma]```

**التحقّق من سلامة الأرشيف**

```lzma -t [file.lzma]```

# SYNOPSIS

**lzma** [_options_] [_files_...]

# PARAMETERS

**-d**, **--decompress**
> يفك الضغط.

**-z**, **--compress**
> Compress (default).

**-k**, **--keep**
> احتفظ بالملفات الأصلية.

**-c**, **--stdout**
> يكتب إلى الإخراج القياسي stdout.

**-1** to **-9**
> مستوى الضغط.

**-e**, **--extreme**
> Maximum compression.

**-t**, **--test**
> يتحقّق من سلامة البيانات.

**-f**, **--force**
> يفرض استبدال المحتوى الموجود.

**-v**, **--verbose**
> Verbose mode; show compression ratio and other details.

**-q**, **--quiet**
> Suppress warnings; specify twice to suppress errors too.

**-l**, **--list**
> List information about compressed files.

**-T**, **--threads** _NUM_
> Set number of worker threads (0 for auto-detect based on CPU cores).

# DESCRIPTION

**lzma** compresses files using the Lempel-Ziv-Markov chain Algorithm. It provides high compression ratios at the cost of slower compression speed.

The lzma command is typically a symlink to xz, which supports the legacy .lzma format alongside the newer .xz format.

# COMPARISON

```
Tool     Compression  Speed
gzip     Medium       Fast
bzip2    Good         Medium
lzma/xz  Best         Slow
```

# CAVEATS

Slower compression than gzip. High memory usage at extreme levels. Legacy format; prefer xz for new files.

# HISTORY

LZMA was developed by **Igor Pavlov** for the 7-Zip archiver in **1998**. The algorithm was later standardized and the xz format created as a modern container.

# INSTALL

```dnf: sudo dnf install xz```

```pacman: sudo pacman -S xz```

```apk: sudo apk add xz```

```zypper: sudo zypper install xz```

```brew: brew install xz```

```nix: nix profile install nixpkgs#xz```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[xz](/man/xz)(1), [unlzma](/man/unlzma)(1), [gzip](/man/gzip)(1), [bzip2](/man/bzip2)(1), [zstd](/man/zstd)(1), [7z](/man/7z)(1)
