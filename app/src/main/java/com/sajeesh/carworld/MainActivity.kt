package com.sajeesh.carworld

import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material.icons.filled.CompareArrows
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.NavHostController
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navArgument
import com.sajeesh.carworld.ui.BodyScreen
import com.sajeesh.carworld.ui.BrandScreen
import com.sajeesh.carworld.ui.CompareScreen
import com.sajeesh.carworld.ui.CarWorldTheme
import com.sajeesh.carworld.ui.CompareCtl
import com.sajeesh.carworld.ui.LocalCompare
import com.sajeesh.carworld.ui.DetailScreen
import com.sajeesh.carworld.ui.EmiScreen
import com.sajeesh.carworld.ui.HomeScreen
import com.sajeesh.carworld.ui.LocalAccent
import com.sajeesh.carworld.ui.SearchScreen
import com.sajeesh.carworld.ui.SettingsScreen
import com.sajeesh.carworld.ui.TextMid
import com.sajeesh.carworld.ui.WarningLightsScreen
import com.sajeesh.carworld.ui.glass
import com.sajeesh.carworld.ui.wallpaperById

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        setContent {
            val vm: AppVm = viewModel()
            CarWorldTheme(wallpaperById(vm.wallpaperId)) { App(vm) }
        }
    }
}

private data class Tab(val route: String, val label: String, val icon: ImageVector)

private val TABS = listOf(
    Tab("home", "Home", Icons.Filled.Home),
    Tab("search", "Search", Icons.Filled.Search),
    Tab("compare", "Compare", Icons.Filled.CompareArrows),
    Tab("lights", "Warnings", Icons.Filled.Warning),
    Tab("emi?price=0", "EMI", Icons.Filled.Calculate),
)

@Composable
private fun App(vm: AppVm) {
    if (vm.loading) {
        Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
            CircularProgressIndicator(color = LocalAccent.current)
        }
        return
    }
    val nav = rememberNavController()
    val entry by nav.currentBackStackEntryAsState()
    val route = entry?.destination?.route ?: "home"
    val topLevel = route == "home" || route == "search" || route.startsWith("emi") || route == "compare" || route == "lights"
    val bottomPad = PaddingValues(bottom = 96.dp)
    val db = vm.db

    val compareCtl = CompareCtl(vm.compare.toList()) { vm.toggleCompare(it) }
    CompositionLocalProvider(LocalCompare provides compareCtl) {
    Box(Modifier.fillMaxSize()) {
        NavHost(
            nav, startDestination = "home",
            enterTransition = { fadeIn() }, exitTransition = { fadeOut() },
            popEnterTransition = { fadeIn() }, popExitTransition = { fadeOut() },
        ) {
            composable("home") {
                HomeScreen(
                    db, bottomPad,
                    onSearch = { nav.navigateTab("search") },
                    onBody = { nav.navigate("body/" + Uri.encode(it)) },
                    onBrand = { nav.navigate("brand/$it") },
                    onSettings = { nav.navigate("settings") { launchSingleTop = true } },
                )
            }
            composable("search") { SearchScreen(db, vm.filters, bottomPad) { nav.navigate("car/$it") } }
            composable(
                "emi?price={price}",
                arguments = listOf(navArgument("price") { type = NavType.IntType; defaultValue = 0 }),
            ) { e -> EmiScreen(e.arguments?.getInt("price") ?: 0, bottomPad) }
            composable("settings") {
                Column(Modifier.fillMaxSize()) {
                    com.sajeesh.carworld.ui.ScreenHeader("Settings", null) { nav.popBackStack() }
                    SettingsScreen(vm, PaddingValues(bottom = 24.dp))
                }
            }
            composable("lights") { WarningLightsScreen(db, bottomPad, onCar = { nav.navigate("car/$it") }) }
            composable("compare") { CompareScreen(vm, bottomPad) { nav.navigate("car/$it") } }
            composable("brand/{id}") { e ->
                BrandScreen(db, e.arguments?.getString("id") ?: "", onBack = { nav.popBackStack() }) { nav.navigate("car/$it") }
            }
            composable("body/{name}") { e ->
                BodyScreen(db, e.arguments?.getString("name") ?: "", onBack = { nav.popBackStack() }) { nav.navigate("car/$it") }
            }
            composable("car/{id}") { e ->
                DetailScreen(
                    db, e.arguments?.getString("id") ?: "",
                    onBack = { nav.popBackStack() },
                    onEmi = { price -> nav.navigate("emi?price=$price") },
                    onBrand = { nav.navigate("brand/$it") },
                    onLights = { nav.navigateTab("lights") },
                    inCompare = (e.arguments?.getString("id") ?: "") in vm.compare,
                    onToggleCompare = { vm.toggleCompare(e.arguments?.getString("id") ?: "") },
                    onOpenCompare = { nav.navigateTab("compare") },
                )
            }
        }
        if (vm.compare.isNotEmpty() && !topLevel) {
            ComparePill(
                vm.compare.size,
                Modifier.align(Alignment.BottomCenter).navigationBarsPadding()
                    .padding(bottom = 16.dp),
            ) { nav.navigateTab("compare") }
        }
        if (topLevel) {
            GlassBottomBar(route, Modifier.align(Alignment.BottomCenter)) { nav.navigateTab(it) }
        }
    }
    }
}

private fun NavHostController.navigateTab(route: String) {
    navigate(route) {
        popUpTo(graph.findStartDestination().id) { saveState = true }
        launchSingleTop = true
        restoreState = true
    }
}

@Composable
private fun ComparePill(count: Int, modifier: Modifier, onClick: () -> Unit) {
    val accent = LocalAccent.current
    Row(
        modifier.clip(RoundedCornerShape(50)).background(accent).clickable(onClick = onClick)
            .padding(horizontal = 20.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(Icons.Filled.CompareArrows, null, tint = Color(0xFF15151F))
        Spacer(Modifier.width(8.dp))
        Text("Compare $count ${if (count == 1) "car" else "cars"}", style = MaterialTheme.typography.labelLarge, color = Color(0xFF15151F))
    }
}

@Composable
private fun GlassBottomBar(current: String, modifier: Modifier, onTab: (String) -> Unit) {
    val accent = LocalAccent.current
    Row(
        modifier.navigationBarsPadding().padding(horizontal = 16.dp, vertical = 10.dp).fillMaxWidth()
            .glass(RoundedCornerShape(30.dp), strong = true).padding(6.dp),
    ) {
        TABS.forEach { tab ->
            val selected = current.substringBefore("?") == tab.route.substringBefore("?")
            Column(
                Modifier.weight(1f).clip(RoundedCornerShape(24.dp))
                    .then(if (selected) Modifier.background(accent.copy(alpha = 0.22f)) else Modifier)
                    .clickable { onTab(tab.route) }
                    .padding(vertical = 8.dp, horizontal = 2.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Icon(tab.icon, tab.label, tint = if (selected) accent else TextMid)
                Text(tab.label, style = MaterialTheme.typography.labelSmall, maxLines = 1, color = if (selected) accent else TextMid)
            }
        }
    }
}
