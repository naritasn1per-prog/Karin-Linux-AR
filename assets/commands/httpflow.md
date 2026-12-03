# TAGLINE

captures and displays HTTP traffic in real-time

# TLDR

**Capture HTTP traffic on interface**

```sudo httpflow -i [eth0]```

**تصفية حسب المنفذ**

```sudo httpflow -i [eth0] 'port 80'```

**حفظ إلى ملف**

```sudo httpflow -i [eth0] -w [output]```

**Read from pcap**

```httpflow -r [capture.pcap]```

# SYNOPSIS

**httpflow** [_options_] [_filter_]

# PARAMETERS

_FILTER_
> BPF filter expression.

**-i** _INTERFACE_
> واجهة الشبكة.

**-r** _FILE_
> Read from pcap file.

**-w** _DIR_
> Write output directory.

**-u** _URL_
> Filter by URL pattern.

**-d**
> Print debug info.

**--help**
> يعرض معلومات المساعدة.

# DESCRIPTION

**httpflow** captures and displays HTTP traffic in real-time. It reconstructs HTTP requests and responses from network packets.

The tool is useful for debugging, monitoring, and analyzing web traffic. It displays headers, bodies, and request/response pairs.

# CAVEATS

Requires root for live capture. Cannot decode HTTPS. Privacy considerations apply.

# HISTORY

**httpflow** is an open-source utility built on **libpcap** that reassembles TCP streams to reconstruct HTTP requests and responses for real-time traffic analysis and debugging.

# INSTALL

```brew: brew install httpflow```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[tcpdump](/man/tcpdump)(1), [wireshark](/man/wireshark)(1), [mitmproxy](/man/mitmproxy)(1)

# RESOURCES

```[Source code](https://github.com/six-ddc/httpflow)```

<!-- verified: 2026-07-19 -->

