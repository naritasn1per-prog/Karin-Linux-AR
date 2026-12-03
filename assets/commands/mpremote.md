# TAGLINE

microPython remote control tool

# TLDR

**الاتصال بالجهاز**

```mpremote```

**Run Python code**

```mpremote exec "[print('hello')]"```

**انسخ الملف إلى الجهاز**

```mpremote cp [local.py] :[remote.py]```

**نسخ الملف من الجهاز**

```mpremote cp :[remote.py] [local.py]```

**تشغيل البرنامج النصي على الجهاز**

```mpremote run [script.py]```

**Enter REPL**

```mpremote repl```

**List files on device**

```mpremote ls```

**جبل الدليل المحلي**

```mpremote mount [.]```

# SYNOPSIS

**mpremote** [_command_] [_options_]

# PARAMETERS

_COMMAND_
> العملية المطلوب تنفيذها.

**connect** _DEVICE_
> Connect to specific device.

**exec** _CODE_
> Execute Python code.

**cp** _SRC_ _DST_
> Copy files (: prefix for device).

**run** _FILE_
> تشغيل البرنامج النصي المحلي على الجهاز.

**repl**
> Enter interactive REPL.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**mpremote** is the MicroPython remote control tool. It manages MicroPython devices.

The tool copies files, runs code, and provides REPL access. Works over USB serial.

# CAVEATS

Requires MicroPython device. Serial connection needed. Python 3 required.

# HISTORY

mpremote was developed by the **MicroPython** project as the official device management tool.

# INSTALL

```zypper: sudo zypper install mpremote```

```brew: brew install mpremote```

```nix: nix profile install nixpkgs#mpremote```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[python](/man/python)(1)

