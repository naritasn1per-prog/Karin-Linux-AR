# TAGLINE

أداة لاستخراج مسار المجلد من مسار كامل

# TLDR

**استخراج** مسار المجلد

```dirname [/path/to/file.txt]```

**معالجة عدة مسارات** دفعة واحدة

```dirname [/path/one/file1] [/path/two/file2]```

**مخرجات يفصلها المحرف NUL** للاستخدام في السكربتات

```dirname -z [/path/to/file]```

# SYNOPSIS

**dirname** _path_...

# DESCRIPTION

**dirname** يستخرج جزء المجلد من المسار بإزالة مكوّنه الأخير. يشيع استخدامه في سكربتات الصدفة لتحديد المجلد الذي يحتوي ملفًا أو سكربتًا.

الأمر مكمّل للأمر basename.

# PARAMETERS

**-z**, **--zero**
> يفصل عناصر المخرجات بالمحرف NUL بدلًا من محرف السطر الجديد

# BEHAVIOR

عند استخدام المسار `/path/to/file.txt`:
- يعيد **dirname** القيمة `/path/to`

عند استخدام المسار `/path/to/`:
- يعيد **dirname** القيمة `/path`

عند استخدام الاسم `file.txt`:
- يعيد **dirname** القيمة `.`

عند استخدام المسار `/`:
- يعيد **dirname** القيمة `/`

# WORKFLOW

```bash
# Get directory
dirname /usr/local/bin/command
# Output: /usr/local/bin

# Get parent of current script
SCRIPT_DIR=$(dirname "$0")

# Get absolute path to script directory
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)

# Multiple files
dirname /path/to/file1 /path/to/file2

# In scripts
cd "$(dirname "$0")"  # Change to script's directory
```

# COMMON USES

**مجلد السكربت:**
```bash
#!/bin/bash
SCRIPT_DIR=$(dirname "$0")
source "$SCRIPT_DIR/config.sh"
```

**المجلد الأب:**
```bash
parent=$(dirname "/path/to/file")
```

**عدة مستويات:**
```bash
# Go up two directories
grandparent=$(dirname "$(dirname "/path/to/file")")
```

# CAVEATS

لا يحلّ الروابط الرمزية (استخدم readlink لذلك). لا يتحقق من وجود المسار. تؤثر الشرطات المائلة الأخيرة في المخرجات. ولا يعالج جميع الحالات الحدّية، مثل السلاسل الفارغة. لا يلزم وجود المسار.

# HISTORY

**dirname** كان جزءًا من Unix منذ بداياته، وهو مشمول في معايير POSIX إلى جانب basename.

# INSTALL

```apt: sudo apt install coreutils```

```dnf: sudo dnf install coreutils```

```pacman: sudo pacman -S coreutils```

```apk: sudo apk add coreutils```

```zypper: sudo zypper install coreutils```

```brew: brew install coreutils```

```nix: nix profile install nixpkgs#coreutils```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[basename](/man/basename)(1), [realpath](/man/realpath)(1), [readlink](/man/readlink)(1)

# RESOURCES

```[Homepage](https://www.gnu.org/software/coreutils/)```

```[Documentation](https://www.gnu.org/software/coreutils/manual/html_node/dirname-invocation.html)```

<!-- verified: 2026-07-11 -->
