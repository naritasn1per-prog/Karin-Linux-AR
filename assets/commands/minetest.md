# TAGLINE

open-source voxel game engine and sandbox game similar to Minecraft

# TLDR

**Start Minetest client**

```minetest```

**الاتصال بالخادم**

```minetest --address [server.example.com] --port [30000]```

**ابدأ بلعبة محددة**

```minetest --gameid [minetest_game]```

**تشغيل في وضع المحطة الطرفية**

```minetest --terminal```

# SYNOPSIS

**minetest** [_options_]

# PARAMETERS

**--address** _host_
> عنوان الخادم للاتصال به.

**--port** _port_
> Server port (default 30000).

**--name** _name_
> Player name.

**--password** _pass_
> Player password.

**--gameid** _id_
> Game ID to use.

**--world** _path_
> World directory.

**--config** _file_
> ملف الإعدادات.

**--terminal**
> تشغيل في وضع المحطة الطرفية.

**--go**
> Disable main menu and connect directly to the specified server.

**--server**
> Run as a dedicated server (headless).

**--map-dir** _path_
> World map directory when running as server.

**--logfile** _file_
> Log to file (in addition to console).

**--run-unittests**
> Run built-in unit tests and exit.

**--videomodes**
> إظهار أوضاع الفيديو المتاحة.

**--speedtests**
> Run speed tests and exit.

**--info**
> Print info and exit.

# DESCRIPTION

**minetest** is an open-source voxel game engine and sandbox game similar to Minecraft. It supports both client and dedicated server modes, multiplayer, modding, and custom content. The engine is highly extensible through Lua scripting and content packages.

Games, mods, and texture packs are managed through the built-in content browser or placed in **~/.minetest/** (Linux), **~/Library/Application Support/minetest/** (macOS). The default game is **Minetest Game**, but many community games exist.

Configuration is stored in **minetest.conf** in the user data directory.

# CAVEATS

The **--go** flag requires **--address** to be set. Running as server with **--server** requires a world directory (defaults to the first world found). The client requires OpenGL support.

# INSTALL

```dnf: sudo dnf install minetest```

```pacman: sudo pacman -S luanti```

```apk: sudo apk add luanti```

```zypper: sudo zypper install luanti```

```nix: nix profile install nixpkgs#luanti```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[minetestserver](/man/minetestserver)(1)

