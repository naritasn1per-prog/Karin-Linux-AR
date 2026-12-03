# TAGLINE

Go package testing framework

# TLDR

**تشغيل الاختبارات في الحزمة الحالية**

```go test```

**Run tests with verbose output**

```go test -v```

**Run specific tests by pattern**

```go test -run [TestName]```

**Run benchmarks**

```go test -bench .```

**تشغيل مع كاشف السباق**

```go test -race```

**Run with coverage**

```go test -cover```

**توليد ملف تعريف التغطية**

```go test -coverprofile=[coverage.out]```

**تشغيل الاختبارات في جميع الحزم**

```go test ./...```

# SYNOPSIS

**go** **test** [_build/test flags_] [_packages_] [_flags for test binary_]

# PARAMETERS

**-v**
> يعرض مخرجات مفصّلة.

**-run** _regexp_
> Run only tests matching pattern.

**-bench** _regexp_
> Run benchmarks matching pattern.

**-cover**
> تمكين تحليل التغطية.

**-coverprofile** _file_
> اكتب التغطية إلى ملف.

**-race**
> تمكين كاشف السباق.

**-count** _n_
> تشغيل كل اختبار ن مرات.

**-timeout** _d_
> Test timeout (default 10m).

**-short**
> Tell tests to shorten long operations.

**-parallel** _n_
> ماكس موازية اختبار التنفيذ.

**-json**
> يطبع النتائج بتنسيق JSON.

# DESCRIPTION

**go test** automates testing of Go packages. It compiles and runs test files (*_test.go) containing functions named Test*, Benchmark*, and Example*. Tests can run in parallel, include race detection, and generate coverage reports.

The command recompiles packages as needed and caches successful test results (cache is bypassed with **-count=1**). It runs **go vet** automatically on the package before testing, and supports subtests, table-driven tests, and fuzz testing for comprehensive validation.

# CAVEATS

Cached results are reused for unchanged tests unless **-count=1** is set. Only functions matching `Test*`, `Benchmark*`, `Example*`, and `Fuzz*` in `*_test.go` files are recognized.

# INSTALL

```apt: sudo apt install gccgo-go```

```dnf: sudo dnf install gcc-go```

```pacman: sudo pacman -S gcc-go```

```apk: sudo apk add gcc-go```

```zypper: sudo zypper install gcc-go```

```brew: brew install go```

```nix: nix profile install nixpkgs#go```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[go](/man/go)(1), [go-build](/man/go-build)(1)

# RESOURCES

```[Documentation](https://pkg.go.dev/cmd/go#hdr-Test_packages)```

<!-- verified: 2026-07-17 -->
