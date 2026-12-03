# TAGLINE

provides interactive computing environments

# TLDR

**ابدأ خادم دفتر الملاحظات**

```jupyter notebook```

**Start JupyterLab**

```jupyter lab```

**التشغيل على منفذ محدّد**

```jupyter notebook --port [8888]```

**List running servers**

```jupyter notebook list```

**Stop server**

```jupyter notebook stop [8888]```

**Convert notebook**

```jupyter nbconvert --to [html|pdf|py] [notebook.ipynb]```

# SYNOPSIS

**jupyter** _command_ [_options_]

# PARAMETERS

**notebook**
> واجهة دفتر ملاحظات كلاسيكية.

**lab**
> JupyterLab interface.

**nbconvert**
> Convert notebooks.

**--port** _PORT_
> منفذ الخادم.

**--no-browser**
> Don't open browser.

**--ip** _IP_
> Server IP address.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**Jupyter** provides interactive computing environments. It runs notebook servers for code execution and documentation.

The platform supports multiple languages through kernels. Notebooks combine code, output, and markdown.

# CAVEATS

Python-based. Browser required. Security considerations for remote access.

# HISTORY

Jupyter was spun off from **IPython** in 2014, expanding to support multiple languages (Julia, Python, R - hence Ju-Pyt-eR).

# INSTALL

```apk: sudo apk add py3-jupyter_core```

```brew: brew install jupyter```

```nix: nix profile install nixpkgs#jupyter```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[ipython](/man/ipython)(1), [jupytext](/man/jupytext)(1)
