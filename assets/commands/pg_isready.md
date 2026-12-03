# TAGLINE

checks PostgreSQL server connection readiness

# TLDR

**Check if server is ready**

```pg_isready```

**Check specific host**

```pg_isready -h [host] -p [port]```

**Check with timeout**

```pg_isready -t [seconds]```

**الوضع الصامت**

```pg_isready -q```

# SYNOPSIS

**pg_isready** [_options_]

# PARAMETERS

**-h**, **--host** _host_
> اسم مضيف الخادم.

**-p**, **--port** _port_
> منفذ الخادم.

**-t**, **--timeout** _seconds_
> المهلة الزمنية للاتصال.

**-q**, **--quiet**
> يحجب المخرجات.

**-d**, **--dbname** _name_
> اسم قاعدة البيانات.

# DESCRIPTION

**pg_isready** checks PostgreSQL server connection readiness. Returns exit code indicating server status. Useful for scripts and health checks before connecting.

# INSTALL

```apk: sudo apk add postgresql17-client```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[psql](/man/psql)(1), [pg_ctl](/man/pg_ctl)(1)

