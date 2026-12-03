package com.linuxcommandlibrary.app.ui.screens

import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.pointer.PointerIcon
import androidx.compose.ui.input.pointer.pointerHoverIcon
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import com.linuxcommandlibrary.app.ui.composables.AutoSizeText
import com.linuxcommandlibrary.shared.Version

@Composable
fun AppInfoDialog(
    onDismiss: () -> Unit = {},
    onOpenLicenses: () -> Unit = {},
) {
    val uriHandler = LocalUriHandler.current

    Dialog(onDismissRequest = { onDismiss() }) {
        Card(
            // widthIn caps the desktop window, where the platform default lets the dialog grow
            // far wider than this much text needs. The Column below fills width but not height,
            // so the card hugs its content instead of stretching to the whole window.
            modifier = Modifier.widthIn(max = 400.dp),
            elevation = CardDefaults.cardElevation(defaultElevation = 16.dp),
            shape = RoundedCornerShape(24.dp),
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .verticalScroll(rememberScrollState())
                    .padding(horizontal = 24.dp, vertical = 28.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Spacer(Modifier.height(12.dp))
                Text(
                    "Karin Linux",
                    style = MaterialTheme.typography.titleLarge,
                    fontWeight = FontWeight.Bold,
                )
                Text(
                    "الإصدار ${Version.APP_VERSION}",
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.6f),
                )

                Spacer(Modifier.height(20.dp))

                Text("مكتبة أوامر لينكس العربية.")
                Spacer(Modifier.height(12.dp))
                Text("التطوير والتعريب والتخصيص", fontWeight = FontWeight.SemiBold)
                Text("Karin Maaka")
                Spacer(Modifier.height(12.dp))
                Text("حقوق المساهمات والتعريب", fontWeight = FontWeight.SemiBold)
                Text("© 2026 Karin Maaka")
                Spacer(Modifier.height(12.dp))
                Text("رسالة المشروع", fontWeight = FontWeight.SemiBold)
                Text(
                    "مشروع عربي مجاني ومفتوح المصدر، يهدف إلى نشر المعرفة التقنية وتسهيل تعلم Linux والأوامر البرمجية لجميع المستخدمين العرب.",
                    textAlign = TextAlign.Center,
                )
                Text("مجاني بالكامل، دون إعلانات أو اشتراكات أو تتبع.", textAlign = TextAlign.Center)
                Spacer(Modifier.height(12.dp))
                OutlinedButton(
                    onClick = { uriHandler.openUri("https://github.com/naritasn1per-prog/Karin-Linux-AR") },
                ) {
                    AutoSizeText("الكود المصدري")
                }

                Spacer(Modifier.height(8.dp))
                TextButton(
                    onClick = onOpenLicenses,
                    modifier = Modifier.pointerHoverIcon(PointerIcon.Hand),
                ) {
                    AutoSizeText("تراخيص المصادر المفتوحة")
                }
            }
        }
    }
}
