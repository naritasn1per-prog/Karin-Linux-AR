# TAGLINE

Generate documentation from reStructuredText

# TLDR

**Build HTML documentation**

```sphinx-build -b html [source/] [build/html]```

**Build PDF documentation**

```sphinx-build -b latex [source/] [build/latex]```

**Clean and rebuild**

```sphinx-build -E -b html [source/] [build/html]```

**مخرجات مفصّلة**

```sphinx-build -v -b html [source/] [build/html]```

**Build with warnings as errors**

```sphinx-build -W -b html [source/] [build/html]```

**Check links**

```sphinx-build -b linkcheck [source/] [build/linkcheck]```

**ضبط خيار الإعدادات**

```sphinx-build -D [key=value] -b html [source/] [build/]```

# SYNOPSIS

**sphinx-build** [_-b builder_] [_options_] _sourcedir_ _outputdir_

# PARAMETERS

**-b** _BUILDER_
> منشئ تنسيق المخرجات.

**-E**
> إعادة بناء جميع الملفات.

**-a**
> إعادة بناء الملفات التي تم تغييرها.

**-W**
> التحذيرات كأخطاء.

**-v**
> يعرض مخرجات مفصّلة.

**-D** _KEY=VALUE_
> Override config.

**-c** _PATH_
> Config directory.

**-j** _N_
> المهام المتوازية.

# BUILDERS

**html** - HTML pages
**latex** - LaTeX/PDF
**epub** - EPUB ebook
**man** - Man pages
**linkcheck** - Check links

# DESCRIPTION

**sphinx-build** is the build command for Sphinx, the standard documentation generator for Python projects. It reads reStructuredText or MyST Markdown source files and produces output in various formats including HTML websites, LaTeX/PDF documents, ePub ebooks, and Unix man pages.

The build process is controlled by a **conf.py** configuration file in the source directory, which defines the project name, theme, enabled extensions, and output settings. Sphinx supports automatic cross-referencing between documents, index generation, and code syntax highlighting. The **autodoc** extension can extract documentation directly from Python docstrings.

Multiple builders are available, selected with the **-b** flag. Incremental builds only process changed files by default; the **-E** flag forces a complete rebuild. Parallel building with **-j** speeds up large documentation projects.

# CONFIGURATION

**conf.py**
> Sphinx configuration file in the source directory defining project metadata, theme, extensions, template paths, and build options.

**SPHINXOPTS**
> Environment variable for passing additional options to sphinx-build when invoked through Makefiles.

# CAVEATS

Requires Python. reStructuredText learning curve. Large projects slow to build.

# HISTORY

**Sphinx** was created by **Georg Brandl** for Python documentation. Released in 2008, it became the standard for Python project documentation.

# INSTALL

```apk: sudo apk add py3-sphinx```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[make](/man/make)(1), [rst2html](/man/rst2html)(1), [doxygen](/man/doxygen)(1)
