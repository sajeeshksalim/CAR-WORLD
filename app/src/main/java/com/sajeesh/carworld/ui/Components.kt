package com.sajeesh.carworld.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.AirportShuttle
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.CompareArrows
import androidx.compose.material.icons.filled.CarRental
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.DirectionsCarFilled
import androidx.compose.material.icons.filled.LocalShipping
import androidx.compose.material.icons.filled.Luggage
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.StarBorder
import androidx.compose.material.icons.filled.WbSunny
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import android.widget.Toast
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.sajeesh.carworld.data.Car
import com.sajeesh.carworld.data.CarDb
import java.text.NumberFormat
import java.util.Locale

/** Lets any car row add/remove the car from the compare list. */
class CompareCtl(val ids: List<String>, val toggle: (String) -> Boolean)

val LocalCompare = compositionLocalOf<CompareCtl?> { null }

fun bodyIcon(body: String): ImageVector = when (body) {
    "Sedan" -> Icons.Filled.DirectionsCar
    "SUV" -> Icons.Filled.DirectionsCarFilled
    "Pickup" -> Icons.Filled.LocalShipping
    "Hatchback" -> Icons.Filled.CarRental
    "Coupe" -> Icons.Filled.Speed
    "Convertible" -> Icons.Filled.WbSunny
    "Van/MPV" -> Icons.Filled.AirportShuttle
    "Wagon" -> Icons.Filled.Luggage
    else -> Icons.Filled.DirectionsCar
}

private val nf = NumberFormat.getIntegerInstance(Locale.US)
fun sar(v: Int): String = "SAR " + nf.format(v)
fun num(v: Int): String = nf.format(v)

fun shortSar(v: Int): String = when {
    v >= 1_000_000 -> "SAR " + String.format(Locale.US, "%.2f", v / 1_000_000.0).trimEnd('0').trimEnd('.') + "M"
    v >= 1_000 -> "SAR " + (v / 1000) + "K"
    else -> "SAR $v"
}

fun priceRange(c: Car): String =
    if (c.priceMax > c.priceMin) "${sar(c.priceMin)} – ${num(c.priceMax)}" else sar(c.priceMin)

@Composable
fun GlassCard(
    modifier: Modifier = Modifier,
    strong: Boolean = false,
    onClick: (() -> Unit)? = null,
    content: @Composable ColumnScope.() -> Unit,
) {
    val base = modifier.glass(RoundedCornerShape(22.dp), strong)
    Column(
        (if (onClick != null) base.clickable(onClick = onClick) else base).padding(16.dp),
        content = content,
    )
}

@Composable
fun ScreenHeader(title: String, subtitle: String? = null, onBack: (() -> Unit)? = null) {
    Row(
        Modifier.fillMaxWidth().statusBarsPadding().padding(start = 8.dp, end = 16.dp, top = 8.dp, bottom = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (onBack != null) {
            IconButton(onClick = onBack, modifier = Modifier.glass(CircleShape)) {
                Icon(Icons.AutoMirrored.Filled.ArrowBack, "Back", tint = TextHigh)
            }
            Spacer(Modifier.width(12.dp))
        } else Spacer(Modifier.width(8.dp))
        Column(Modifier.weight(1f)) {
            Text(title, style = MaterialTheme.typography.headlineSmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
            if (subtitle != null) Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = TextMid)
        }
    }
}

@Composable
fun SectionTitle(text: String, modifier: Modifier = Modifier) {
    Text(
        text, style = MaterialTheme.typography.titleLarge,
        modifier = modifier.padding(top = 18.dp, bottom = 10.dp, start = 4.dp),
    )
}

@Composable
fun Monogram(text: String, size: Int = 52) {
    val a = LocalAccent.current
    val b = LocalAccent2.current
    Box(
        Modifier.size(size.dp)
            .background(Brush.linearGradient(listOf(a.copy(alpha = 0.95f), b.copy(alpha = 0.85f))), CircleShape)
            .border(1.5.dp, Color.White.copy(alpha = 0.6f), CircleShape),
        contentAlignment = Alignment.Center,
    ) {
        val letters = text.split(" ", "-").filter { it.isNotBlank() }.take(2).joinToString("") { it.take(1) }.uppercase()
        Text(letters, fontSize = (size * 0.36).sp, fontWeight = FontWeight.ExtraBold, color = Color(0xFF15151F))
    }
}

@Composable
fun IconBubble(icon: ImageVector, size: Int = 46) {
    val a = LocalAccent.current
    Box(
        Modifier.size(size.dp).background(a.copy(alpha = 0.22f), CircleShape)
            .border(1.dp, a.copy(alpha = 0.7f), CircleShape),
        contentAlignment = Alignment.Center,
    ) { Icon(icon, null, tint = a, modifier = Modifier.size((size * 0.55).dp)) }
}

@Composable
fun Tag(text: String, color: Color = LocalAccent.current) {
    Text(
        text,
        style = MaterialTheme.typography.labelSmall,
        color = color,
        modifier = Modifier
            .background(color.copy(alpha = 0.16f), RoundedCornerShape(50))
            .border(1.dp, color.copy(alpha = 0.6f), RoundedCornerShape(50))
            .padding(horizontal = 9.dp, vertical = 3.dp),
    )
}

@Composable
fun GlassChip(text: String, selected: Boolean, onClick: () -> Unit, icon: ImageVector? = null) {
    val a = LocalAccent.current
    val shape = RoundedCornerShape(50)
    Row(
        Modifier
            .then(if (selected) Modifier.background(a.copy(alpha = 0.9f), shape).border(1.dp, Color.White.copy(alpha = 0.7f), shape) else Modifier.glass(shape))
            .clickable(onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 9.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        val fg = if (selected) Color(0xFF15151F) else TextHigh
        if (icon != null) {
            Icon(icon, null, tint = fg, modifier = Modifier.size(18.dp)); Spacer(Modifier.width(6.dp))
        }
        Text(text, style = MaterialTheme.typography.labelLarge, color = fg)
    }
}

@Composable
fun Stars(value: Int, tint: Color = Warn) {
    Row {
        for (i in 1..5) Icon(
            if (i <= value) Icons.Filled.Star else Icons.Filled.StarBorder, null,
            tint = tint, modifier = Modifier.size(18.dp),
        )
    }
}

@Composable
fun CarRow(db: CarDb, car: Car, showBrand: Boolean = true, onClick: () -> Unit) {
    GlassCard(Modifier.fillMaxWidth().padding(vertical = 5.dp), onClick = onClick) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            IconBubble(bodyIcon(car.body))
            Spacer(Modifier.width(14.dp))
            Column(Modifier.weight(1f)) {
                Text(
                    if (showBrand) db.fullName(car) else car.name,
                    style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis,
                )
                val parts = listOfNotNull(car.body, car.fuel, if (car.hp > 0) "${car.hp} hp" else null)
                Text(parts.joinToString(" · "), style = MaterialTheme.typography.bodySmall, color = TextMid, maxLines = 1)
            }
            Spacer(Modifier.width(8.dp))
            Column(horizontalAlignment = Alignment.End) {
                Text(shortSar(car.priceMin) + "+", style = MaterialTheme.typography.titleSmall, color = LocalAccent.current)
                if (car.used) Text("used · ${car.years}", style = MaterialTheme.typography.labelSmall, color = Warn)
                else if (car.estimated) Text("estimate", style = MaterialTheme.typography.labelSmall, color = TextLow)
            }
            val ctl = LocalCompare.current
            if (ctl != null) {
                val context = LocalContext.current
                val inList = car.id in ctl.ids
                val a = LocalAccent.current
                Spacer(Modifier.width(10.dp))
                Box(
                    Modifier.size(38.dp)
                        .then(if (inList) Modifier.background(a, CircleShape) else Modifier.glass(CircleShape))
                        .clickable {
                            if (!ctl.toggle(car.id)) Toast.makeText(context, "You can compare up to 3 cars", Toast.LENGTH_SHORT).show()
                        },
                    contentAlignment = Alignment.Center,
                ) {
                    Icon(
                        if (inList) Icons.Filled.Check else Icons.Filled.CompareArrows,
                        if (inList) "Remove from compare" else "Add to compare",
                        tint = if (inList) Color(0xFF15151F) else TextHigh, modifier = Modifier.size(20.dp),
                    )
                }
            }
        }
    }
}

@Composable
fun KeyValue(label: String, value: String) {
    Row(Modifier.fillMaxWidth().padding(vertical = 5.dp), horizontalArrangement = Arrangement.SpaceBetween) {
        Text(label, style = MaterialTheme.typography.bodyMedium, color = TextMid)
        Spacer(Modifier.width(12.dp))
        Text(value, style = MaterialTheme.typography.bodyLarge, fontWeight = FontWeight.Bold)
    }
}
