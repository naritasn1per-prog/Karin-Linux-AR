# TAGLINE

يعطّل مضيفًا افتراضيًا في Apache2

# TLDR

**تعطيل** مضيف افتراضي

```sudo a2dissite [virtual_host]```

إخفاء **الرسائل الإعلامية**

```sudo a2dissite -q [virtual_host]```

تعطيل مضيف افتراضي و**إزالة** جميع آثاره من قاعدة بيانات الحالة الداخلية

```sudo a2dissite -p [virtual_host]```

# SYNOPSIS

**a2dissite** [_-q_|_--quiet_] [_-m_|_--maintmode_] [_-p_|_--purge_] [_site_]

# DESCRIPTION

**a2dissite** أداة خاصة بتوزيعة Debian، تعطّل إعدادات مضيف Apache2 الافتراضي بحذف الروابط الرمزية من **/etc/apache2/sites-enabled**. تبقى ملفات إعدادات الموقع في **/etc/apache2/sites-available** ويمكن تفعيلها مجددًا لاحقًا.

إذا كان الموقع المحدّد معطّلًا بالفعل، ينجح الأمر دون طباعة رسالة. بعد التعطيل، يجب إعادة تشغيل Apache أو إعادة تحميله كي تدخل التغييرات حيّز التنفيذ.

# PARAMETERS

**-q, --quiet**
> يخفي الرسائل الإعلامية

**-m, --maintmode**
> يفعّل وضع صيانة الحزمة، بحيث يستدعي سكربت الصيانة البرنامج تلقائيًا

**-p, --purge**
> يزيل جميع الآثار من قاعدة بيانات الحالة الداخلية عند تعطيل الموقع

# CAVEATS

هذه الأداة **خاصة بتوزيعة Debian** ولا تتوفر في توزيعات Linux الأخرى. تتطلب تغييرات الموقع إعادة تشغيل Apache أو إعادة تحميله حتى تدخل حيّز التنفيذ.

# HISTORY

أُنشئت الأداة ضمن حزمة Apache2 لنظام **Debian GNU/Linux**. وهي جزء من مجموعة الأدوات a2ensite/a2dissite لإدارة مضيفي Apache الافتراضيين.

# INSTALL

```apt: sudo apt install apache2```

```zypper: sudo zypper install apache2```

```brew: brew install apache2```

<!-- packages: 2026-07-22 -->

# SEE ALSO

[a2ensite](/man/a2ensite)(8), [a2enmod](/man/a2enmod)(8), [a2dismod](/man/a2dismod)(8), [a2enconf](/man/a2enconf)(8), [a2disconf](/man/a2disconf)(8), [apache2ctl](/man/apache2ctl)(8)

# RESOURCES

```[Homepage](https://httpd.apache.org/)```

```[Documentation](https://manpages.debian.org/a2dissite)```

<!-- verified: 2026-06-10 -->
