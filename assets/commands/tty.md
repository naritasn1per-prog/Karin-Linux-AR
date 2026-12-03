# TAGLINE

يطبع اسم ملف جهاز الطرفية

# TLDR

**طباعة اسم ملف جهاز الطرفية**

```tty```

**التحقّق دون طباعة** مما إذا كان الإدخال القياسي طرفية، باستخدام حالة الخروج فقط

```tty -s```

**الاستخدام في سكربت** للتحقّق من الوضع التفاعلي

```if tty -s; then echo "Interactive"; fi```

**عرض الإصدار**

```tty --version```

# SYNOPSIS

**tty** [_options_]

# PARAMETERS

**-s**, **--silent**, **--quiet**
> لا يطبع شيئًا ويعيد حالة الخروج فقط

**--help**
> يعرض المساعدة ثم ينهي التنفيذ

**--version**
> يعرض معلومات الإصدار ثم ينهي التنفيذ

# DESCRIPTION

**tty** يطبع اسم ملف الطرفية المتصلة بالإدخال القياسي. تكون المخرجات عادةً مسار جهاز مثل **/dev/pts/0** (طرفية زائفة) أو **/dev/tty1** (وحدة تحكّم افتراضية).

إذا لم يكن الإدخال القياسي متصلًا بطرفية، مثلًا عند تمريره عبر أنبوب أو إعادة توجيهه من ملف، يطبع tty الرسالة "not a tty" ويخرج بالحالة 1.

يمنع الخيار **-s** طباعة المخرجات بالكامل، مما يفيد في السكربتات التي تحتاج إلى حالة الخروج فقط. يتيح ذلك التحقّق مما إذا كان السكربت يعمل تفاعليًا أو في سياق دفعة أو أنبوب.

# EXIT STATUS

**0**
> الإدخال القياسي طرفية

**1**
> الإدخال القياسي ليس طرفية

**2**
> حُدّد خيار غير صالح

# EXAMPLES

**التحقّق من التشغيل التفاعلي**
```
if tty -s; then
    echo "Running in terminal"
else
    echo "Running non-interactively"
fi
```

**الحصول على مسار جهاز الطرفية**
```
MYTERM=$(tty)
echo "Connected to: $MYTERM"
```

# CAVEATS

يفحص tty الإدخال القياسي فقط. إذا أُعيد توجيه stdin وظلّ stdout/stderr متصلًا بطرفية، فسيُبلغ tty بالرسالة "not a tty". لإجراء فحوص أكثر تفصيلًا للطرفية، يمكن استخدام **test -t** أو فحص **/proc/self/fd/**.

# HISTORY

يعود الأمر **tty** إلى أوائل إصدارات Unix في Bell Labs في **سبعينيات القرن العشرين**. اسمه مشتقّ من "teletypewriter"، أي جهاز الطباعة البرقية الذي استُخدم طرفيةً في البداية. كتب **David MacKenzie** نسخة GNU coreutils من الأمر. ويحدّد POSIX مواصفاته.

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

[stty](/man/stty)(1), [who](/man/who)(1), [mesg](/man/mesg)(1), [write](/man/write)(1)
