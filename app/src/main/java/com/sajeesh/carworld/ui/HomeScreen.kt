package com.sajeesh.carworld.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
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
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Public
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.data.BODY_TYPES
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.flagOf

@Composable
fun HomeScreen(
    db: CarDb,
    bottomPadding: PaddingValues,
    onSearch: () -> Unit,
    onBody: (String) -> Unit,
    onBrand: (String) -> Unit,
    onSettings: () -> Unit,
) {
    var country by rememberSaveable { mutableStateOf("All") }
    val counts = db.cars.groupingBy { it.brandId }.eachCount()
    val brands = db.brands.filter { country == "All" || it.country == country }.sortedBy { it.name }

    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp),
    ) {
        item {
            Row(Modifier.statusBarsPadding().padding(top = 18.dp, bottom = 14.dp, start = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("CAR WORLD", style = MaterialTheme.typography.displaySmall)
                    Text(
                        "${db.brands.size} brands · ${db.cars.size} models · prices in SAR",
                        style = MaterialTheme.typography.bodyLarge, color = TextMid,
                    )
                }
                androidx.compose.material3.IconButton(onClick = onSettings, modifier = Modifier.glass(androidx.compose.foundation.shape.CircleShape)) {
                    Icon(Icons.Filled.Settings, "Settings", tint = TextHigh)
                }
            }
        }
        item {
            Row(
                Modifier.fillMaxWidth().glass(RoundedCornerShape(50), strong = true).clickable(onClick = onSearch)
                    .padding(horizontal = 18.dp, vertical = 16.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(Icons.Filled.Search, null, tint = LocalAccent.current)
                Spacer(Modifier.width(12.dp))
                Text("Search any car, brand or type…", style = MaterialTheme.typography.bodyLarge, color = TextMid)
            }
        }
        item { SectionTitle("Browse by type") }
        items(BODY_TYPES.chunked(4)) { row ->
            Row(Modifier.fillMaxWidth().padding(bottom = 10.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                row.forEach { body ->
                    val n = db.cars.count { it.body == body }
                    Column(
                        Modifier.weight(1f).glass().clickable { onBody(body) }.padding(vertical = 14.dp, horizontal = 4.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                    ) {
                        IconBubble(bodyIcon(body), 44)
                        Spacer(Modifier.height(8.dp))
                        Text(body, style = MaterialTheme.typography.labelLarge, maxLines = 1, overflow = TextOverflow.Ellipsis)
                        Text("$n", style = MaterialTheme.typography.labelSmall, color = TextLow)
                    }
                }
            }
        }
        item { SectionTitle("Brands") }
        item {
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(bottom = 12.dp)) {
                item { GlassChip("All", country == "All", { country = "All" }, Icons.Filled.Public) }
                items(db.countries) { c -> GlassChip("${flagOf(c)} $c", country == c, { country = c }) }
            }
        }
        items(brands.chunked(3)) { row ->
            Row(Modifier.fillMaxWidth().padding(bottom = 10.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                row.forEach { b ->
                    Column(
                        Modifier.weight(1f).glass().clickable { onBrand(b.id) }.padding(vertical = 16.dp, horizontal = 6.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                    ) {
                        Monogram(b.name)
                        Spacer(Modifier.height(8.dp))
                        Text(
                            b.name, style = MaterialTheme.typography.titleSmall, maxLines = 1,
                            overflow = TextOverflow.Ellipsis, textAlign = TextAlign.Center,
                        )
                        Text(
                            "${flagOf(b.country)} ${b.country}", style = MaterialTheme.typography.labelMedium, color = TextMid,
                            maxLines = 1, overflow = TextOverflow.Ellipsis,
                        )
                        Text("${counts[b.id] ?: 0} models", style = MaterialTheme.typography.labelSmall, color = TextLow)
                    }
                }
                repeat(3 - row.size) { Spacer(Modifier.weight(1f).size(1.dp)) }
            }
        }
    }
}
