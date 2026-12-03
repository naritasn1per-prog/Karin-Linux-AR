# TAGLINE

Define and manage Pixi project tasks

# TLDR

**Add task to project**

```pixi task add [name] [command]```

**List tasks**

```pixi task list```

**Remove task**

```pixi task remove [name]```

**إضافة مهمة مع الاسم المستعار**

```pixi task alias [name] [existing_task]```

# SYNOPSIS

**pixi** **task** _command_ [_options_]

# PARAMETERS

**add** _name_ _command_
> أضف مهمة جديدة.

**list**
> قائمة بجميع المهام.

**remove** _name_
> Remove task.

**alias** _name_ _target_
> Create task alias.

**--depends-on** _tasks_
> Task dependencies.

# DESCRIPTION

**pixi task** manages project tasks. Tasks are defined commands that can be run within the project environment. Similar to npm scripts or Makefile targets. Supports dependencies between tasks.

# INSTALL

```pacman: sudo pacman -S pixi```

```brew: brew install pixi```

```nix: nix profile install nixpkgs#pixi```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[pixi](/man/pixi)(1)

