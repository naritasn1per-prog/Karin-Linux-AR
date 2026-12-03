# TAGLINE

switches the default Kubernetes namespace

# TLDR

**List namespaces**

```kubens```

**Switch namespace**

```kubens [namespace]```

**التبديل إلى السابق**

```kubens -```

**اعرض مساحة الاسم الحالي**

```kubens -c```

# SYNOPSIS

**kubens** [_options_] [_namespace_]

# PARAMETERS

_NAMESPACE_
> مساحة الاسم للتبديل إليها.

**-**
> Switch to previous namespace.

**-c**
> اعرض مساحة الاسم الحالية.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**kubens** is a utility for quickly switching the default Kubernetes namespace in the current context. It modifies the namespace field in your kubeconfig so that subsequent kubectl commands operate against the selected namespace without requiring the `-n` flag each time.

The tool lists all available namespaces when called without arguments and supports interactive fuzzy selection through fzf integration. It can also toggle back to the previously active namespace using `-`. Designed as a companion to kubectx, kubens completes the workflow for navigating multi-cluster, multi-namespace Kubernetes environments efficiently.

# CAVEATS

Third-party tool. Modifies kubeconfig. Works with kubectx.

# HISTORY

kubens was created by **Ahmet Alp Balkan** alongside kubectx for simplified Kubernetes namespace switching.

# INSTALL

```apt: sudo apt install kubectx```

```pacman: sudo pacman -S kubectx```

```apk: sudo apk add kubectx```

```zypper: sudo zypper install kubectx```

```brew: brew install kubectx```

```nix: nix profile install nixpkgs#kubectx```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[kubectl](/man/kubectl)(1), [kubectx](/man/kubectx)(1), [kubectl-config](/man/kubectl-config)(1)
