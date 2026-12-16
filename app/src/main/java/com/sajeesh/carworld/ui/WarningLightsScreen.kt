package com.sajeesh.carworld.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.DirectionsCar
import androidx.compose.material.icons.filled.ExpandLess
import androidx.compose.material.icons.filled.ExpandMore
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Visibility
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.flagOf

private fun lightColor(c: String): Color = when (c) {
    "red" -> Color(0xFFFF5252)
    "amber" -> Color(0xFFFFC107)
    "green" -> Color(0xFF69F0AE)
    else -> Color(0xFF64B5F6)
}

@Composable
fun WarningLightsScreen(db: CarDb, bottomPadding: PaddingValues, onCar: (String) -> Unit, onBack: (() -> Unit)? = null) {
    var mode by rememberSaveable { mutableStateOf("car") }
    var filter by rememberSaveable { mutableStateOf("all") }
    var brandId by rememberSaveable { mutableStateOf("") }
    var query by rememberSaveable { mutableStateOf("") }
    val expanded = remember { mutableStateListOf<String>() }
    val accent = LocalAccent.current

    val q = query.trim().lowercase()
    val words = q.split(" ").filter { it.isNotBlank() }
    // Each result: car + the warning signs to show (all, or only those matching a symptom search)
    val carResults = if (mode != "car") emptyList() else db.cars
        .filter { brandId.isBlank() || it.brandId == brandId }
        .mapNotNull { c ->
            if (words.isEmpty()) return@mapNotNull c to c.faults
            val name = (db.fullName(c) + " " + c.years + " " + c.trims.joinToString(" ") { it.name }).lowercase()
            val compact = name.replace(" ", "").replace("-", "")
            if (words.all { name.contains(it) || compact.contains(it.replace("-", "")) }) return@mapNotNull c to c.faults
            val hits = c.faults.filter { f -> words.all { w -> (f.sign + " " + f.cause + " " + f.action).lowercase().contains(w) } }
            if (hits.isNotEmpty()) c to hits else null
        }
        .sortedBy { db.fullName(it.first) }
    val showCars = brandId.isNotBlank() || words.isNotEmpty()

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp),
    ) {
        item {
            if (onBack != null) ScreenHeader("Warnings", "Warning signs by car & dashboard lights", onBack)
            else Column(Modifier.statusBarsPadding().padding(top = 14.dp, bottom = 8.dp, start = 4.dp)) {
                Text("Warnings", style = MaterialTheme.typography.headlineMedium)
                Text("Warning signs by car & dashboard lights", style = MaterialTheme.typography.bodyMedium, color = TextMid)
            }
        }
        item {
            Row(Modifier.padding(bottom = 10.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                GlassChip("By car / brand", mode == "car", { mode = "car" }, Icons.Filled.DirectionsCar)
                GlassChip("Dashboard lights", mode == "lights", { mode = "lights" }, Icons.Filled.Warning)
            }
        }

        if (mode == "car") {
            item {
                TextField(
                    value = query, onValueChange = { query = it },
                    modifier = Modifier.fillMaxWidth().glass(RoundedCornerShape(50), strong = true),
                    placeholder = { Text("Car or symptom, e.g. Pajero, C200, shudder", color = TextLow) },
                    leadingIcon = { Icon(Icons.Filled.Search, null, tint = accent) },
                    trailingIcon = { if (query.isNotEmpty()) IconButton(onClick = { query = "" }) { Icon(Icons.Filled.Close, "Clear", tint = TextHigh) } },
                    singleLine = true,
                    textStyle = MaterialTheme.typography.bodyLarge,
                    colors = TextFieldDefaults.colors(
                        focusedContainerColor = Color.Transparent, unfocusedContainerColor = Color.Transparent,
                        focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent,
                        focusedTextColor = TextHigh, unfocusedTextColor = TextHigh, cursorColor = accent,
                    ),
                )
            }
            item {
                LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(vertical = 10.dp)) {
                    item { GlassChip("All brands", brandId.isBlank(), { brandId = "" }) }
                    items(db.brands.sortedBy { it.name }, key = { it.id }) { b ->
                        GlassChip(b.name, brandId == b.id, { brandId = b.id })
                    }
                }
            }
            if (!showCars) {
                item {
                    GlassCard(Modifier.fillMaxWidth()) {
                        Text("Pick a brand or search", style = MaterialTheme.typography.titleMedium)
                        Text(
                            "Choose a brand above (e.g. Toyota, Mazda, Mitsubishi) to see every model's warning signs, " +
                                "or search a car name or a symptom like \"shudder\", \"knocking\" or \"suspension\".",
                            style = MaterialTheme.typography.bodyMedium, color = TextMid,
                        )
                    }
                }
            } else {
                item {
                    Text(
                        "${carResults.size} cars", style = MaterialTheme.typography.titleSmall, color = TextMid,
                        modifier = Modifier.padding(start = 4.dp, bottom = 6.dp),
                    )
                }
                items(carResults, key = { it.first.id }) { (car, faults) ->
                    val brand = db.brandOf(car)
                    val open = car.id in expanded || words.isNotEmpty()
                    val reds = faults.count { it.red }
                    Column(Modifier.fillMaxWidth().padding(vertical = 5.dp)) {
                        GlassCard(Modifier.fillMaxWidth(), strong = open, onClick = {
                            if (car.id in expanded) expanded.remove(car.id) else expanded.add(car.id)
                        }) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                IconBubble(bodyIcon(car.body), 40)
                                Spacer(Modifier.width(12.dp))
                                Column(Modifier.weight(1f)) {
                                    Text(
                                        "${brand?.name ?: ""} ${car.name}", style = MaterialTheme.typography.titleMedium,
                                    )
                                    Text(
                                        listOfNotNull(
                                            brand?.let { "${flagOf(it.country)} ${it.country}" },
                                            if (car.used) car.years else "${car.year} model",
                                            "${faults.size} signs" + if (reds > 0) " · $reds red" else "",
                                        ).joinToString(" · "),
                                        style = MaterialTheme.typography.bodySmall, color = TextMid,
                                    )
                                }
                                Icon(if (open) Icons.Filled.ExpandLess else Icons.Filled.ExpandMore, null, tint = TextHigh)
                            }
                        }
                        if (open) {
                            Spacer(Modifier.height(8.dp))
                            faults.forEach { FaultCard(it) }
                            Text(
                                "Open ${brand?.name ?: ""} ${car.name} details →",
                                style = MaterialTheme.typography.labelLarge, color = accent,
                                modifier = Modifier.padding(start = 6.dp, bottom = 6.dp).clickable { onCar(car.id) },
                            )
                        }
                    }
                }
            }
        } else {
            val list = db.warningLights.filter { filter == "all" || it.color == filter }
            item {
                GlassCard(Modifier.fillMaxWidth().padding(bottom = 10.dp), strong = true) {
                    Legend("red", "Red — stop safely as soon as possible")
                    Legend("amber", "Amber — get it checked soon")
                    Legend("green", "Green / blue — information only")
                }
            }
            item {
                LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(bottom = 8.dp)) {
                    items(listOf("all" to "All", "red" to "Red", "amber" to "Amber", "green" to "Info")) { (k, l) ->
                        GlassChip(l, filter == k, { filter = k })
                    }
                }
            }
            if (list.isEmpty()) item {
                Text("Update car data in Settings to load the warning-light guide.", style = MaterialTheme.typography.bodyMedium, color = TextMid)
            }
            items(list, key = { it.name }) { w ->
                GlassCard(Modifier.fillMaxWidth().padding(vertical = 5.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Box(Modifier.size(16.dp).background(lightColor(w.color), CircleShape))
                        Spacer(Modifier.width(10.dp))
                        Text(w.name, style = MaterialTheme.typography.titleMedium)
                    }
                    Spacer(Modifier.height(8.dp))
                    LabeledLine(Icons.Filled.Visibility, "Looks like", w.looks)
                    Spacer(Modifier.height(6.dp))
                    LabeledLine(Icons.Filled.Info, "Meaning", w.meaning)
                    Spacer(Modifier.height(6.dp))
                    LabeledLine(Icons.Filled.Info, "Common causes", w.cause)
                    Spacer(Modifier.height(6.dp))
                    LabeledLine(Icons.Filled.Build, "What to do", w.action)
                    if (w.brands.isNotBlank()) {
                        Spacer(Modifier.height(6.dp))
                        LabeledLine(Icons.Filled.DirectionsCar, "Name by car brand", w.brands.replace(" · ", "\n"))
                    } else {
                        Spacer(Modifier.height(6.dp))
                        Text("Same symbol on all car brands", style = MaterialTheme.typography.bodySmall, color = TextLow, fontWeight = FontWeight.Medium)
                    }
                }
            }
        }
    }
}

@Composable
private fun Legend(color: String, text: String) {
    Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.padding(vertical = 3.dp)) {
        Box(Modifier.size(14.dp).background(lightColor(color), CircleShape))
        Spacer(Modifier.width(10.dp))
        Text(text, style = MaterialTheme.typography.bodyMedium)
    }
}
