# TAGLINE

web-based file management interface

# TLDR

**Start web file browser**

```filebrowser```

**Serve specific directory**

```filebrowser -r [/path/to/directory]```

**Specify address and port**

```filebrowser -a [0.0.0.0] -p [8080]```

**استخدام ملف إعدادات**

```filebrowser -c [config.json]```

**إنشاء مستخدم المشرف**

```filebrowser users add [admin] [password] --perm.admin```

**Configure database**

```filebrowser -d [database.db]```

# SYNOPSIS

**filebrowser** [_options_]

# PARAMETERS

**-r**, **--root** _path_
> Root directory to serve.

**-a**, **--address** _addr_
> عنوان الاستماع.

**-p**, **--port** _port_
> منفذ الاستماع.

**-d**, **--database** _file_
> مسار ملف قاعدة البيانات.

**-c**, **--config** _file_
> مسار ملف الإعدادات.

**-b**, **--baseURL** _path_
> Base URL for the application.

**-t**, **--cert** _file_
> TLS certificate.

**-k**, **--key** _file_
> TLS key.

**--noauth**
> Disable authentication.

**--log** _output_
> Log output (default "stdout").

# CONFIGURATION

**config.json**
> Configuration file for server settings, authentication, and permissions.

**database.db**
> SQLite database storing users, permissions, and settings.

# DESCRIPTION

**filebrowser** provides a self-hosted web-based file management interface accessible through any browser. It creates a complete file server with upload, download, preview, search, and sharing capabilities, along with a built-in code editor for text files.

The application supports user authentication with granular permissions, allowing different access levels for different directories. Multiple users can be configured with individual permissions controlling read, write, execute, and sharing capabilities.

filebrowser is ideal for personal cloud storage, team file sharing, or providing controlled access to server directories without SSH. It includes features like drag-and-drop uploads, multi-file operations, and custom command execution hooks.

# INSTALL

```brew: brew install filebrowser```

```nix: nix profile install nixpkgs#filebrowser```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[nginx](/man/nginx)(8)

