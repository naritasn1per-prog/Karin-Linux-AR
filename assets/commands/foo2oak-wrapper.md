# TAGLINE

PostScript/PDF to OAKT wrapper script

# TLDR

**Print PostScript file**

```foo2oak-wrapper [file.ps]```

**ضبط حجم الورق**

```foo2oak-wrapper -p [a4] [file.ps]```

**Print in color**

```foo2oak-wrapper -c [file.ps]```

**ضبط الدقة**

```foo2oak-wrapper -r [600] [file.ps]```

# SYNOPSIS

**foo2oak-wrapper** [_options_] [_files_...]

# PARAMETERS

_FILES_
> ملفات PostScript أو PDF المطلوب طباعتها.

**-p** _PAPER_
> حجم الورق (letter, a4, legal).

**-r** _DPI_
> الدقة.

**-c**
> Color printing.

**-n** _COPIES_
> عدد النسخ.

**-m** _MEDIA_
> نوع الوسائط.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**foo2oak-wrapper** converts PostScript/PDF to OAKT format for printing on HP and Kyocera printers using Oak Technology controllers. It combines Ghostscript and foo2oak.

The wrapper handles the complete conversion process from document to printer data. It provides a simple interface for common printing tasks.

foo2oak-wrapper enables command-line printing to OAKT protocol printers.

# CAVEATS

Requires Ghostscript. Only for OAKT-compatible printers. Some features printer-specific.

# HISTORY

foo2oak-wrapper is part of the **foo2zjs** driver collection, simplifying printing to printers using Oak Technology's OAKT protocol.

# INSTALL

```apt: sudo apt install printer-driver-foo2zjs```

```dnf: sudo dnf install foo2oak```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[foo2oak](/man/foo2oak)(1), [gs](/man/gs)(1), [lpr](/man/lpr)(1)

# RESOURCES

```[Source code](https://github.com/OpenPrinting/foo2zjs)```

<!-- verified: 2026-07-15 -->
