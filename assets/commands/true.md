# TAGLINE

يعيد حالة خروج تدل على النجاح

# TLDR

**إرجاع حالة خروج ناجحة**

```true```

**الاستخدام في حلقة لا نهائية**

```while true; do [command]; sleep [1]; done```

**الاستخدام في شرط** بصفته عنصرًا نائبًا

```if true; then echo "always runs"; fi```

**تجاهل إخفاق أمر** في السكربتات

```command || true```

**الاستخدام في الصدفة كأمر لا ينفّذ أي إجراء**

```true; echo "continues regardless"```

# SYNOPSIS

**true** [_IGNORED_]

# DESCRIPTION

**true** لا ينفّذ أي إجراء سوى إرجاع حالة الخروج 0 (النجاح). ويتجاهل أي معاملات تُمرّر إليه.

يُستخدم الأمر في سكربتات الصدفة عندما تتطلب الصيغة وجود أمر دون الحاجة إلى إجراء. من الاستخدامات الشائعة:

- الحلقات اللانهائية: **while true; do ...; done**
- تجاهل الإخفاقات: **command || true** (يمنع إنهاء السكربت عند تفعيل set -e)
- استخدامه عنصرًا نائبًا في العبارات الشرطية أثناء تطوير منطقها
- تهيئة المتغيرات باستخدام استبدال أمر يجب أن ينجح

يعمل true في معظم الصدفات كأمر مدمج دون إنشاء عملية فرعية، مما يجعله مناسبًا للاستخدام المتكرر داخل الحلقات.

# CAVEATS

رغم أن true يتجاهل جميع المعاملات، فإنه يحلّلها. تتعامل بعض تطبيقاته مع **--help** و**--version** معاملة خاصة. يتوفر الملف التنفيذي الخارجي /usr/bin/true لاستخدامه عند غياب الأمر المدمج أو الحاجة إلى exec.

# HISTORY

كان true جزءًا من Unix منذ Version 7 Unix عام **1979**. نُفّذ في الأصل كسكربت صدفة فارغ أو برنامج يستدعي exit(0) فقط. ويعيد الأمر المقابل **false** حالة الخروج 1. يحدّد POSIX الأمرين، ويتوفر كلاهما مدمجًا في الصدفة وفي ملف تنفيذي مستقل.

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

[false](/man/false)(1), [test](/man/test)(1), [bash](/man/bash)(1)
