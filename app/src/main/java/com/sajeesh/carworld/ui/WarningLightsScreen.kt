package com.sajeesh.carworld.ui

import androidx.compose.foundation.background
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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Visibility
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.sajeesh.carworld.data.CarDb

private fun lightColor(c: String): Color = when (c) {
    "red" -> Color(0xFFFF5252)
    "amber" -> Color(0xFFFFC107)
    "green" -> Color(0xFF69F0AE)
    else -> Color(0xFF64B5F6)
}

@Composable
fun WarningLightsScreen(db: CarDb, bottomPadding: PaddingValues, onBack: (() -> Unit)? = null) {
    var filter by rememberSaveable { mutableStateOf("all") }
    val list = db.warningLights.filter { filter == "all" || it.color == filter }
    LazyColumn(
        Modifier.fillMaxSize(),
        contentPadding = PaddingValues(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp),
    ) {
        item {
            if (onBack != null) ScreenHeader("Dashboard warning lights", "What each light means and what to do", onBack)
            else Column(Modifier.statusBarsPadding().padding(top = 14.dp, bottom = 8.dp, start = 4.dp)) {
                Text("Warning Lights", style = MaterialTheme.typography.headlineMedium)
                Text("What each light means and what to do", style = MaterialTheme.typography.bodyMedium, color = TextMid)
            }
        }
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
