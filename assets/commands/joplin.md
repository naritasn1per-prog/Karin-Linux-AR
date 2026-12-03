# TAGLINE

open-source note-taking application supporting Markdown

# TLDR

**Start Joplin terminal app**

```joplin```

**أنشئ ملاحظة جديدة**

```joplin mknote "[Note Title]"```

**أنشئ دفتر ملاحظات جديد**

```joplin mkbook "[Notebook Name]"```

**List all notebooks**

```joplin ls /```

**List notes in a notebook**

```joplin ls [notebook]```

**تحرير ملاحظة في محرر النص الخاص بك**

```joplin edit "[note title]"```

**البحث عن الملاحظات**

```joplin search "[query]"```

**Sync with cloud storage**

```joplin sync```

**إضافة علامة إلى ملاحظة**

```joplin tag add "[tag]" "[note title]"```

# SYNOPSIS

**joplin** [_command_] [_options_]

# PARAMETERS

**mknote** _title_
> إنشاء ملاحظة جديدة.

**mkbook** _name_
> إنشاء دفتر ملاحظات جديد.

**ls** [_path_]
> List notebooks or notes.

**edit** _note_
> تحرير ملاحظة في المحرر.

**cat** _note_
> Display note content.

**rmnote** _note_
> Delete note.

**mv** _note_ _notebook_
> Move note.

**sync**
> مزامنة مع سحابة.

**tag** _command_ [_tag_] [_note_]
> Manage tags (add, remove, list, notetags).

**search** _query_
> Search notes.

**import** _path_ [_notebook_]
> Import data (supports md, jex, enex formats).

**export** _path_
> Export data (supports jex, md, raw, md_frontmatter formats).

**ren** _item_ _name_
> إعادة تسمية ملاحظة أو دفتر ملاحظات.

**cp** _note_ [_notebook_]
> Duplicate a note to a notebook.

**mktodo** _title_
> Create a new to-do item.

**done** _note_
> Mark a to-do as done.

**undone** _note_
> Mark a to-do as not done.

**config** _key_ [_value_]
> Get/set configuration.

**status**
> Display summary of notes and notebooks.

**use** _notebook_
> انتقِ افتراضي دفتر ملاحظات.

# DESCRIPTION

**Joplin** is an open-source note-taking application supporting Markdown. The terminal version provides command-line access to notes, complementing the desktop and mobile apps.

Joplin supports end-to-end encryption, sync via Nextcloud/Dropbox/OneDrive/Joplin Cloud, and import from Evernote. Notes are stored in Markdown format and can be tagged and organized into notebooks.

# SYNC CONFIGURATION

```bash
joplin config sync.target 2  # Nextcloud
joplin config sync.2.path "https://..."
joplin config sync.2.username "user"
```

# CAVEATS

Terminal version lacks some GUI features. Sync requires configuration. First sync may take time. Conflicts possible with simultaneous edits.

# HISTORY

Joplin was created by **Laurent Cozic** in **2017** as an open-source Evernote alternative. It emphasizes privacy with end-to-end encryption and local-first storage.

# INSTALL

```aur: yay -S joplin```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[vim](/man/vim)(1), [notable](/man/notable)(1)
