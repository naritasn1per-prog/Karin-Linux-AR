# TAGLINE

مراقب جلسات وكلاء البرمجة بالذكاء الاصطناعي على غرار htop

# TLDR

**مراقبة** جلسات الوكلاء

```abtop```

**التثبيت** عبر cargo أو سكربت التثبيت

```cargo install abtop```

# SYNOPSIS

**abtop** [*options*]

# DESCRIPTION

**abtop** يراقب عمليات وكلاء البرمجة بالذكاء الاصطناعي التي تعمل محليًا، مثل Claude Code وCodex CLI. يعرض الجلسات واستهلاك الرموز والسياق وحدود المعدّل والمنافذ ذات الصلة في واجهة نصية لحظية شبيهة بـ**htop**. يفيد عند متابعة عدة طرفيات للوكلاء في الوقت نفسه.

# PARAMETERS

تظهر واجهة نصية تفاعلية بعد التشغيل. تتيح الخيارات ضبط فترات التحديث وعوامل التصفية. لعرضها، استخدم **abtop --help**.

# CAVEATS

يعتمد العمل على طريقة إتاحة القياسات في كل وكيل، فالأدوات لا تعرض عدد الرموز بالطريقة نفسها. وقد يتطلب فحص العمليات أذونات إضافية على الأنظمة المقيّدة.

# INSTALL

```aur: yay -S abtop```

```nix: nix profile install nixpkgs#abtop```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[htop](/man/htop)(1), [btop](/man/btop)(1), [ps](/man/ps)(1)

# RESOURCES

```[Source code](https://github.com/graykode/abtop)```

<!-- verified: 2026-07-19 -->
