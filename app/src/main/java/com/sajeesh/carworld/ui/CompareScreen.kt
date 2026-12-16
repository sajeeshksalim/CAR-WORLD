package com.sajeesh.carworld.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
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
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.AppVm
import com.sajeesh.carworld.MAX_COMPARE
import com.sajeesh.carworld.data.Car
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.flagOf
import kotlin.math.roundToInt

private val LABEL_W = 104.dp
private val COL_W = 150.dp

/** Which value wins a row: higher or lower is better, or no winner (text rows). */
private enum class Best { HIGH, LOW, NONE }

private class SpecRow(val label: String, val best: Best, val num: (Car) -> Double?, val text: (Car) -> String)

/** Rough monthly payment: 20% down, 5.25% flat, 60 months — same basis for every car. */
private fun quickEmi(price: Int): Int {
    val financed = price * 0.8
    return ((financed + financed * 0.0525 * 5) / 60).roundToInt()
}

private fun rows(db: CarDb): List<SpecRow> = listOf(
    SpecRow("Price from", Best.LOW, { it.priceMin.toDouble().takeIf { v -> v > 0 } }, { sar(it.priceMin) }),
    SpecRow("Price to", Best.NONE, { null }, { sar(it.priceMax) }),
    SpecRow("EMI approx.*", Best.LOW, { quickEmi(it.priceMin).toDouble() }, { sar(quickEmi(it.priceMin)) + "/mo" }),
    SpecRow("Status", Best.NONE, { null }, { if (it.used) "Used · ${it.years}" else if (it.soldInKsa) "New · sold in KSA" else "New · not in KSA" }),
    SpecRow("Origin", Best.NONE, { null }, { c -> db.brandOf(c)?.let { "${flagOf(it.country)} ${it.country}" } ?: "—" }),
    SpecRow("Body", Best.NONE, { null }, { it.body }),
    SpecRow("Fuel", Best.NONE, { null }, { it.fuel }),
    SpecRow("Engine", Best.NONE, { null }, { it.engine }),
    SpecRow("Power", Best.HIGH, { it.hp.toDouble().takeIf { v -> v > 0 } }, { if (it.hp > 0) "${it.hp} hp" else "—" }),
    SpecRow("Torque", Best.HIGH, { it.torque.toDouble().takeIf { v -> v > 0 } }, { if (it.torque > 0) "${it.torque} Nm" else "—" }),
    SpecRow("0–100 km/h", Best.LOW, { it.accel.takeIf { v -> v > 0 } }, { if (it.accel > 0) "${it.accel} s" else "—" }),
    SpecRow("Gearbox", Best.NONE, { null }, { it.transmission }),
    SpecRow("Drive", Best.NONE, { null }, { it.drive }),
    SpecRow("Fuel use / range", Best.NONE, { null }, { it.economy }),
    SpecRow("Seats", Best.HIGH, { it.seats.toDouble().takeIf { v -> v > 0 } }, { if (it.seats > 0) "${it.seats}" else "—" }),
    SpecRow("Reliability", Best.HIGH, { it.reliability.toDouble().takeIf { v -> v > 0 } }, { "★".repeat(it.reliability) + "☆".repeat((5 - it.reliability).coerceAtLeast(0)) }),
    SpecRow("Red warnings", Best.LOW, { c -> c.faults.count { it.red }.toDouble() }, { c -> "${c.faults.count { it.red }} of ${c.faults.size}" }),
    SpecRow("Strengths", Best.NONE, { null }, { it.pros.joinToString("\n") { p -> "• $p" }.ifBlank { "—" } }),
    SpecRow("Weaknesses", Best.NONE, { null }, { it.cons.joinToString("\n") { p -> "• $p" }.ifBlank { "—" } }),
    SpecRow("Known problems", Best.NONE, { null }, { it.problems.joinToString("\n") { p -> "• $p" }.ifBlank { "—" } }),
)

@Composable
fun CompareScreen(vm: AppVm, bottomPadding: androidx.compose.foundation.layout.PaddingValues, onCar: (String) -> Unit) {
    val db = vm.db
    val cars = vm.compare.mapNotNull { db.carMap[it] }
    var picking by rememberSaveable { mutableStateOf(false) }
    var query by rememberSaveable { mutableStateOf("") }
    val accent = LocalAccent.current
    val hScroll = rememberScrollState()

    Column(Modifier.fillMaxSize()) {
        ScreenHeader("Compare", "${cars.size} of $MAX_COMPARE cars · best value highlighted")
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp)) {

            if (cars.size < MAX_COMPARE) {
                if (!picking) {
                    ActionButton("Add a car to compare", Icons.Filled.Add, Modifier.fillMaxWidth()) { picking = true }
                } else {
                    GlassCard(Modifier.fillMaxWidth(), strong = true) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            TextField(
                                value = query, onValueChange = { query = it },
                                modifier = Modifier.weight(1f),
                                placeholder = { Text("Type a car, e.g. Prado, CX-9…", color = TextLow) },
                                leadingIcon = { Icon(Icons.Filled.Search, null, tint = accent) },
                                singleLine = true,
                                keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search),
                                textStyle = MaterialTheme.typography.bodyLarge,
                                colors = TextFieldDefaults.colors(
                                    focusedContainerColor = Color.Transparent, unfocusedContainerColor = Color.Transparent,
                                    focusedIndicatorColor = accent, unfocusedIndicatorColor = Color.White.copy(alpha = 0.3f),
                                    focusedTextColor = TextHigh, unfocusedTextColor = TextHigh, cursorColor = accent,
                                ),
                            )
                            IconButton(onClick = { picking = false; query = "" }) { Icon(Icons.Filled.Close, "Close", tint = TextHigh) }
                        }
                        val words = query.lowercase().split(" ").filter { it.isNotBlank() }
                        val matches = if (words.isEmpty()) emptyList() else db.cars.filter { c ->
                            val hay = (db.fullName(c) + " " + c.years + " " + c.body + " " + c.trims.joinToString(" ") { it.name }).lowercase()
                            val compact = hay.replace(" ", "").replace("-", "")
                            c.id !in vm.compare && words.all { hay.contains(it) || compact.contains(it.replace("-", "")) }
                        }.take(25)
                        if (words.isNotEmpty() && matches.isEmpty()) {
                            Text("No cars found", style = MaterialTheme.typography.bodyMedium, color = TextMid, modifier = Modifier.padding(top = 10.dp))
                        }
                        matches.forEach { c ->
                            Row(
                                Modifier.fillMaxWidth().clickable { vm.toggleCompare(c.id); query = ""; picking = vm.compare.size < MAX_COMPARE }
                                    .padding(vertical = 10.dp),
                                verticalAlignment = Alignment.CenterVertically,
                            ) {
                                Icon(bodyIcon(c.body), null, tint = accent, modifier = Modifier.size(20.dp))
                                Spacer(Modifier.width(10.dp))
                                Column(Modifier.weight(1f)) {
                                    Text(db.fullName(c), style = MaterialTheme.typography.titleSmall)
                                    Text(
                                        if (c.used) "Used · ${c.years}" else "${c.body} · ${shortSar(c.priceMin)}+",
                                        style = MaterialTheme.typography.bodySmall, color = TextMid,
                                    )
                                }
                                Icon(Icons.Filled.Add, "Add", tint = accent)
                            }
                        }
                    }
                }
                Spacer(Modifier.height(12.dp))
            }

            if (cars.isEmpty()) {
                GlassCard(Modifier.fillMaxWidth()) {
                    Text("No cars selected yet", style = MaterialTheme.typography.titleMedium)
                    Text(
                        "Tap \"Add a car to compare\" above, or tap the ⇄ button next to any car in a list, or \"Add to compare\" on a car page. You can compare up to $MAX_COMPARE cars.",
                        style = MaterialTheme.typography.bodyMedium, color = TextMid,
                    )
                }
                return@Column
            }

            // Table: fixed label column + horizontally scrolling car columns
            Column(Modifier.fillMaxWidth().glass(RoundedCornerShape(22.dp), strong = true).padding(vertical = 8.dp)) {
                Row(Modifier.fillMaxWidth()) {
                    Spacer(Modifier.width(LABEL_W))
                    Row(Modifier.horizontalScroll(hScroll)) {
                        cars.forEach { c ->
                            Column(Modifier.width(COL_W).padding(horizontal = 8.dp)) {
                                Row(verticalAlignment = Alignment.Top) {
                                    Column(Modifier.weight(1f).clickable { onCar(c.id) }) {
                                        Text(db.brandOf(c)?.name ?: "", style = MaterialTheme.typography.labelMedium, color = accent, maxLines = 1)
                                        Text(c.name, style = MaterialTheme.typography.titleSmall, maxLines = 2, overflow = TextOverflow.Ellipsis)
                                    }
                                    Icon(
                                        Icons.Filled.Close, "Remove", tint = TextMid,
                                        modifier = Modifier.size(20.dp).clickable { vm.toggleCompare(c.id) },
                                    )
                                }
                            }
                        }
                    }
                }
                Spacer(Modifier.height(6.dp))
                rows(db).forEachIndexed { i, r ->
                    val values = cars.map { r.num(it) }
                    val known = values.filterNotNull()
                    val winner: Double? = if (r.best == Best.NONE || known.size < 2 || known.distinct().size < 2) null
                    else if (r.best == Best.HIGH) known.max() else known.min()
                    Row(
                        Modifier.fillMaxWidth()
                            .then(if (i % 2 == 0) Modifier.background(Color.White.copy(alpha = 0.06f)) else Modifier)
                            .padding(vertical = 8.dp),
                    ) {
                        Text(
                            r.label, style = MaterialTheme.typography.labelMedium, color = TextMid,
                            modifier = Modifier.width(LABEL_W).padding(start = 12.dp, end = 6.dp),
                        )
                        Row(Modifier.horizontalScroll(hScroll)) {
                            cars.forEachIndexed { j, c ->
                                val win = winner != null && values[j] == winner
                                Text(
                                    r.text(c),
                                    style = MaterialTheme.typography.bodyMedium,
                                    fontWeight = if (win) FontWeight.ExtraBold else FontWeight.Medium,
                                    color = if (win) accent else TextHigh,
                                    modifier = Modifier.width(COL_W).padding(horizontal = 8.dp),
                                )
                            }
                        }
                    }
                }
            }
            Text(
                "Highlighted = best in that row. *EMI is a rough guide: 20% down, 5.25% flat rate, 60 months — use the EMI tab for your own numbers. " +
                    "Swipe the table sideways when comparing 3 cars.",
                style = MaterialTheme.typography.bodySmall, color = TextLow,
                modifier = Modifier.padding(top = 12.dp),
            )
            Row(Modifier.fillMaxWidth().padding(top = 12.dp, bottom = 24.dp + bottomPadding.calculateBottomPadding()), horizontalArrangement = Arrangement.End) {
                GlassChip("Clear all", false, { vm.clearCompare() }, Icons.Filled.Close)
            }
            Spacer(Modifier.navigationBarsPadding())
        }
    }
}
