# TAGLINE

Remove scheduled restic backup jobs

# TLDR

**إزالة النسخ الاحتياطي المجدول**

```resticprofile unschedule [profile]```

**Remove all schedules**

```resticprofile unschedule --all```

# SYNOPSIS

**resticprofile unschedule** [_options_] [_profile_]

# PARAMETERS

_profile_
> Profile name to unschedule.

**--all**
> أزل كل الملفات الشخصية المجدولة.

# DESCRIPTION

**resticprofile unschedule** removes scheduled backup jobs created by resticprofile schedule. Removes systemd timers, launchd jobs, or Windows Task Scheduler entries.

# INSTALL

```brew: brew install resticprofile```

```nix: nix profile install nixpkgs#resticprofile```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[resticprofile](/man/resticprofile)(1), [resticprofile-schedule](/man/resticprofile-schedule)(1)

