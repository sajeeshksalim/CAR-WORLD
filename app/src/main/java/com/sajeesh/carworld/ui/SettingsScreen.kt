package com.sajeesh.carworld.ui

import androidx.compose.foundation.Image
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.AppVm
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

@Composable
fun SettingsScreen(vm: AppVm, bottomPadding: PaddingValues) {
    val accent = LocalAccent.current
    val db = vm.db
    val context = LocalContext.current
    val versionName = runCatching { context.packageManager.getPackageInfo(context.packageName, 0).versionName }.getOrNull() ?: ""
    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState())
            .padding(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp)
    ) {
        Column(Modifier.statusBarsPadding().padding(top = 14.dp, bottom = 4.dp, start = 4.dp)) {
            Text("Settings", style = MaterialTheme.typography.headlineMedium)
        }

        SectionTitle("Wallpaper & theme")
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            WALLPAPERS.forEach { wp ->
                val selected = wp.id == vm.wallpaperId
                Column(Modifier.weight(1f).clickable { vm.chooseWallpaper(wp.id) }, horizontalAlignment = Alignment.CenterHorizontally) {
                    Image(
                        painterResource(wp.res), wp.name,
                        contentScale = ContentScale.Crop,
                        modifier = Modifier.fillMaxWidth().aspectRatio(0.5f).clip(RoundedCornerShape(16.dp))
                            .border(if (selected) 3.dp else 1.dp, if (selected) wp.accent else Color.White.copy(alpha = 0.4f), RoundedCornerShape(16.dp)),
                    )
                    Text(
                        wp.name, style = MaterialTheme.typography.labelMedium, textAlign = TextAlign.Center,
                        color = if (selected) wp.accent else TextMid, modifier = Modifier.padding(top = 6.dp),
                    )
                }
            }
        }

        SectionTitle("Car data")
        GlassCard(Modifier.fillMaxWidth()) {
            KeyValue("Data version", "v${db.version}")
            KeyValue("Data date", db.updated.ifBlank { "—" })
            KeyValue("Brands / models", "${db.brands.size} / ${db.cars.size}")
            val last = if (vm.lastCheck > 0) SimpleDateFormat("dd MMM yyyy, HH:mm", Locale.US).format(Date(vm.lastCheck)) else "Never"
            KeyValue("Last checked", last)
            Spacer(Modifier.height(10.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("Auto-update daily", style = MaterialTheme.typography.titleSmall)
                    Text("Downloads new prices when online", style = MaterialTheme.typography.bodySmall, color = TextMid)
                }
                Switch(
                    checked = vm.autoUpdate, onCheckedChange = { vm.toggleAutoUpdate(it) },
                    colors = SwitchDefaults.colors(checkedTrackColor = accent, checkedThumbColor = Color(0xFF15151F)),
                )
            }
            Spacer(Modifier.height(12.dp))
            if (vm.refreshing) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    CircularProgressIndicator(color = accent, strokeWidth = 3.dp, modifier = Modifier.padding(end = 12.dp).size(24.dp))
                    Text("Checking…", style = MaterialTheme.typography.bodyMedium)
                }
            } else {
                ActionButton("Update car data now", Icons.Filled.Refresh, Modifier.fillMaxWidth()) { vm.refresh() }
            }
            vm.status?.let {
                Text(it, style = MaterialTheme.typography.bodyMedium, color = TextMid, modifier = Modifier.padding(top = 10.dp))
            }
        }

        SectionTitle("About")
        GlassCard(Modifier.fillMaxWidth()) {
            Text("CAR WORLD", style = MaterialTheme.typography.titleLarge)
            Text("by Sajeesh Khan · version $versionName", style = MaterialTheme.typography.bodyMedium, color = TextMid)
            Spacer(Modifier.height(10.dp))
            Text(
                "Prices are approximate starting-to-top-trim prices in Saudi Riyal (SAR) including VAT. " +
                    "Cars not sold in Saudi Arabia show an estimate converted from their home-market price. " +
                    "Problems listed are commonly reported issues and recalls, not a guarantee for any single car. " +
                    "Always confirm price, warranty and recall status with the dealer.",
                style = MaterialTheme.typography.bodySmall, color = TextMid,
            )
        }
    }
}
