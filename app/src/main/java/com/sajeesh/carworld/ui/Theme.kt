package com.sajeesh.carworld.ui

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.sajeesh.carworld.R

data class Wallpaper(val id: String, val name: String, val res: Int, val accent: Color, val accent2: Color)

val WALLPAPERS = listOf(
    Wallpaper("night", "Night Drive", R.drawable.wp_night, Color(0xFFFFB347), Color(0xFFFF5E62)),
    Wallpaper("desert", "Desert Dusk", R.drawable.wp_desert, Color(0xFFFFC27A), Color(0xFFFF7A9A)),
    Wallpaper("aurora", "Aurora", R.drawable.wp_aurora, Color(0xFF64FFDA), Color(0xFFB388FF)),
    Wallpaper("carbon", "Carbon Red", R.drawable.wp_carbon, Color(0xFFFF5252), Color(0xFFFFA06A)),
)

fun wallpaperById(id: String) = WALLPAPERS.firstOrNull { it.id == id } ?: WALLPAPERS[0]

val LocalAccent = staticCompositionLocalOf { Color(0xFFFFB347) }
val LocalAccent2 = staticCompositionLocalOf { Color(0xFFFF5E62) }

val TextHigh = Color(0xFFFFFFFF)
val TextMid = Color(0xEBFFFFFF)
val TextLow = Color(0xB3FFFFFF)
val Good = Color(0xFF69F0AE)
val Bad = Color(0xFFFF8A80)
val Warn = Color(0xFFFFD180)

private val shadow = Shadow(Color(0x99000000), Offset(0f, 2f), 8f)

private fun t(size: Int, weight: FontWeight, line: Int = size + 6, shadowed: Boolean = false) = TextStyle(
    fontSize = size.sp, fontWeight = weight, lineHeight = line.sp, color = TextHigh,
    shadow = if (shadowed) shadow else null,
)

private val AppTypography = Typography(
    displaySmall = t(34, FontWeight.ExtraBold, 40, true),
    headlineMedium = t(28, FontWeight.Bold, 34, true),
    headlineSmall = t(24, FontWeight.Bold, 30, true),
    titleLarge = t(21, FontWeight.Bold, 27, true),
    titleMedium = t(17, FontWeight.SemiBold, 23),
    titleSmall = t(15, FontWeight.SemiBold, 21),
    bodyLarge = t(17, FontWeight.Medium, 24),
    bodyMedium = t(15, FontWeight.Medium, 21),
    bodySmall = t(13, FontWeight.Medium, 18),
    labelLarge = t(15, FontWeight.SemiBold, 20),
    labelMedium = t(13, FontWeight.SemiBold, 17),
    labelSmall = t(12, FontWeight.SemiBold, 16),
)

@Composable
fun CarWorldTheme(wallpaper: Wallpaper, content: @Composable () -> Unit) {
    val scheme = darkColorScheme(
        primary = wallpaper.accent,
        onPrimary = Color(0xFF1A1A1A),
        secondary = wallpaper.accent2,
        background = Color.Transparent,
        surface = Color(0xFF1C1C28),
        onSurface = TextHigh,
        onBackground = TextHigh,
        surfaceVariant = Color(0x33FFFFFF),
        onSurfaceVariant = TextMid,
        outline = Color(0x66FFFFFF),
    )
    CompositionLocalProvider(LocalAccent provides wallpaper.accent, LocalAccent2 provides wallpaper.accent2) {
        MaterialTheme(colorScheme = scheme, typography = AppTypography) {
            Box(Modifier.fillMaxSize()) {
                Image(
                    painter = painterResource(wallpaper.res),
                    contentDescription = null,
                    modifier = Modifier.fillMaxSize(),
                    contentScale = ContentScale.Crop,
                )
                // Gentle dark veil so white text stays crisp on any wallpaper
                Box(
                    Modifier.fillMaxSize().background(
                        Brush.verticalGradient(listOf(Color(0x55000000), Color(0x33000000), Color(0x77000000)))
                    )
                )
                content()
            }
        }
    }
}

/** Frosted-glass surface: translucent fill, soft highlight and a bright hairline edge. */
fun Modifier.glass(shape: Shape = RoundedCornerShape(22.dp), strong: Boolean = false): Modifier =
    this
        .clip(shape)
        .background(Color.Black.copy(alpha = if (strong) 0.32f else 0.22f))
        .background(
            Brush.verticalGradient(
                listOf(
                    Color.White.copy(alpha = if (strong) 0.20f else 0.15f),
                    Color.White.copy(alpha = if (strong) 0.08f else 0.05f),
                )
            )
        )
        .border(
            1.dp,
            Brush.linearGradient(listOf(Color.White.copy(alpha = 0.55f), Color.White.copy(alpha = 0.10f), Color.White.copy(alpha = 0.30f))),
            shape,
        )
