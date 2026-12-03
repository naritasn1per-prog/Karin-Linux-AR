# TAGLINE

يعطّل ملف إعدادات Apache2

# TLDR

**تعطيل** ملف إعدادات

```sudo a2disconf [configuration_file]```

إخفاء **الرسائل الإعلامية**

```sudo a2disconf -q [configuration_file]```

تعطيل الإعدادات و**إزالة** جميع آثارها من قاعدة بيانات الحالة الداخلية

```sudo a2disconf -p [configuration_file]```

# SYNOPSIS

**a2disconf** [_-q_|_--quiet_] [_-m_|_--maintmode_] [_-p_|_--purge_] [_configuration_]

# DESCRIPTION

**a2disconf** أداة خاصة بتوزيعة Debian، تعطّل ملفات إعدادات Apache2 بحذف الروابط الرمزية من **/etc/apache2/conf-enabled**. تعمل إلى جانب **a2enconf** الذي يفعّل الإعدادات.

إذا كان ملف الإعدادات المحدّد معطّلًا بالفعل، ينجح الأمر دون طباعة رسالة، مما يجعله مناسبًا للاستخدام في السكربتات. بعد التعطيل، يجب إعادة تشغيل Apache أو إعادة تحميله كي تدخل التغييرات حيّز التنفيذ.

# PARAMETERS

**-q, --quiet**
> يخفي الرسائل الإعلامية

**-m, --maintmode**
> يفعّل وضع صيانة الحزمة، بحيث يستدعي سكربت الصيانة البرنامج تلقائيًا

**-p, --purge**
> يزيل جميع الآثار من قاعدة بيانات الحالة الداخلية عند تعطيل الإعدادات

# CAVEATS

هذه الأداة **خاصة بتوزيعة Debian** ولا تتوفر في توزيعات Linux الأخرى. تتطلب تغييرات الإعدادات إعادة تشغيل Apache أو إعادة تحميله حتى تدخل حيّز التنفيذ.

# HISTORY

أُنشئت الأداة ضمن حزمة Apache2 لنظام **Debian GNU/Linux**. كتب Arno Toell صفحة الدليل في **فبراير 2012**.

# INSTALL

```apt: sudo apt install apache2```

```zypper: sudo zypper install apache2```

```brew: brew install apache2```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[a2enconf](/man/a2enconf)(8), [a2enmod](/man/a2enmod)(8), [a2dismod](/man/a2dismod)(8), [a2ensite](/man/a2ensite)(8), [a2dissite](/man/a2dissite)(8), [apache2ctl](/man/apache2ctl)(8)

# RESOURCES

```[Homepage](https://httpd.apache.org/)```

```[Documentation](https://manpages.debian.org/a2disconf)```

<!-- verified: 2026-06-10 -->
