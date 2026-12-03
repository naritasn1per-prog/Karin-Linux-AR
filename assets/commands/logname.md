# TAGLINE

يطبع اسم تسجيل دخول المستخدم

# TLDR

**طباعة اسم تسجيل الدخول**

```logname```

# SYNOPSIS

**logname** [_options_]

# PARAMETERS

**--help**
> يعرض معلومات المساعدة.

**--version**
> يعرض معلومات الإصدار.

# DESCRIPTION

**logname** يطبع اسم المستخدم الذي سجّل دخوله أصلًا على الطرفية المتحكّمة. يستخدم استدعاء النظام `getlogin` الذي يستخرج اسم تسجيل الدخول من سجل utmp الخاص بالجلسة بدلًا من متغيرات البيئة التي لا يمكن الوثوق بها.

يعرض **whoami** المستخدم الفعلي الحالي، بينما يظل **logname** يعرض اسم تسجيل الدخول الأصلي حتى بعد تبديل المستخدم الفعلي باستخدام **su** أو **sudo**.

# CAVEATS

يُخفق ويُظهر الرسالة "no login name" عند غياب طرفية متحكّمة، مثل بعض مهام cron أو الخدمات الخلفية. تختلف نتيجته عن **whoami** بعد استخدام **su**. وهو أمر معياري في POSIX.

# HISTORY

أمر logname من أوامر **Unix** التقليدية التي يحدّدها POSIX. يعرض الاسم المُستخدم لتسجيل الدخول إلى النظام.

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

[whoami](/man/whoami)(1), [who](/man/who)(1), [id](/man/id)(1)

