# TAGLINE

manage Docker system resources and disk usage

# TLDR

**أظهر استخدام القرص**

```docker system df```

**أظهر استخدام القرص التفصيلي**

```docker system df -v```

**إزالة البيانات غير المستخدمة**

```docker system prune```

**إزالة جميع البيانات غير المستخدمة بما في ذلك وحدات التخزين**

```docker system prune -a --volumes```

**اعرض معلومات النظام**

```docker system info```

**Show system events**

```docker system events```

# SYNOPSIS

**docker** **system** _command_ [_options_]

# SUBCOMMANDS

**df**
> Show Docker disk usage.

**prune**
> Remove unused data.

**info**
> Display system-wide information.

**events**
> Get real-time events from server.

# DESCRIPTION

**docker system** manages Docker system resources. Useful for monitoring disk usage and cleaning up unused containers, images, networks, and volumes.

# INSTALL

```apt: sudo apt install docker-cli```

```dnf: sudo dnf install docker-cli```

```pacman: sudo pacman -S docker```

```apk: sudo apk add docker-cli```

```zypper: sudo zypper install docker```

```brew: brew install docker```

```nix: nix profile install nixpkgs#docker```

<!-- packages: 2026-07-22 -->

# SEE ALSO


