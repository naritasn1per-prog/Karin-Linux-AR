# TAGLINE

Check a Rust package for errors without compiling

# TLDR

**Check project for errors**

```cargo check```

**Check with release profile**

```cargo check --release```

**تحقق من جميع أعضاء مساحة العمل**

```cargo check --workspace```

**تحقق من حزمة محددة**

```cargo check -p [package]```

**تحقق من جميع الأهداف**

```cargo check --all-targets```

**Check including tests**

```cargo check --profile test```

**Check with specific features**

```cargo check --features [feature1,feature2]```

# SYNOPSIS

**cargo check** [_options_]

# DESCRIPTION

**cargo check** checks a package and dependencies for errors without performing code generation. Faster than cargo build because it skips the final compilation step. Saves metadata for incremental compilation.

# PARAMETERS

**-r**, **--release**
> Check with release profile optimizations

**--profile** _name_
> Check with specific profile

**-p**, **--package** _spec_
> Check only specified packages

**--workspace**
> تحقق من جميع أعضاء مساحة العمل

**--all-targets**
> Check all targets (lib, bins, tests, benches, examples)

**--lib**
> Check library only

**--bins**
> تحقق من كل الثنائيات

**--tests**
> Check test targets

**--target** _triple_
> Check for target platform

**-j**, **--jobs** _n_
> Parallel jobs

**--features** _features_
> يفعّل الميزات المحدّدة

**--all-features**
> يفعّل جميع الميزات

**--no-default-features**
> يعطّل الميزات الافتراضية

**--message-format** _FMT_
> Error format: human, json, short

**--future-incompat-report**
> Output future incompatibility report

# CAVEATS

Some errors only appear during full code generation and won't be caught by cargo check. For complete error checking, use `cargo build`. The `--profile test` enables test cfg and checks test code. Significantly faster than `cargo build` for quick iteration.

# INSTALL

```apt: sudo apt install cargo```

```dnf: sudo dnf install cargo```

```apk: sudo apk add cargo```

```zypper: sudo zypper install cargo```

```nix: nix profile install nixpkgs#cargo```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[cargo](/man/cargo)(1), [cargo-build](/man/cargo-build)(1), [cargo-fix](/man/cargo-fix)(1)
