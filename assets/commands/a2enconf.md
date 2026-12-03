# TAGLINE

يفعّل ملفات إعدادات Apache2

# TLDR

**تفعيل** ملف إعدادات

```sudo a2enconf [configuration_file]```

إخفاء **الرسائل الإعلامية**

```sudo a2enconf -q [configuration_file]```

# SYNOPSIS

**a2enconf** [_-q_|_--quiet_] [_-m_|_--maintmode_] [_configuration_]

# DESCRIPTION

**a2enconf** أداة خاصة بتوزيعة Debian، تفعّل ملفات إعدادات Apache2 بإنشاء روابط رمزية في **/etc/apache2/conf-enabled** تشير إلى ملفات في **/etc/apache2/conf-available**.

تعمل الأداة إلى جانب **a2disconf** الذي يعطّل الإعدادات. بعد التفعيل، يجب إعادة تشغيل Apache أو إعادة تحميله كي تدخل التغييرات حيّز التنفيذ.

# PARAMETERS

**-q, --quiet**
> يخفي الرسائل الإعلامية

**-m, --maintmode**
> يفعّل وضع صيانة الحزمة، بحيث يستدعي سكربت الصيانة البرنامج تلقائيًا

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

[a2disconf](/man/a2disconf)(8), [a2enmod](/man/a2enmod)(8), [a2dismod](/man/a2dismod)(8), [a2ensite](/man/a2ensite)(8), [a2dissite](/man/a2dissite)(8), [apache2ctl](/man/apache2ctl)(8)

# RESOURCES

```[Homepage](https://httpd.apache.org/)```

```[Documentation](https://manpages.debian.org/a2enconf)```

<!-- verified: 2026-06-10 -->
