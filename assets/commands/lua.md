# TAGLINE

programming language interpreter

# TLDR

**Start interactive interpreter**

```lua```

**تشغيل سكربت**

```lua [script.lua]```

**Execute code**

```lua -e "[print('Hello')]"```

**التشغيل مع تمرير معاملات**

```lua [script.lua] [arg1] [arg2]```

**عرض الإصدار**

```lua -v```

**Interactive after script**

```lua -i [script.lua]```

# SYNOPSIS

**lua** [_options_] [_script_] [_args_]

# PARAMETERS

_SCRIPT_
> Lua script file.

_ARGS_
> Script arguments.

**-e** _CODE_
> Execute string.

**-i**
> Interactive mode after script.

**-l** _MODULE_
> Require module.

**-v**
> يعرض معلومات الإصدار.

**-W**
> Turn warnings on.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**lua** is the interpreter for the Lua programming language. Lua is a lightweight, high-performance, embeddable scripting language designed for extending applications. It features automatic memory management, first-class functions, and a simple but powerful data structuring mechanism (tables).

The interpreter runs Lua scripts and provides an interactive REPL for testing code. Lua is widely used for game scripting (World of Warcraft, Roblox), embedded systems, configuration (Neovim, Nginx via OpenResty), and as an extension language in applications like Redis and Wireshark.

# CAVEATS

Multiple versions exist (5.1-5.4). Some incompatibilities between versions. Embedding varies.

# HISTORY

Lua was created in 1993 at **PUC-Rio** in Brazil, designed as a lightweight embeddable scripting language.

# INSTALL

```dnf: sudo dnf install lua```

```pacman: sudo pacman -S lua```

```apk: sudo apk add lua5.1```

```brew: brew install lua```

```nix: nix profile install nixpkgs#lua```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[luajit](/man/luajit)(1), [luac](/man/luac)(1), [lua-language-server](/man/lua-language-server)(1)

