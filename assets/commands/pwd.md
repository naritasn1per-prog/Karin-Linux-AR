# TAGLINE

يعرض مسار مجلد العمل الحالي

# TLDR

**طباعة مسار مجلد العمل**

```pwd```

**طباعة المسار الفعلي دون الروابط الرمزية**

```pwd -P```

**طباعة المسار المنطقي مع الروابط الرمزية**

```pwd -L```

# SYNOPSIS

**pwd** [_options_]

# PARAMETERS

**-L**
> يعرض المسار المنطقي مع الإبقاء على الروابط الرمزية.

**-P**
> يعرض المسار الفعلي بعد حلّ الروابط الرمزية.

# DESCRIPTION

**pwd** يطبع المسار المطلق لمجلد العمل الحالي. وهو من أوامر الصدفة الأساسية، ويُستخدم للتحقق من موقعك في نظام الملفات أثناء التنقّل بين المجلدات.

يحلّ الخيار **-P** الروابط الرمزية لعرض المسار الفعلي، بينما يُبقي **-L**، وهو الافتراضي في معظم الصدفات، مكوّنات الروابط الرمزية في المسار. يتوفر الأمر مدمجًا في الصدفة وبرنامجًا تنفيذيًا مستقلًا ضمن GNU coreutils، وتستخدم الصدفات التفاعلية الأمر المدمج افتراضيًا.

# CAVEATS

يتوفر أمرًا مدمجًا في الصدفة وأمرًا خارجيًا، وقد يختلف سلوكهما.

# HISTORY

أمر pwd من أوامر **Unix** التقليدية لعرض مسار المجلد.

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

[cd](/man/cd)(1), [dirs](/man/dirs)(1), [basename](/man/basename)(1)

