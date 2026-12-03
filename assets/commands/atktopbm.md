# TAGLINE

يحوّل الصور النقطية من Andrew Toolkit إلى صيغة PBM

# TLDR

**تحويل** صورة نقطية من Andrew Toolkit إلى PBM

```atktopbm [input.atk] > [output.pbm]```

# SYNOPSIS

**atktopbm** [_atkfile_]

# DESCRIPTION

**atktopbm** يحوّل ملفات الصور النقطية بتنسيق Andrew Toolkit إلى صيغة PBM (Portable Bitmap). كانت Andrew Toolkit مجموعة عناصر واجهة وإطارًا للتطبيقات من جامعة Carnegie Mellon.

يدعم هذا المحوّل الرسوم القديمة بتنسيق ATK.

# PARAMETERS

**atkfile**
> ملف الصورة النقطية ATK للإدخال، أو الإدخال القياسي stdin

# CAVEATS

تنسيق ATK قديم، ويُستخدم هذا الأمر أساسًا لتحويل ملفاته القديمة. قلّما تنتج التطبيقات الحديثة صورًا نقطية بتنسيق ATK.

# HISTORY

هذه أداة من Netpbm لدعم تنسيق Andrew Toolkit الذي طُوّر في جامعة Carnegie Mellon في **ثمانينيات القرن العشرين**.

# INSTALL

```apt: sudo apt install netpbm```

```dnf: sudo dnf install netpbm```

```pacman: sudo pacman -S netpbm```

```apk: sudo apk add netpbm```

```zypper: sudo zypper install netpbm```

```brew: brew install netpbm```

```nix: nix profile install nixpkgs#netpbm```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[pbmtoatk](/man/pbmtoatk)(1), [pnmtopng](/man/pnmtopng)(1)

# RESOURCES

```[Homepage](https://netpbm.sourceforge.net/)```

```[Documentation](https://netpbm.sourceforge.net/doc/atktopbm.html)```

<!-- verified: 2026-06-17 -->
