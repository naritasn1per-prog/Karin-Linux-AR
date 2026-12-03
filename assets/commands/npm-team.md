# TAGLINE

manages organization teams

# TLDR

**List teams**

```npm team ls [@org]```

**Create team**

```npm team create [@org:team]```

**Destroy team**

```npm team destroy [@org:team]```

**إضافة مستخدم إلى الفريق**

```npm team add [@org:team] [user]```

**إزالة المستخدم من الفريق**

```npm team rm [@org:team] [user]```

# SYNOPSIS

**npm** **team** [_command_] [_options_]

# PARAMETERS

**ls** _@org_ | _@org:team_
> List teams in an organization, or members of a specific team.

**create** _@org:team_
> Create a new team under the given organization scope.

**destroy** _@org:team_
> Delete an existing team (the developers team cannot be removed).

**add** _@org:team_ _user_
> إضافة مستخدم إلى الفريق المعطى.

**rm** _@org:team_ _user_
> Remove a user from the given team.

**--otp** _code_
> Provide a two-factor authentication one-time password.

**--registry** _url_
> Target registry URL (defaults to https://registry.npmjs.org).

**--parseable**
> Output in tab-separated parseable format.

**--json**
> يطبع النتائج بتنسيق JSON.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**npm team** manages organization teams. Controls package access groups.

The command handles team membership. Part of npm organizations feature.

# CAVEATS

Requires organization. Admin access needed. Paid feature.

# HISTORY

npm team provides **team-based access control** for npm organization packages.

# INSTALL

```pacman: sudo pacman -S npm```

```apk: sudo apk add npm```

```brew: brew install npm```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[npm](/man/npm)(1), [npm-org](/man/npm-org)(1), [npm-access](/man/npm-access)(1)

