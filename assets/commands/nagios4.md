# TAGLINE

current stable IT infrastructure monitoring system

# TLDR

**Verify configuration**

```nagios4 -v [/etc/nagios4/nagios.cfg]```

**Start Nagios**

```nagios4 [/etc/nagios4/nagios.cfg]```

**التشغيل كخدمة في الخلفية**

```nagios4 -d [/etc/nagios4/nagios.cfg]```

**عرض الإصدار**

```nagios4 -V```

# SYNOPSIS

**nagios4** [_options_] _config_file_

# PARAMETERS

**-v**
> Verify configuration.

**-d**
> يشغّل البرنامج كخدمة في الخلفية.

**-s**
> Show scheduling information.

**-p**
> Show pending events.

**-V**
> يعرض الإصدار.

**-W**
> Pre-cache objects.

# DESCRIPTION

**nagios4** (version 4) is the current stable IT infrastructure monitoring system. Monitors hosts, services, network devices, and applications. Provides alerting, reporting, and web interface.

# INSTALL

```apt: sudo apt install nagios4-core```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[icinga2](/man/icinga2)(1), [prometheus](/man/prometheus)(1)

