# TAGLINE

control utility for Knot DNS server

# TLDR

**تحقق من حالة الخادم**

```knotc status```

**Reload server configuration**

```knotc reload```

**Stop DNS server**

```knotc stop```

**Force zone transfer**

```knotc zone-retransfer [zone]```

**Sign zone with DNSSEC**

```knotc zone-sign [zone]```

**Flush zone to file**

```knotc zone-flush [zone]```

# SYNOPSIS

**knotc** [_options_] _action_ [_args_...]

# PARAMETERS

**status**
> تحقق مما إذا كان الخادم قيد التشغيل.

**reload**
> Reload configuration and zones.

**stop**
> أوقف الخادم.

**zone-retransfer** _zone_
> Force zone transfer from master.

**zone-sign** _zone_
> Trigger DNSSEC re-signing.

**zone-flush** _zone_
> Flush zone journal to file.

**-c** _file_
> مسار ملف الإعدادات.

**-s** _path_
> مسار مقبس التحكم.

**-t** _seconds_
> Control timeout.

# DESCRIPTION

**knotc** is the control utility for Knot DNS server. It communicates with the running knotd daemon through a control socket to manage zones, check status, and trigger operations. Supports interactive mode with command completion.

# INSTALL

```apt: sudo apt install knot```

```dnf: sudo dnf install knot```

```pacman: sudo pacman -S knot```

```apk: sudo apk add knot```

```zypper: sudo zypper install knot```

```brew: brew install knot```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[kdig](/man/kdig)(1)

