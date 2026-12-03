# TAGLINE

archiver for creating and manipulating static library archives

# TLDR

**Create archive from object files**

```llvm-ar rcs [libname.a] [file1.o] [file2.o]```

**سرد محتويات الأرشيف**

```llvm-ar t [archive.a]```

**استخراج الملفات من الأرشيف**

```llvm-ar x [archive.a]```

**إضافة ملفات إلى الأرشيف**

```llvm-ar r [archive.a] [file.o]```

**Delete file from archive**

```llvm-ar d [archive.a] [file.o]```

# SYNOPSIS

**llvm-ar** [_options_] _operation_ _archive_ [_files_...]

# PARAMETERS

**r**
> Replace or add files to archive.

**c**
> Create archive without warning.

**s**
> Create archive index.

**t**
> يسرد محتويات الأرشيف.

**x**
> Extract files from archive.

**d**
> Delete files from archive.

**--format** _type_
> Archive format (gnu, darwin, bsd).

# DESCRIPTION

**llvm-ar** is the LLVM archiver for creating and manipulating static library archives. Drop-in replacement for GNU ar. Creates archives compatible with the system linker for static linking.

# INSTALL

```apt: sudo apt install llvm```

```dnf: sudo dnf install llvm```

```pacman: sudo pacman -S llvm```

```apk: sudo apk add llvm```

```zypper: sudo zypper install llvm```

```brew: brew install llvm```

```nix: nix profile install nixpkgs#llvm```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[ar](/man/ar)(1)

