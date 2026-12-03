# TAGLINE

creates temporary disposable emails

# TLDR

**Generate temp email**

```mailsy generate```

**Check inbox**

```mailsy check```

**List messages**

```mailsy list```

**Read message**

```mailsy read [message_id]```

**Delete email**

```mailsy delete```

**احصل على العنوان الحالي**

```mailsy me```

# SYNOPSIS

**mailsy** _command_ [_options_]

# PARAMETERS

_COMMAND_
> العملية المطلوب تنفيذها.

**generate**
> Create new temp email.

**check**
> Check for new messages.

**list**
> قائمة بجميع الرسائل.

**read** _ID_
> Read specific message.

**delete**
> حذف عنوان البريد الإلكتروني.

**me**
> اعرض العنوان الحالي.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**mailsy** creates temporary disposable emails. It generates random addresses for receiving mail.

The tool is useful for sign-ups and testing. Addresses are automatically deleted after a period.

# CAVEATS

Depends on external service. Emails expire. Not for production use.

# HISTORY

mailsy provides CLI access to **temporary email** services for disposable addresses.

# INSTALL

```brew: brew install mailsy```

```nix: nix profile install nixpkgs#mailsy```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[tmpmail](/man/tmpmail)(1), [mail](/man/mail)(1)

