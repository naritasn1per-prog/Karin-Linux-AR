# TAGLINE

يعيد حالة خروج تدل على الإخفاق

# TLDR

**إرجاع حالة إخفاق**

```false```

**الاستخدام في شرط**

```if false; then echo "never"; fi```

**ربط الأوامر باستخدام «أو»**

```false || echo "false returned failure"```

**صيغة حلقة لا نهائية** (لا ينجح شرط until أبدًا)

```until false; do :; done```

# SYNOPSIS

**false**

# PARAMETERS

**--help**
> يعرض معلومات المساعدة.

**--version**
> يعرض معلومات الإصدار.

# DESCRIPTION

**false** لا ينفّذ أي إجراء ويعيد حالة خروج تدل على الإخفاق (1). وهو المقابل للأمر true، ويُستخدم في سكربتات الصدفة للتحكم في سير التنفيذ والاختبار وبصفته عنصرًا نائبًا.

لا يأخذ الأمر أي معاملات تشغيل، وينهي عمله دائمًا بالحالة 1، أي الإخفاق. يفيد ذلك في العبارات الشرطية والحلقات التي يجب ألا تُنفّذ، وعند اختبار معالجة الأخطاء.

الأمر false معياري في POSIX ومدمج في الصدفة، ويضمن إرجاع حالة خروج تدل على الإخفاق.

# CAVEATS

قد يختلف سلوك الأمر المدمج قليلًا بين الصدفات. تكون حالة الخروج دائمًا 1 (أو قيمة غير صفرية). ولا ينفّذ أي إجراء آخر.

# HISTORY

كان false جزءًا من Unix منذ **Version 7** عام 1979. وهو من أبسط أوامر Unix، إذ يقتصر عمله على إرجاع حالة إخفاق. يحدّده POSIX ويتوفر كأداة مستقلة وأمر مدمج في الصدفة.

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

[true](/man/true)(1), [test](/man/test)(1), [bash](/man/bash)(1)

# RESOURCES

```[Source code](https://git.savannah.gnu.org/cgit/coreutils.git)```

```[Homepage](https://www.gnu.org/software/coreutils/)```

<!-- verified: 2026-07-15 -->
