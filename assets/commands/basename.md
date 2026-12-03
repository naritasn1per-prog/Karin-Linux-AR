# TAGLINE

يزيل مكوّنات المجلد واللاحقة من أسماء الملفات.

# TLDR

**استخراج** اسم الملف من المسار

```basename [/path/to/file.txt]```

**إزالة** اللاحقة

```basename [/path/to/file.txt] [.txt]```

**معالجة ملفات متعددة**

```basename -a [/path/to/file1.txt] [/path/to/file2.txt]```

إزالة **أي لاحقة**

```basename -s [.txt] [/path/to/file.txt]```

# SYNOPSIS

**basename** _path_ [_suffix_]

# DESCRIPTION

**basename** يزيل مكوّنات المجلد من المسار ويُبقي اسم الملف الأخير فقط. ويمكنه إزالة لاحقة من نهاية الاسم عند الطلب، مما يفيد في استخراج أسماء الملفات في سكربتات الصدفة.

الأداة جزء من GNU coreutils، ويشيع استخدامها في سكربتات البناء وسلاسل معالجة الملفات.

# PARAMETERS

**-a**, **--multiple**
> يعالج عدة معاملات

**-s**, **--suffix=**_suffix_
> يزيل اللاحقة من نهاية الاسم

**-z**, **--zero**
> يفصل عناصر المخرجات بالمحرف NUL بدلًا من محرف السطر الجديد

# BEHAVIOR

عند استخدام المسار `/path/to/file.txt`:
- يعيد **basename** القيمة `file.txt`
- يعيد **basename** عند تحديد اللاحقة `.txt` القيمة `file`

# CAVEATS

لا يزيل الأمر سوى لاحقة واحدة في نهاية الاسم تطابق المعامل تمامًا. يُرجع `basename file.tar.gz .gz` القيمة `file.tar` بدلًا من `file`. لا يلزم وجود المسار على القرص. الصيغة ذات المعاملين، حيث تحدَّد اللاحقة بحسب موضعها، هي صيغة POSIX. أما استخدام `-s` مع `-a` فهو امتداد GNU يتيح مدخلات متعددة ويحدّد اللاحقة بخيار صريح. في سكربتات Bash، صيغتا توسيع المعاملات `${filepath##*/}` و`${name%.txt}` أسرع من تشغيل عملية منفصلة لتنفيذ `basename`.

# HISTORY

**basename** كان جزءًا من Unix منذ بداياته، وهو مشمول في معايير POSIX ومتوفر في GNU coreutils منذ **1992**.

# INSTALL

```apt: sudo apt install coreutils```

```dnf: sudo dnf install coreutils```

```pacman: sudo pacman -S coreutils```

```apk: sudo apk add coreutils```

```zypper: sudo zypper install coreutils```

```brew: brew install coreutils```

```nix: nix profile install nixpkgs#coreutils```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[dirname](/man/dirname)(1), [realpath](/man/realpath)(1), [readlink](/man/readlink)(1)
