package com.linuxcommandlibrary.app.ui.screens.tips

import com.linuxcommandlibrary.app.data.TipsRepository
import com.linuxcommandlibrary.app.platform.showAndroidTerminalTip
import com.linuxcommandlibrary.shared.TextElement
import com.linuxcommandlibrary.shared.TipInfo
import com.linuxcommandlibrary.shared.TipSectionElement
import kotlinx.collections.immutable.ImmutableList
import kotlinx.collections.immutable.persistentListOf
import kotlinx.collections.immutable.toImmutableList
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow

class TipsViewModel(
    private val tipsRepository: TipsRepository,
) {
    // Eager load: the markdown file is small (<10KB), parses in microseconds, and an async
    // launch on Dispatchers.Default loses a race against Paparazzi snapshots on slower CI
    // runners. Compose's idle-detection only waits for compose-internal work, not for
    // coroutines on a Koin-managed scope.
    val tips = MutableStateFlow(loadInitialTips()).asStateFlow()

    private fun loadInitialTips(): ImmutableList<TipInfo> {
        val tips = tipsRepository.getTips()
        return if (showAndroidTerminalTip) (tips + createTerminalSetupTip()).toImmutableList() else tips
    }

    private fun createTerminalSetupTip(): TipInfo {
        val sections = persistentListOf(
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("يتضمّن Android 15 والإصدارات اللاحقة طرفية Linux مدمجة تعمل بنظام Debian. لتفعيلها اتبع الخطوات التالية:"),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("1. افتح "),
                    TextElement.Link("الإعدادات", "settings"),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("2. مرّر لأسفل واضغط على "),
                    TextElement.Bold("النظام"),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("3. اضغط على "),
                    TextElement.Bold("خيارات المطوّرين"),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("إذا لم تظهر هذه الخيارات، فانتقل إلى "),
                    TextElement.Bold("الإعدادات ← لمحة عن الهاتف"),
                    TextElement.Plain(" واضغط على "),
                    TextElement.Bold("رقم الإصدار"),
                    TextElement.Plain(" سبع مرات لإظهار خيارات المطوّرين."),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("4. مرّر لأسفل حتى تصل إلى خيار "),
                    TextElement.Bold("طرفية Linux"),
                    TextElement.Plain(" ثم فعّله."),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("5. افتح تطبيق "),
                    TextElement.Link("الطرفية", "terminal"),
                    TextElement.Plain(" من قائمة التطبيقات."),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("6. اتبع خطوات الإعداد على الشاشة لإكمال التثبيت."),
                ),
            ),
            TipSectionElement.Text(
                persistentListOf(
                    TextElement.Plain("تشغّل الطرفية بيئة Debian Linux وتتيح إدارة الحزم بالكامل باستخدام "),
                    TextElement.Bold("apt"),
                    TextElement.Plain(". يمكنك تثبيت الأدوات والمصرّفات والخوادم كما تفعل على نظام Debian عادي."),
                ),
            ),
        )
        return TipInfo(
            id = -1,
            title = "إعداد طرفية Linux المدمجة",
            sections = sections,
        )
    }
}
