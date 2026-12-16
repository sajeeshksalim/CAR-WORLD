package com.sajeesh.carworld.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Warning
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
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.SortBy
import com.sajeesh.carworld.data.BODY_TYPES
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.flagOf

@Composable
fun BrandScreen(db: CarDb, brandId: String, onBack: () -> Unit, onCar: (String) -> Unit) {
    val brand = db.brandMap[brandId] ?: return
    val cars = db.carsOf(brandId)
    val grouped = cars.filter { !it.used }.groupBy { it.body }.toList()
        .sortedBy { (body, _) -> BODY_TYPES.indexOf(body).let { if (it < 0) 99 else it } } +
        listOfNotNull(cars.filter { it.used }.takeIf { it.isNotEmpty() }?.let { "Discontinued — used market" to it })

    Column(Modifier.fillMaxSize()) {
        ScreenHeader(brand.nameWithCountry, "${cars.size} models", onBack)
        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = 90.dp),
        ) {
            item {
                GlassCard(Modifier.fillMaxWidth(), strong = true) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Monogram(brand.name, 60)
                        Spacer(Modifier.width(14.dp))
                        Column {
                            Text(brand.nameWithCountry, style = MaterialTheme.typography.headlineSmall)
                            Text("Origin: ${flagOf(brand.country)} ${brand.country}", style = MaterialTheme.typography.bodyMedium, color = TextMid)
                        }
                    }
                    if (brand.fullName.isNotBlank()) {
                        Text(
                            brand.fullName, style = MaterialTheme.typography.bodyLarge,
                            modifier = Modifier.padding(top = 12.dp),
                        )
                    }
                    if (brand.issues.isNotEmpty()) {
                        Text(
                            "Brand-wide things to know", style = MaterialTheme.typography.titleMedium, color = Warn,
                            modifier = Modifier.padding(top = 14.dp, bottom = 4.dp),
                        )
                        brand.issues.forEach { BulletLine(it, Warn) }
                    }
                }
            }
            grouped.forEach { (body, list) ->
                item { SectionTitle("$body (${list.size})") }
                items(list.sortedBy { it.priceMin }, key = { it.id }) { car ->
                    CarRow(db, car, showBrand = false) { onCar(car.id) }
                }
            }
            item { Spacer(Modifier.navigationBarsPadding()) }
        }
    }
}

@Composable
fun BodyScreen(db: CarDb, body: String, onBack: () -> Unit, onCar: (String) -> Unit) {
    var sort by rememberSaveable { mutableStateOf(SortBy.PRICE_LOW) }
    var ksaOnly by rememberSaveable { mutableStateOf(false) }
    val list = db.cars.filter { it.body == body && (!ksaOnly || it.soldInKsa) }.let { l ->
        when (sort) {
            SortBy.NAME -> l.sortedBy { db.fullName(it) }
            SortBy.PRICE_LOW -> l.sortedBy { it.priceMin }
            SortBy.PRICE_HIGH -> l.sortedByDescending { it.priceMin }
            SortBy.POWER -> l.sortedByDescending { it.hp }
        }
    }
    Column(Modifier.fillMaxSize()) {
        ScreenHeader(body, "${list.size} models", onBack)
        LazyRow(
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            contentPadding = PaddingValues(horizontal = 16.dp),
            modifier = Modifier.padding(bottom = 8.dp),
        ) {
            item { GlassChip("Sold in KSA", ksaOnly, { ksaOnly = !ksaOnly }) }
            items(SortBy.entries.toList()) { s -> GlassChip(s.label, sort == s, { sort = s }) }
        }
        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = 90.dp),
        ) {
            items(list, key = { it.id }) { car -> CarRow(db, car) { onCar(car.id) } }
            item { Spacer(Modifier.navigationBarsPadding()) }
        }
    }
}

@Composable
fun BulletLine(text: String, color: androidx.compose.ui.graphics.Color, icon: androidx.compose.ui.graphics.vector.ImageVector = Icons.Filled.Warning) {
    Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.Top) {
        Icon(icon, null, tint = color, modifier = Modifier.padding(top = 2.dp).size(18.dp))
        Spacer(Modifier.width(10.dp))
        Text(text, style = MaterialTheme.typography.bodyMedium, color = TextHigh)
    }
}
