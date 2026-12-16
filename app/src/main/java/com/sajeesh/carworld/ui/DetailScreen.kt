package com.sajeesh.carworld.ui

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.OpenInNew
import androidx.compose.material.icons.filled.Bolt
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material.icons.filled.CompareArrows
import androidx.compose.material.icons.filled.Cancel
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.EventSeat
import androidx.compose.material.icons.filled.LocalGasStation
import androidx.compose.material.icons.filled.Public
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material.icons.filled.Speed
import androidx.compose.material.icons.filled.SwapHoriz
import androidx.compose.material.icons.filled.Timer
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Info
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.Fault
import com.sajeesh.carworld.data.flagOf

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun DetailScreen(
    db: CarDb, carId: String, onBack: () -> Unit, onEmi: (Int) -> Unit, onBrand: (String) -> Unit, onLights: () -> Unit,
    inCompare: Boolean, onToggleCompare: () -> Boolean, onOpenCompare: () -> Unit,
) {
    val car = db.carMap[carId] ?: return
    val brand = db.brandOf(car)
    val accent = LocalAccent.current
    val context = LocalContext.current

    Column(Modifier.fillMaxSize()) {
        ScreenHeader(car.name, brand?.nameWithCountry, onBack)
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp)
        ) {
            // Hero
            GlassCard(Modifier.fillMaxWidth(), strong = true) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    IconBubble(bodyIcon(car.body), 58)
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(db.fullName(car), style = MaterialTheme.typography.headlineSmall)
                        Text(
                            if (car.used) "${car.body} · ${car.fuel} · built ${car.years}"
                            else "${car.body} · ${car.fuel} · ${if (car.year > 0) car.year.toString() + " model" else ""}",
                            style = MaterialTheme.typography.bodyMedium, color = TextMid,
                        )
                    }
                }
                if (brand != null) {
                    Spacer(Modifier.height(12.dp))
                    Text(
                        "Origin: ${flagOf(brand.country)} ${brand.country}",
                        style = MaterialTheme.typography.titleSmall,
                        modifier = Modifier.clickable { onBrand(brand.id) },
                    )
                    if (brand.fullName.isNotBlank()) Text(brand.fullName, style = MaterialTheme.typography.bodyMedium, color = TextMid)
                }
                Spacer(Modifier.height(16.dp))
                Text(if (car.used) "Used-market price" else "Price", style = MaterialTheme.typography.labelLarge, color = TextMid)
                Text(priceRange(car), style = MaterialTheme.typography.headlineMedium, color = accent)
                Spacer(Modifier.height(8.dp))
                FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    if (car.used) {
                        Tag("Discontinued · ${car.years}", Warn)
                        Tag("Depends on year, km & condition", TextMid)
                    } else {
                        if (car.estimated) Tag("Estimate (converted, not a Saudi dealer price)", Warn)
                        else Tag("Approx. Saudi price incl. VAT", Good)
                        Tag(if (car.soldInKsa) "Sold in KSA" else "Not officially sold in KSA", if (car.soldInKsa) Good else Bad)
                    }
                }
                Spacer(Modifier.height(10.dp))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("Reliability", style = MaterialTheme.typography.bodyMedium, color = TextMid)
                    Spacer(Modifier.width(10.dp))
                    Stars(car.reliability)
                }
            }

            Spacer(Modifier.height(12.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                ActionButton("EMI / Lease", Icons.Filled.Calculate, Modifier.weight(1f)) { onEmi(car.priceMin) }
                ActionButton("Check prices online", Icons.AutoMirrored.Filled.OpenInNew, Modifier.weight(1f)) {
                    val q = Uri.encode("${db.fullName(car)} ${car.year} price Saudi Arabia")
                    context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse("https://www.google.com/search?q=$q")))
                }
            }

            Spacer(Modifier.height(10.dp))
            var compareMsg by remember { mutableStateOf<String?>(null) }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                ActionButton(
                    if (inCompare) "✓ In compare" else "Add to compare",
                    Icons.Filled.CompareArrows, Modifier.weight(1f),
                ) { compareMsg = if (onToggleCompare()) null else "You can compare up to 3 cars — remove one first" }
                if (inCompare) ActionButton("Open compare", Icons.AutoMirrored.Filled.OpenInNew, Modifier.weight(1f), onOpenCompare)
            }
            compareMsg?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = Warn, modifier = Modifier.padding(top = 6.dp)) }

            if (car.trims.isNotEmpty()) {
                SectionTitle("Trims / variants")
                GlassCard(Modifier.fillMaxWidth()) {
                    car.trims.forEachIndexed { i, t ->
                        Row(Modifier.fillMaxWidth().padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Text(t.name, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
                                if (t.note.isNotBlank()) Text(t.note, style = MaterialTheme.typography.bodySmall, color = TextMid)
                            }
                            if (t.price > 0) Text(
                                (if (car.used) "from " else "") + shortSar(t.price),
                                style = MaterialTheme.typography.titleSmall, color = LocalAccent.current,
                            )
                        }
                        if (i < car.trims.lastIndex) Box(Modifier.fillMaxWidth().height(1.dp).background(Color.White.copy(alpha = 0.12f)))
                    }
                }
            }

            SectionTitle("Specifications")
            val specs = listOf(
                Triple(Icons.Filled.Settings, "Engine", car.engine),
                Triple(Icons.Filled.Bolt, "Power", if (car.hp > 0) "${car.hp} hp" else "—"),
                Triple(Icons.Filled.Speed, "Torque", if (car.torque > 0) "${car.torque} Nm" else "—"),
                Triple(Icons.Filled.Timer, "0–100 km/h", if (car.accel > 0) "${car.accel} s" else "—"),
                Triple(Icons.Filled.SwapHoriz, "Gearbox", car.transmission),
                Triple(Icons.Filled.Public, "Drive", car.drive),
                Triple(Icons.Filled.LocalGasStation, if (car.fuel == "Electric") "Range / use" else "Fuel use", car.economy),
                Triple(Icons.Filled.EventSeat, "Seats", if (car.seats > 0) "${car.seats}" else "—"),
            )
            specs.chunked(2).forEach { pair ->
                Row(Modifier.fillMaxWidth().padding(bottom = 10.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    pair.forEach { (icon, label, value) -> SpecTile(icon, label, value.ifBlank { "—" }, Modifier.weight(1f)) }
                }
            }

            if (car.faults.isNotEmpty()) {
                SectionTitle("Warning signs: cause & what to do")
                car.faults.forEach { FaultCard(it) }
                ActionButton("All dashboard warning lights", Icons.Filled.Warning, Modifier.fillMaxWidth().padding(top = 4.dp), onLights)
            }

            if (car.problems.isNotEmpty() || (brand?.issues?.isNotEmpty() == true)) {
                SectionTitle("Known problems & complaints")
                GlassCard(Modifier.fillMaxWidth()) {
                    car.problems.forEach { BulletLine(it, Warn) }
                    if (brand != null && brand.issues.isNotEmpty()) {
                        Text(
                            "Across ${brand.name}", style = MaterialTheme.typography.titleSmall, color = TextMid,
                            modifier = Modifier.padding(top = if (car.problems.isEmpty()) 0.dp else 12.dp, bottom = 4.dp)
                                .clickable { onBrand(brand.id) },
                        )
                        brand.issues.forEach { BulletLine(it, Warn.copy(alpha = 0.75f)) }
                    }
                }
            }
            if (car.pros.isNotEmpty()) {
                SectionTitle("Strengths")
                GlassCard(Modifier.fillMaxWidth()) { car.pros.forEach { BulletLine(it, Good, Icons.Filled.CheckCircle) } }
            }
            if (car.cons.isNotEmpty()) {
                SectionTitle("Weaknesses")
                GlassCard(Modifier.fillMaxWidth()) { car.cons.forEach { BulletLine(it, Bad, Icons.Filled.Cancel) } }
            }
            Text(
                "Prices and specs are approximate (data of ${db.updated}) and vary by trim and dealer offers. " +
                    "Always confirm with the dealer before buying.",
                style = MaterialTheme.typography.bodySmall, color = TextLow,
                modifier = Modifier.padding(top = 18.dp, bottom = 80.dp),
            )
            Spacer(Modifier.navigationBarsPadding())
        }
    }
}

@Composable
private fun SpecTile(icon: ImageVector, label: String, value: String, modifier: Modifier) {
    Column(modifier.glass(RoundedCornerShape(18.dp)).padding(14.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Icon(icon, null, tint = LocalAccent.current, modifier = Modifier.size(18.dp))
            Spacer(Modifier.width(6.dp))
            Text(label, style = MaterialTheme.typography.labelMedium, color = TextMid)
        }
        Spacer(Modifier.height(4.dp))
        Text(value, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold, maxLines = 3, overflow = TextOverflow.Ellipsis)
    }
}

@Composable
fun ActionButton(text: String, icon: ImageVector, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val a = LocalAccent.current
    Row(
        modifier.clip(RoundedCornerShape(50)).background(a).clickable(onClick = onClick).padding(horizontal = 14.dp, vertical = 13.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.Center,
    ) {
        Icon(icon, null, tint = Color(0xFF15151F), modifier = Modifier.size(20.dp))
        Spacer(Modifier.width(8.dp))
        Text(text, style = MaterialTheme.typography.labelLarge, color = Color(0xFF15151F), maxLines = 1, overflow = TextOverflow.Ellipsis)
    }
}


@Composable
fun FaultCard(f: Fault) {
    val col = if (f.red) Bad else Warn
    GlassCard(Modifier.fillMaxWidth().padding(bottom = 10.dp)) {
        Row(verticalAlignment = Alignment.Top) {
            Icon(Icons.Filled.Warning, null, tint = col, modifier = Modifier.padding(top = 2.dp).size(22.dp))
            Spacer(Modifier.width(10.dp))
            Column(Modifier.weight(1f)) {
                Text(f.sign, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
                Tag(if (f.red) "Stop / act now" else "Check soon", col)
            }
        }
        Spacer(Modifier.height(10.dp))
        LabeledLine(Icons.Filled.Info, "Cause", f.cause)
        Spacer(Modifier.height(6.dp))
        LabeledLine(Icons.Filled.Build, "What to do", f.action)
    }
}

@Composable
fun LabeledLine(icon: ImageVector, label: String, text: String) {
    Row(verticalAlignment = Alignment.Top) {
        Icon(icon, null, tint = LocalAccent.current, modifier = Modifier.padding(top = 2.dp).size(18.dp))
        Spacer(Modifier.width(8.dp))
        Column {
            Text(label, style = MaterialTheme.typography.labelMedium, color = LocalAccent.current)
            Text(text, style = MaterialTheme.typography.bodyMedium)
        }
    }
}
