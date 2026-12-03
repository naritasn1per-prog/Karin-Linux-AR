# TAGLINE

يدير الروابط الرمزية للأوامر الافتراضية

# TLDR

هذا الأمر **اسم مستعار** للأمر update-alternatives

عرض توثيق الأمر الأصلي

```tldr update-alternatives```

# SYNOPSIS

**alternatives**

# DESCRIPTION

**alternatives** يدير الروابط الرمزية التي تحدّد الأمر الافتراضي عند تشغيل اسم عام معيّن. مثلًا، تحدّد هذه الروابط أي تطبيق للأمر **java** أو **editor** سيُستخدم. يتيح ذلك لعدة حزم توفير الوظيفة نفسها والاختيار بينها.

في Debian وUbuntu، **alternatives** اسم آخر للأمر **update-alternatives** المرفق مع dpkg. في Fedora وRHEL والتوزيعات القريبة منهما، يتوفر تطبيق مستقل ضمن حزمة chkconfig بسلوك مشابه مع وجود اختلافات. ارجع إلى **update-alternatives** للاطّلاع على توثيق Debian الكامل.

# INSTALL

```dnf: sudo dnf install alternatives```

```aur: yay -S alternatives```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[update-alternatives](/man/update-alternatives)(1)

# RESOURCES

```[Source code](https://git.dpkg.org/cgit/dpkg/dpkg.git)```

```[Documentation](https://manpages.ubuntu.com/manpages/noble/man1/update-alternatives.1.html)```

<!-- verified: 2026-06-11 -->
