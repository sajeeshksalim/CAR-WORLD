package com.sajeesh.carworld.ui

import android.app.Activity
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.view.WindowCompat
import com.sajeesh.carworld.R

/** All colours the app uses, for the light and the dark liquid-glass look. */
data class Palette(
    val dark: Boolean,
    val text: Color,
    val textMid: Color,
    val textLow: Color,
    val accent: Color,
    val accent2: Color,
    val onAccent: Color,
    val good: Color,
    val bad: Color,
    val warn: Color,
    val line: Color,
    val glassTop: Color,
    val glassBottom: Color,
    val glassStrongTop: Color,
    val glassStrongBottom: Color,
    val edgeLight: Color,
    val edgeDark: Color,
)

val LightPalette = Palette(
    dark = false,
    text = Color(0xFF111318), textMid = Color(0xFF3C4250), textLow = Color(0xFF6B7280),
    accent = Color(0xFF007AFF), accent2 = Color(0xFF5E5CE6), onAccent = Color.White,
    good = Color(0xFF1E8E3E), bad = Color(0xFFD93025), warn = Color(0xFFB3570B),
    line = Color(0x14000000),
    glassTop = Color(0xA6FFFFFF), glassBottom = Color(0x73FFFFFF),
    glassStrongTop = Color(0xD9FFFFFF), glassStrongBottom = Color(0xA6FFFFFF),
    edgeLight = Color(0xF2FFFFFF), edgeDark = Color(0x1F000000),
)

val DarkPalette = Palette(
    dark = true,
    text = Color(0xFFFFFFFF), textMid = Color(0xE0FFFFFF), textLow = Color(0xA6FFFFFF),
    accent = Color(0xFF0A84FF), accent2 = Color(0xFF7D7AFF), onAccent = Color.White,
    good = Color(0xFF4CD97B), bad = Color(0xFFFF6B6B), warn = Color(0xFFFFB340),
    line = Color(0x1FFFFFFF),
    glassTop = Color(0x2EFFFFFF), glassBottom = Color(0x14FFFFFF),
    glassStrongTop = Color(0x40FFFFFF), glassStrongBottom = Color(0x21FFFFFF),
    edgeLight = Color(0x66FFFFFF), edgeDark = Color(0x14FFFFFF),
)

val LocalPalette = staticCompositionLocalOf { LightPalette }

// Shortcuts used across the screens
val TextHigh: Color @Composable get() = LocalPalette.current.text
val TextMid: Color @Composable get() = LocalPalette.current.textMid
val TextLow: Color @Composable get() = LocalPalette.current.textLow
val Good: Color @Composable get() = LocalPalette.current.good
val Bad: Color @Composable get() = LocalPalette.current.bad
val Warn: Color @Composable get() = LocalPalette.current.warn
val OnAccent: Color @Composable get() = LocalPalette.current.onAccent
val Line: Color @Composable get() = LocalPalette.current.line

val LocalAccent = staticCompositionLocalOf { LightPalette.accent }
val LocalAccent2 = staticCompositionLocalOf { LightPalette.accent2 }

/** "system" follows the phone; "light" / "dark" force a look. */
val APPEARANCE_OPTIONS = listOf("system" to "Follow phone", "light" to "Light", "dark" to "Dark")

private fun typography(p: Palette): Typography {
    fun t(size: Int, weight: FontWeight, line: Int = size + 6) =
        TextStyle(fontSize = size.sp, fontWeight = weight, lineHeight = line.sp, color = p.text)
    return Typography(
        displaySmall = t(34, FontWeight.ExtraBold, 40),
        headlineMedium = t(28, FontWeight.Bold, 34),
        headlineSmall = t(24, FontWeight.Bold, 30),
        titleLarge = t(21, FontWeight.Bold, 27),
        titleMedium = t(17, FontWeight.SemiBold, 23),
        titleSmall = t(15, FontWeight.SemiBold, 21),
        bodyLarge = t(17, FontWeight.Medium, 24),
        bodyMedium = t(15, FontWeight.Medium, 21),
        bodySmall = t(13, FontWeight.Medium, 18),
        labelLarge = t(15, FontWeight.SemiBold, 20),
        labelMedium = t(13, FontWeight.SemiBold, 17),
        labelSmall = t(12, FontWeight.SemiBold, 16),
    )
}

@Composable
fun CarWorldTheme(appearance: String, content: @Composable () -> Unit) {
    val dark = when (appearance) {
        "light" -> false
        "dark" -> true
        else -> isSystemInDarkTheme()
    }
    val p = if (dark) DarkPalette else LightPalette

    // Status / navigation bar icons: dark icons on the light look, light icons on the dark look
    val view = LocalView.current
    if (!view.isInEditMode) {
        SideEffect {
            val window = (view.context as? Activity)?.window ?: return@SideEffect
            val c = WindowCompat.getInsetsController(window, view)
            c.isAppearanceLightStatusBars = !dark
            c.isAppearanceLightNavigationBars = !dark
        }
    }

    val scheme = if (dark) darkColorScheme(
        primary = p.accent, onPrimary = p.onAccent, secondary = p.accent2,
        background = Color.Transparent, surface = Color(0xFF1C1C24), onSurface = p.text, onBackground = p.text,
        surfaceVariant = p.glassTop, onSurfaceVariant = p.textMid, outline = p.edgeLight,
    ) else lightColorScheme(
        primary = p.accent, onPrimary = p.onAccent, secondary = p.accent2,
        background = Color.Transparent, surface = Color(0xFFF7F8FA), onSurface = p.text, onBackground = p.text,
        surfaceVariant = p.glassTop, onSurfaceVariant = p.textMid, outline = p.edgeDark,
    )
    CompositionLocalProvider(
        LocalPalette provides p,
        LocalAccent provides p.accent,
        LocalAccent2 provides p.accent2,
    ) {
        MaterialTheme(colorScheme = scheme, typography = typography(p)) {
            CompositionLocalProvider(LocalContentColor provides p.text) {
                Box(Modifier.fillMaxSize()) {
                    Image(
                        painter = painterResource(if (dark) R.drawable.bg_dark else R.drawable.bg_light),
                        contentDescription = null,
                        modifier = Modifier.fillMaxSize(),
                        contentScale = ContentScale.Crop,
                    )
                    content()
                }
            }
        }
    }
}

/** Liquid-glass surface: frosted translucent fill, bright top edge fading to a soft lower edge. */
@Composable
fun Modifier.glass(shape: Shape = RoundedCornerShape(22.dp), strong: Boolean = false): Modifier {
    val p = LocalPalette.current
    return this
        .clip(shape)
        .background(
            Brush.verticalGradient(
                if (strong) listOf(p.glassStrongTop, p.glassStrongBottom) else listOf(p.glassTop, p.glassBottom)
            )
        )
        .border(1.dp, Brush.verticalGradient(listOf(p.edgeLight, p.edgeDark)), shape)
}
