# TAGLINE

Privacy-enhancing filtering web proxy

# TLDR

**Start privoxy**

```privoxy [/etc/privoxy/config]```

**التشغيل في المقدّمة**

```privoxy --no-daemon [config]```

**التحقّق من الإعدادات**

```privoxy --config-test [config]```

**عرض الإصدار**

```privoxy --version```

# SYNOPSIS

**privoxy** [_options_] _config-file_

# DESCRIPTION

**privoxy** is a non-caching web proxy with filtering capabilities. It blocks ads, removes tracking, modifies web content, and enhances privacy.

The tool works between the browser and the internet, inspecting and modifying HTTP traffic according to configurable rules.

# PARAMETERS

**--no-daemon**
> يشغّل العملية في المقدّمة.

**--pidfile** _file_
> موضع ملف PID.

**--user** _user_
> يشغّل العملية بصلاحيات المستخدم المحدّد.

**--chroot**
> Chroot to home directory.

**--pre-chroot-nslookup** _host_
> DNS lookup before chroot.

**--config-test**
> Test configuration.

**--version**
> يعرض الإصدار.

**--help**
> يعرض المساعدة.

# CONFIGURATION

**listen-address**: Proxy listen address
**forward**: Upstream proxy
**actionsfile**: Action definitions
**filterfile**: Content filters
**logfile**: Log file path

# CAVEATS

HTTPS filtering requires browser configuration. Complex rules need tuning. May break some sites. Performance overhead for filtering.

# HISTORY

**Privoxy** evolved from **Internet Junkbuster** in **2001**, created as a privacy-focused web proxy. It's developed by a team of volunteers and remains one of the most flexible content-filtering proxies.

# INSTALL

```apt: sudo apt install privoxy```

```dnf: sudo dnf install privoxy```

```pacman: sudo pacman -S privoxy```

```apk: sudo apk add privoxy```

```zypper: sudo zypper install privoxy```

```brew: brew install privoxy```

```nix: nix profile install nixpkgs#privoxy```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[squid](/man/squid)(8), [tinyproxy](/man/tinyproxy)(1), [tor](/man/tor)(1), [dnsmasq](/man/dnsmasq)(1)
