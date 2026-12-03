# TAGLINE

distributes hardware interrupts across CPUs

# TLDR

**Start irqbalance**

```sudo irqbalance```

**التشغيل في المقدّمة**

```sudo irqbalance --foreground```

**One-shot balance**

```sudo irqbalance --oneshot```

**وضع تصحيح الأخطاء**

```sudo irqbalance --debug```

**Ban specific IRQ**

```sudo irqbalance --banirq=[irq_num]```

# SYNOPSIS

**irqbalance** [_options_]

# PARAMETERS

**--foreground**
> يشغّل العملية في المقدّمة.

**--oneshot**
> Balance once and exit.

**--debug**
> يفعّل مخرجات تصحيح الأخطاء.

**--banirq** _IRQ_
> Exclude IRQ from balancing.

**--policyscript** _SCRIPT_
> Custom placement policy.

**--pid** _FILE_
> موضع ملف PID.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**irqbalance** distributes hardware interrupts across CPUs. It optimizes interrupt handling for multi-processor systems.

The daemon monitors IRQ patterns and migrates them for better load distribution. It improves performance on multi-core systems.

# CAVEATS

Runs as daemon. May conflict with manual IRQ affinity. Linux-specific.

# HISTORY

irqbalance was created to automatically balance IRQ loads across CPUs, replacing manual smp_affinity configuration.

# INSTALL

```apt: sudo apt install irqbalance```

```dnf: sudo dnf install irqbalance```

```pacman: sudo pacman -S irqbalance```

```apk: sudo apk add irqbalance```

```zypper: sudo zypper install irqbalance```

```nix: nix profile install nixpkgs#irqbalance```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[cpupower](/man/cpupower)(1), [taskset](/man/taskset)(1)
