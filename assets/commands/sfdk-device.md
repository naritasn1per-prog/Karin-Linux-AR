# TAGLINE

List and access registered Sailfish OS devices

# TLDR

**List registered devices**

```sfdk device list```

**افتح صدفة على الجهاز المُهيّأ**

```sfdk device exec```

**تشغيل أمر على جهاز معين**

```sfdk device exec [name_or_index] [command]```

**Force pseudo-terminal allocation**

```sfdk device exec -t [command]```

**حدد الجهاز المستخدم بواسطة الأوامر الأخرى**

```sfdk config device=[device_name]```

# SYNOPSIS

**sfdk device list**

**sfdk device exec** [_name-or-idx_] [**-t**] [**--**] [_command_ [_arg_...]]

# PARAMETERS

**list**
> List registered devices.

**exec**
> Execute a command on a device, or an interactive shell when no command is given. Without _name-or-idx_, the device selected with the **device** configuration option is used.

**-t**
> Follows the semantics of the **-t** option of **ssh**.

# DESCRIPTION

**sfdk device** lists and accesses devices registered with the Sailfish SDK. Part of the Sailfish SDK command-line tool.

# SEE ALSO

[sfdk](/man/sfdk)(1), [sfdk-config](/man/sfdk-config)(1), [sfdk-emulator](/man/sfdk-emulator)(1), [ssh](/man/ssh)(1)

# RESOURCES

```[Source code](https://github.com/sailfishos/sailfish-qtcreator)```

```[Documentation](https://docs.sailfishos.org/Tools/Sailfish_SDK/)```

<!-- verified: 2026-11-08 -->
