package com.sajeesh.carworld.ui

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Tune
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RangeSlider
import androidx.compose.material3.SliderDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.ENGINE_BANDS
import com.sajeesh.carworld.FilterState
import com.sajeesh.carworld.PRICE_STEPS
import com.sajeesh.carworld.STATUS_OPTIONS
import com.sajeesh.carworld.SortBy
import com.sajeesh.carworld.apply
import com.sajeesh.carworld.data.BODY_TYPES
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.FUEL_TYPES
import kotlin.math.roundToInt

private fun stepLabel(i: Int): String =
    if (i >= PRICE_STEPS.lastIndex) "No limit" else if (i == 0) "SAR 0" else shortSar(PRICE_STEPS[i])

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun SearchScreen(db: CarDb, f: FilterState, bottomPadding: PaddingValues, onCar: (String) -> Unit) {
    var showFilters by rememberSaveable { mutableStateOf(false) }
    val results = db.apply(f)
    val accent = LocalAccent.current
    val focus = remember { FocusRequester() }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp),
    ) {
        item {
            Column(Modifier.statusBarsPadding().padding(top = 14.dp, bottom = 12.dp, start = 4.dp)) {
                Text("Search & Filter", style = MaterialTheme.typography.headlineMedium)
            }
        }
        item {
            Row(verticalAlignment = Alignment.CenterVertically) {
                TextField(
                    value = f.query,
                    onValueChange = { f.query = it },
                    modifier = Modifier.weight(1f).glass(RoundedCornerShape(50), strong = true).focusRequester(focus),
                    placeholder = { Text("e.g. CX-9, Pajero, Toyota hybrid…", color = TextLow) },
                    leadingIcon = { Icon(Icons.Filled.Search, null, tint = accent) },
                    trailingIcon = {
                        if (f.query.isNotEmpty()) IconButton(onClick = { f.query = "" }) {
                            Icon(Icons.Filled.Close, "Clear", tint = TextHigh)
                        }
                    },
                    singleLine = true,
                    textStyle = MaterialTheme.typography.bodyLarge,
                    colors = TextFieldDefaults.colors(
                        focusedContainerColor = Color.Transparent, unfocusedContainerColor = Color.Transparent,
                        focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent,
                        focusedTextColor = TextHigh, unfocusedTextColor = TextHigh, cursorColor = accent,
                    ),
                )
                Spacer(Modifier.width(10.dp))
                val n = f.activeCount()
                Row(
                    Modifier.glass(RoundedCornerShape(50), strong = showFilters).clickable { showFilters = !showFilters }
                        .padding(horizontal = 14.dp, vertical = 15.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.Filled.Tune, "Filters", tint = accent)
                    if (n > 0) {
                        Spacer(Modifier.width(6.dp)); Text("$n", style = MaterialTheme.typography.labelLarge, color = accent)
                    }
                }
            }
        }
        item {
            AnimatedVisibility(visible = showFilters) {
                GlassCard(Modifier.fillMaxWidth().padding(top = 12.dp), strong = true) {
                    FilterLabel("Model status")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        STATUS_OPTIONS.forEach { st ->
                            GlassChip(if (st == "Discontinued") "Discontinued (used)" else st, f.status == st, { f.status = st })
                        }
                    }
                    FilterLabel("Body type")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        BODY_TYPES.forEach { b ->
                            GlassChip(b, b in f.bodies, { if (b in f.bodies) f.bodies.remove(b) else f.bodies.add(b) }, bodyIcon(b))
                        }
                    }
                    FilterLabel("Price: ${stepLabel(f.priceFrom)} – ${stepLabel(f.priceTo)}")
                    RangeSlider(
                        value = f.priceFrom.toFloat()..f.priceTo.toFloat(),
                        onValueChange = { r -> f.priceFrom = r.start.roundToInt(); f.priceTo = r.endInclusive.roundToInt() },
                        valueRange = 0f..PRICE_STEPS.lastIndex.toFloat(),
                        steps = PRICE_STEPS.size - 2,
                        colors = SliderDefaults.colors(thumbColor = accent, activeTrackColor = accent, inactiveTrackColor = Color.White.copy(alpha = 0.25f)),
                    )
                    FilterLabel("Fuel")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        FUEL_TYPES.forEach { x -> GlassChip(x, x in f.fuels, { if (x in f.fuels) f.fuels.remove(x) else f.fuels.add(x) }) }
                    }
                    FilterLabel("Engine size")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        ENGINE_BANDS.forEach { e -> GlassChip(e, f.engine == e, { f.engine = e }) }
                    }
                    FilterLabel("Seats")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf(0 to "Any", 5 to "5+", 7 to "7+", 8 to "8+").forEach { (v, l) -> GlassChip(l, f.minSeats == v, { f.minSeats = v }) }
                    }
                    FilterLabel("Origin (brand country)")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        db.countries.forEach { c -> GlassChip(c, c in f.origins, { if (c in f.origins) f.origins.remove(c) else f.origins.add(c) }) }
                    }
                    FilterLabel("Availability & sorting")
                    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        GlassChip("Sold in KSA only", f.ksaOnly, { f.ksaOnly = !f.ksaOnly })
                        SortBy.entries.forEach { s -> GlassChip(s.label, f.sort == s, { f.sort = s }) }
                    }
                    Spacer(Modifier.padding(4.dp))
                    GlassChip("Reset all filters", false, { f.reset() }, Icons.Filled.Close)
                }
            }
        }
        item {
            Text(
                "${results.size} cars found", style = MaterialTheme.typography.titleMedium, color = TextMid,
                modifier = Modifier.padding(top = 14.dp, bottom = 6.dp, start = 4.dp),
            )
        }
        items(results, key = { it.id }) { car -> CarRow(db, car) { onCar(car.id) } }
    }
}

@Composable
private fun FilterLabel(text: String) {
    Text(text, style = MaterialTheme.typography.titleSmall, color = LocalAccent.current, modifier = Modifier.padding(top = 14.dp, bottom = 8.dp))
}
