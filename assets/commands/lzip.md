# TAGLINE

lossless data compressor using the LZMA algorithm

# TLDR

**Compress file**

```lzip [file]```

**فك ضغط ملف**

```lzip -d [file.lz]```

**Compress with maximum compression**

```lzip -9 [file]```

**حافظ على الملف الأصلي**

```lzip -k [file]```

**التحقّق من سلامة الأرشيف**

```lzip -t [file.lz]```

**Compress to stdout**

```lzip -c [file] > [output.lz]```

# SYNOPSIS

**lzip** [_options_] [_file_...]

# PARAMETERS

**-d**, **--decompress**
> Decompress files.

**-k**, **--keep**
> أبقِ ملفات الإدخال.

**-c**, **--stdout**
> اكتب إلى الإخراج القياسي.

**-t**, **--test**
> Test archive integrity.

**-1** to **-9**
> Compression level (default 6).

**-v**, **--verbose**
> وضع المخرجات المفصّلة.

# DESCRIPTION

**lzip** is a lossless data compressor using the LZMA algorithm. Provides high compression ratios similar to xz but with a simpler format. Files have .lz extension. Designed for long-term archival.

# INSTALL

```dnf: sudo dnf install lzip```

```pacman: sudo pacman -S lzip```

```apk: sudo apk add lzip```

```zypper: sudo zypper install lzip```

```brew: brew install lzip```

```nix: nix profile install nixpkgs#lzip```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[xz](/man/xz)(1), [gzip](/man/gzip)(1), [lzop](/man/lzop)(1)

