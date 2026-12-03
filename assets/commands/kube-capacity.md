# TAGLINE

provides a simple view of Kubernetes resource requests, limits, and utilization

# TLDR

**Show cluster capacity**

```kube-capacity```

**Show pod resource usage**

```kube-capacity --pods```

**Show utilization percentages**

```kube-capacity --util```

**اعرض مساحة اسم محددة**

```kube-capacity --namespace [default]```

**Show containers detail**

```kube-capacity --containers```

# SYNOPSIS

**kube-capacity** [_options_]

# PARAMETERS

**--pods**
> Show pod-level resource usage.

**--containers**
> Show container-level details.

**--util**
> Show utilization percentages.

**--namespace** _name_
> تصفية حسب مساحة الاسم.

**--node-labels** _selector_
> تصفية بواسطة تسميات العقدة.

**--sort** _field_
> فرز الإخراج حسب الحقل.

# DESCRIPTION

**kube-capacity** provides a simple view of Kubernetes resource requests, limits, and utilization. Displays CPU and memory allocation across nodes, pods, and containers. Helps identify over-provisioned or under-utilized resources.

# INSTALL

```nix: nix profile install nixpkgs#kube-capacity```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[kubectl](/man/kubectl)(1), [kubectl-top](/man/kubectl-top)(1)

