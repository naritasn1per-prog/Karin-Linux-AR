# TAGLINE

يرتّب ملفات فهارس الحزم

# TLDR

**ترتيب** ملف Packages

```apt-sortpkgs [Packages] > [Packages.sorted]```

ترتيب ملف **Sources**

```apt-sortpkgs -s [Sources] > [Sources.sorted]```

# SYNOPSIS

**apt-sortpkgs** [_-s_] _file_

# DESCRIPTION

**apt-sortpkgs** يرتّب ملفات فهارس حزم Debian، وهما Packages وSources، وفق ترتيب ثابت. يفيد ذلك في مقارنة الملفات أو ضمان الحصول على المخرجات نفسها عند إعادة التشغيل.

تقرأ الأداة ملف الفهرس وترتّب الحزم أبجديًا حسب الاسم ثم تطبع النسخة المرتّبة.

# PARAMETERS

**-s**, **--source**
> يعامل المدخلات على أنها ملف Sources بدلًا من Packages

**-o** _option_
> يضبط خيارًا من خيارات الإعدادات

**-c** _file_
> يقرأ إعدادات إضافية

# CAVEATS

يُستخدم أساسًا لصيانة المستودعات والمقارنة بينها. لا يلزم لتشغيل APT المعتاد. قد تتطلب الملفات الكبيرة قدرًا كبيرًا من الذاكرة.

# HISTORY

**apt-sortpkgs** جزء من مجموعة أدوات APT ويفيد مشرفي المستودعات الذين يحتاجون إلى ترتيب ثابت لمحتوى ملفات الفهرس.

# INSTALL

```apt: sudo apt install apt-utils```

```dnf: sudo dnf install apt-utils```

```pacman: sudo pacman -S apt```

```apk: sudo apk add apt```

```brew: brew install apt```

```nix: nix profile install nixpkgs#apt```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[apt-ftparchive](/man/apt-ftparchive)(1)
