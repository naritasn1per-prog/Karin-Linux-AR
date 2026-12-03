# TAGLINE

high-performance duplicate file finder

# TLDR

**Find duplicate files**

```fclones group [directory]```

**Remove duplicates interactively**

```fclones group [directory] | fclones remove```

**Limit scan depth**

```fclones group --depth [2] [directory]```

**Replace duplicates with hard links**

```fclones group [directory] | fclones link```

**Show duplicate statistics**

```fclones group [directory] --format fdupes```

**Move duplicates to** directory

```fclones group [directory] | fclones move [trash_dir]```

# SYNOPSIS

**fclones** _command_ [_options_] [_paths_...]

# PARAMETERS

_COMMAND_
> Operation: group, remove, link, move.

_PATHS_
> Directories or files to scan.

**--depth** _N_
> Maximum directory depth.

**--min** _SIZE_
> الحد الأدنى لحجم الملف.

**--max** _SIZE_
> الحد الأقصى لحجم الملف.

**--format** _FORMAT_
> Output format: default, fdupes, csv, json.

**-R**, **--follow-links**
> اتبع الروابط الرمزية.

**--threads** _N_
> عدد خيوط التنفيذ.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**fclones** is a high-performance duplicate file finder written in Rust. It uses multiple algorithms including hash-based comparison and parallel processing for fast scanning of large file systems.

The tool works in two phases: finding duplicates with 'group' and acting on them with remove, link, or move. Output can be piped between commands or saved for review before action.

fclones optimizes for speed with techniques like partial hashing, caching, and SIMD acceleration.

# CAVEATS

Requires careful review before removal. Hard linking changes all copies. Large directories may use significant memory.

# HISTORY

fclones was created as a modern alternative to tools like fdupes, emphasizing performance through Rust's speed and memory safety. It achieves significant speedups through parallelism and optimized hashing.

# INSTALL

```pacman: sudo pacman -S fclones```

```apk: sudo apk add fclones```

```zypper: sudo zypper install fclones```

```brew: brew install fclones```

```nix: nix profile install nixpkgs#fclones```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[fdupes](/man/fdupes)(1), [rmlint](/man/rmlint)(1), [jdupes](/man/jdupes)(1)
