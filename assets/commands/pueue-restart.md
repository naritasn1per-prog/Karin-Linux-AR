# TAGLINE

Re-queue failed or completed pueue tasks

# TLDR

**Restart failed task**

```pueue restart [task_id]```

**إعادة بدء مع الحجج الجديدة**

```pueue restart --edit [task_id]```

**إعادة تشغيل جميع المهام الفاشلة**

```pueue restart --all-failed```

**إعادة التشغيل في المكان**

```pueue restart --in-place [task_id]```

# SYNOPSIS

**pueue** **restart** [_options_] _task_ids_...

# PARAMETERS

**--edit**
> Edit command before restart.

**--in-place**
> إعادة التشغيل في نفس فتحة المهمة.

**--all-failed**
> أعد تشغيل جميع المهام الفاشلة.

**--stashed**
> Restart as stashed.

**-g**, **--group** _name_
> تصفية حسب المجموعة.

# DESCRIPTION

**pueue restart** re-queues failed or completed tasks for execution. Can modify the command before restarting. Useful for retrying failed operations with modifications.

# INSTALL

```pacman: sudo pacman -S pueue```

```apk: sudo apk add pueue```

```zypper: sudo zypper install pueue```

```brew: brew install pueue```

```nix: nix profile install nixpkgs#pueue```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[pueue](/man/pueue)(1), [pueue-start](/man/pueue-start)(1)

