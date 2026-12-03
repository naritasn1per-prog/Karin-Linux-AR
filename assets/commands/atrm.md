# TAGLINE

يحذف المهام من طابور at

# TLDR

**حذف** مهمة مجدولة

```atrm [job_number]```

حذف **عدة** مهام

```atrm [1] [2] [3]```

# SYNOPSIS

**atrm** _job_ [_job_...]

# DESCRIPTION

**atrm** يحذف المهام من طابور at. تُحدّد المهام بأرقامها التي يعرضها **atq**.

يستطيع المستخدمون حذف مهامهم فقط، بينما يستطيع root حذف أي مهمة.

# PARAMETERS

**job**
> رقم المهمة أو أرقام المهام المطلوب حذفها

# CAVEATS

يتعذّر حذف المهام التي بدأ تشغيلها بالفعل. يعرض atq أرقام المهام. يسري الحذف فورًا ولا يمكن التراجع عنه.

# HISTORY

**atrm** جزء من مجموعة أوامر **at** لجدولة المهام التي تُشغّل مرة واحدة. وهي متاحة في أنظمة Unix منذ أوائل ثمانينيات القرن العشرين.

# INSTALL

```apt: sudo apt install at```

```dnf: sudo dnf install at```

```pacman: sudo pacman -S at```

```apk: sudo apk add at```

```zypper: sudo zypper install at```

```nix: nix profile install nixpkgs#at```

<!-- packages: 2026-07-22 -->
# SEE ALSO

[at](/man/at)(1), [atq](/man/atq)(1), [batch](/man/batch)(1)
