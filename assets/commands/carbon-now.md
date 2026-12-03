# TAGLINE

Generate beautiful images of source code

# TLDR

**توليد صورة من ملف**

```carbon-now [file.js]```

**الوضع التفاعلي**

```carbon-now [file.py] --interactive```

**Save to specific location**

```carbon-now [file.rs] --save-to [~/images]```

**حفظ باسم مخصّص**

```carbon-now [file.go] --save-as [my-code]```

**From clipboard**

```carbon-now --from-clipboard```

**From stdin**

```echo '[code]' | carbon-now```

**انسخ النتيجة إلى الحافظة**

```carbon-now [file.ts] --to-clipboard```

**Use preset**

```carbon-now [file.js] --preset [my-preset]```

**نطاق خط محدد**

```carbon-now [file.py] --start [5] --end [15]```

# SYNOPSIS

**carbon-now** _file_ [_options_]
**carbon-now** --from-clipboard [_options_]

# DESCRIPTION

**carbon-now** creates beautiful images of source code from the terminal using the Carbon service (carbon.now.sh). It renders code with syntax highlighting, customizable themes, and professional styling suitable for presentations, documentation, and social media.

The tool uses a headless browser (Playwright) to render images through the Carbon web service. It supports reading from files, clipboard, or stdin, and can output to files or clipboard. Interactive mode allows customizing appearance settings before generating the image. Presets save frequently used configurations for consistent styling.

# PARAMETERS

**-i**, **--interactive**
> Customize settings before generating

**-s**, **--start** _line_
> Starting line of input

**-e**, **--end** _line_
> Ending line of input

**-p**, **--preset** _name_
> Apply existing preset

**--save-to** _path_
> Image save location (default: cwd)

**--save-as** _name_
> Image filename without extension

**--from-clipboard**
> قراءة المدخلات من الحافظة

**--to-clipboard**
> نسخ الصورة إلى الحافظة

**--open-in-browser**
> افتح في المتصفح بدلاً من الحفظ

**--config** _path_
> Use a different, local config file (read-only)

**--settings** _json_
> Override specific settings

**--disable-headless**
> Run browser in headful mode

**--engine** _name_
> Rendering engine: chromium, firefox, or webkit (default: chromium)

**--skip-display**
> Don't display the image in the terminal

# CONFIGURATION

**~/.carbon-now.json**
> Saved settings and presets. Previous settings are reused automatically.

# CAVEATS

Requires Node.js and npm. Uses headless browser (Playwright) for rendering. Internet connection required for Carbon service.

# SEE ALSO

[silicon](/man/silicon)(1)

# RESOURCES

```[Source code](https://github.com/mixn/carbon-now-cli)```

<!-- verified: 2026-11-09 -->
