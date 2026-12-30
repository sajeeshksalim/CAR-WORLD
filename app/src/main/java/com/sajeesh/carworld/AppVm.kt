package com.sajeesh.carworld

import android.app.Application
import android.content.Context
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.sajeesh.carworld.data.Car
import com.sajeesh.carworld.data.CarDb
import com.sajeesh.carworld.data.CarRepository
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

enum class SortBy(val label: String) { NAME("Name"), PRICE_LOW("Price ↑"), PRICE_HIGH("Price ↓"), POWER("Power") }

/** Price steps in SAR used by the price range slider. Last step means "no limit". */
val PRICE_STEPS = listOf(0, 50_000, 75_000, 100_000, 150_000, 200_000, 300_000, 500_000, 1_000_000, Int.MAX_VALUE)

class FilterState {
    var query by mutableStateOf("")
    val bodies = mutableStateListOf<String>()
    val fuels = mutableStateListOf<String>()
    val origins = mutableStateListOf<String>()
    var priceFrom by mutableStateOf(0)
    var priceTo by mutableStateOf(PRICE_STEPS.lastIndex)
    var minSeats by mutableStateOf(0)
    var engine by mutableStateOf("Any")
    var ksaOnly by mutableStateOf(false)
    var status by mutableStateOf("All")
    var sort by mutableStateOf(SortBy.NAME)

    fun activeCount(): Int =
        bodies.size + fuels.size + origins.size +
            (if (priceFrom > 0 || priceTo < PRICE_STEPS.lastIndex) 1 else 0) +
            (if (minSeats > 0) 1 else 0) + (if (engine != "Any") 1 else 0) + (if (ksaOnly) 1 else 0) +
            (if (status != "All") 1 else 0)

    fun reset() {
        bodies.clear(); fuels.clear(); origins.clear()
        priceFrom = 0; priceTo = PRICE_STEPS.lastIndex
        minSeats = 0; engine = "Any"; ksaOnly = false; status = "All"; sort = SortBy.NAME
    }
}

const val MAX_COMPARE = 3

val STATUS_OPTIONS = listOf("All", "New", "Discontinued")

val ENGINE_BANDS = listOf("Any", "Up to 1.6L", "1.7–2.5L", "2.6–3.5L", "Above 3.5L", "Electric")

fun CarDb.apply(f: FilterState): List<Car> {
    val q = f.query.trim().lowercase()
    val words = q.split(" ").filter { it.isNotBlank() }
    val lo = PRICE_STEPS[f.priceFrom]
    val hi = PRICE_STEPS[f.priceTo]
    return cars.filter { c ->
        val brand = brandMap[c.brandId]
        val hay = "${brand?.name} ${c.name} ${c.years} ${if (c.used) "used discontinued old" else "new"} ${c.body} ${c.fuel} ${brand?.country} ${brand?.fullName} ${c.engine} ${c.drive} ${c.trims.joinToString(" ") { it.name }}".lowercase()
        val hayCompact = hay.replace(" ", "").replace("-", "")
        (words.isEmpty() || words.all { hay.contains(it) || hayCompact.contains(it.replace("-", "")) }) &&
            (f.bodies.isEmpty() || c.body in f.bodies) &&
            (f.fuels.isEmpty() || c.fuel in f.fuels) &&
            (f.origins.isEmpty() || (brand != null && brand.country in f.origins)) &&
            (c.priceMax >= lo && c.priceMin <= hi) &&
            (c.seats >= f.minSeats) &&
            (!f.ksaOnly || c.soldInKsa) &&
            (f.status == "All" || (f.status == "New" && !c.used) || (f.status == "Discontinued" && c.used)) &&
            when (f.engine) {
                "Up to 1.6L" -> c.liters in 0.1..1.6
                "1.7–2.5L" -> c.liters in 1.61..2.5
                "2.6–3.5L" -> c.liters in 2.51..3.5
                "Above 3.5L" -> c.liters > 3.5
                "Electric" -> c.fuel == "Electric"
                else -> true
            }
    }.let { list ->
        when (f.sort) {
            SortBy.NAME -> list.sortedBy { fullName(it) }
            SortBy.PRICE_LOW -> list.sortedBy { it.priceMin }
            SortBy.PRICE_HIGH -> list.sortedByDescending { it.priceMin }
            SortBy.POWER -> list.sortedByDescending { it.hp }
        }
    }
}

class AppVm(app: Application) : AndroidViewModel(app) {
    private val prefs = app.getSharedPreferences("carworld", Context.MODE_PRIVATE)

    var db by mutableStateOf(CarDb.EMPTY); private set
    var loading by mutableStateOf(true); private set
    var refreshing by mutableStateOf(false); private set
    var status by mutableStateOf<String?>(null)
    var appearance by mutableStateOf(prefs.getString("appearance", "system") ?: "system"); private set
    var autoUpdate by mutableStateOf(prefs.getBoolean("autoUpdate", true)); private set
    var lastCheck by mutableStateOf(prefs.getLong("lastCheck", 0L)); private set

    val filters = FilterState()

    /** Cars picked for side-by-side comparison (max 3), remembered between app launches. */
    val compare = mutableStateListOf<String>().apply {
        addAll((prefs.getString("compare", "") ?: "").split(",").filter { it.isNotBlank() }.take(MAX_COMPARE))
    }

    fun toggleCompare(id: String): Boolean {
        if (id in compare) compare.remove(id)
        else if (compare.size < MAX_COMPARE) compare.add(id)
        else return false
        prefs.edit().putString("compare", compare.joinToString(",")).apply()
        return true
    }

    fun clearCompare() {
        compare.clear()
        prefs.edit().putString("compare", "").apply()
    }

    init {
        viewModelScope.launch {
            db = withContext(Dispatchers.IO) { CarRepository.load(getApplication()) }
            loading = false
            val day = 24 * 60 * 60 * 1000L
            if (autoUpdate && System.currentTimeMillis() - lastCheck > day) refresh(silent = true)
        }
    }

    fun refresh(silent: Boolean = false) {
        if (refreshing) return
        refreshing = true
        if (!silent) status = "Checking for updates…"
        viewModelScope.launch {
            val result = withContext(Dispatchers.IO) { CarRepository.refresh(getApplication(), db) }
            refreshing = false
            lastCheck = System.currentTimeMillis()
            prefs.edit().putLong("lastCheck", lastCheck).apply()
            when (result) {
                is CarRepository.RefreshResult.Updated -> {
                    db = result.db
                    status = "Updated: ${result.db.cars.size} cars, data of ${result.db.updated}"
                }
                CarRepository.RefreshResult.UpToDate -> if (!silent) status = "You already have the latest data"
                is CarRepository.RefreshResult.Failed -> if (!silent) status = "Could not update: ${result.reason}"
            }
        }
    }

    fun chooseAppearance(mode: String) {
        appearance = mode
        prefs.edit().putString("appearance", mode).apply()
    }

    fun toggleAutoUpdate(on: Boolean) {
        autoUpdate = on
        prefs.edit().putBoolean("autoUpdate", on).apply()
    }
}
