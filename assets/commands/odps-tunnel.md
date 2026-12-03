# TAGLINE

transfers data to/from MaxCompute

# TLDR

**ارفع البيانات إلى الجدول**

```odps tunnel upload [file] [project.table]```

**تحميل بيانات الجدول**

```odps tunnel download [project.table] [output]```

**Upload with partition**

```odps tunnel upload [file] [project.table/pt=value]```

**أظهر حالة النفق**

```odps tunnel show```

# SYNOPSIS

**odps** **tunnel** [_command_] [_options_]

# PARAMETERS

**upload** _FILE_ _TABLE_
> Upload data to table.

**download** _TABLE_ _FILE_
> تنزيل بيانات الجدول.

**show**
> أظهر حالة النفق.

**-fd** _DELIMITER_
> محرف الفصل بين الحقول.

**-rd** _DELIMITER_
> Record delimiter.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**odps tunnel** transfers data to/from MaxCompute. High-speed data channel.

The tool provides bulk data operations. Part of ODPS CLI.

# CAVEATS

Large file support. Part of Alibaba Cloud ODPS tools. Bandwidth limits may apply.

# HISTORY

odps tunnel provides **high-speed data transfer** for Alibaba Cloud MaxCompute.

# SEE ALSO

[odps](/man/odps)(1), [odpscmd-tunnel](/man/odpscmd-tunnel)(1)


# RESOURCES

```[Documentation](https://www.alibabacloud.com/help/en/maxcompute/user-guide/faq-about-tunnel-commands)```

<!-- verified: 2026-11-07 -->
