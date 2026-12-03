# TAGLINE

login to Netlify

# TLDR

**Login to Netlify**

```netlify login```

**Deploy current directory**

```netlify deploy```

**Production deploy**

```netlify deploy --prod```

**إنشاء موقع جديد**

```netlify sites:create```

**افتح الموقع في المتصفح**

```netlify open```

**View deploy logs**

```netlify watch```

**Link to existing site**

```netlify link```

**تشغيل خادم التطوير**

```netlify dev```

# SYNOPSIS

**netlify** [_command_] [_options_]

# PARAMETERS

_COMMAND_
> Netlify CLI command.

**login**
> Authenticate with Netlify.

**deploy**
> Deploy site.

**sites:create**
> إنشاء موقع جديد.

**open**
> يفتح في المتصفح.

**dev**
> Start dev server.

**link**
> رابط إلى الموقع.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**netlify** is the Netlify CLI. It deploys and manages sites on Netlify platform.

The tool handles deployments. Supports serverless functions and local development.

# CAVEATS

Requires Netlify account. Node.js based. Git integration recommended.

# HISTORY

Netlify CLI was created by **Netlify** to enable command-line deployment and site management.

# INSTALL

```aur: yay -S netlify```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[vercel](/man/vercel)(1), [firebase](/man/firebase)(1), [gh-pages](/man/gh-pages)(1)

