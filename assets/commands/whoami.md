# TAGLINE

يطبع اسم المستخدم الفعلي الحالي

# TLDR

**طباعة اسم المستخدم الحالي**

```whoami```

# SYNOPSIS

**whoami** [**--help**] [**--version**]

# PARAMETERS

**--help**
> يعرض المساعدة ثم ينهي التنفيذ.

**--version**
> يعرض الإصدار ثم ينهي التنفيذ.

# DESCRIPTION

**whoami** يطبع اسم المستخدم المرتبط بمعرّف المستخدم الفعلي الحالي. وهو مكافئ للأمر **id -un**.

يفيد ذلك في السكربتات لتحديد المستخدم الذي ينفّذ السكربت، خصوصًا عند احتمال تشغيله عبر sudo أو بعد تبديل المستخدم بواسطة su.

يعرض الأمر **who am i** اسم تسجيل الدخول من utmp، بينما يعرض **whoami** الاسم المرتبط بمعرّف المستخدم الفعلي، وقد يختلف الاسمان بعد استخدام sudo أو su.

# CAVEATS

بعد استخدام **sudo**، يعرض whoami اسم المستخدم الهدف، وهو عادةً root، بدلًا من المستخدم الأصلي. استخدم **logname** أو **who am i** لمعرفة اسم تسجيل الدخول الأصلي.

يعرض الأمر اسم المستخدم المرتبط بمعرّف المستخدم **الفعلي**. وقد يختلف هذا المعرّف عن معرّف المستخدم الحقيقي في برامج setuid.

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

[who](/man/who)(1), [id](/man/id)(1), [logname](/man/logname)(1), [users](/man/users)(1)
