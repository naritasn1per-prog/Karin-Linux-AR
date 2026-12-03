# TAGLINE

PostScript/PDF to SLX wrapper script

# TLDR

**Print PostScript file**

```foo2slx-wrapper [file.ps]```

**ضبط حجم الورق**

```foo2slx-wrapper -p [a4] [file.ps]```

**Color printing**

```foo2slx-wrapper -c [file.ps]```

**ضبط الدقة**

```foo2slx-wrapper -r [600] [file.ps]```

# SYNOPSIS

**foo2slx-wrapper** [_options_] [_files_...]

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

**foo2slx-wrapper** converts PostScript/PDF documents to SLX format for Lexmark printers. It combines Ghostscript rasterization with foo2slx encoding.

The wrapper handles the conversion pipeline for easy printing. It provides a command-line interface for supported Lexmark printers.

foo2slx-wrapper simplifies printing to SLX protocol printers.

# CAVEATS

Requires Ghostscript. Only for SLX-compatible Lexmark models. Feature support varies.

# HISTORY

foo2slx-wrapper is part of the **foo2zjs** driver collection, providing easy printing for Lexmark printers using the SLX protocol.

# INSTALL

```apt: sudo apt install printer-driver-foo2zjs```

```dnf: sudo dnf install foo2slx```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[foo2slx](/man/foo2slx)(1), [gs](/man/gs)(1), [lpr](/man/lpr)(1)

# RESOURCES

```[Source code](https://github.com/OpenPrinting/foo2zjs)```

<!-- verified: 2026-07-15 -->
