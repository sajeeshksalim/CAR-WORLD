package com.sajeesh.carworld.data

import org.json.JSONArray
import org.json.JSONObject

data class Brand(
    val id: String,
    val name: String,
    val fullName: String,
    val country: String,
    val issues: List<String>,
) {
    /** e.g. "BMW (Germany)" */
    val nameWithCountry: String get() = if (country.isBlank()) name else "$name ($country)"
}

data class Car(
    val id: String,
    val brandId: String,
    val name: String,
    val body: String,
    val year: Int,
    val priceMin: Int,
    val priceMax: Int,
    val estimated: Boolean,
    val soldInKsa: Boolean,
    val fuel: String,
    val engine: String,
    val liters: Double,
    val hp: Int,
    val torque: Int,
    val transmission: String,
    val drive: String,
    val seats: Int,
    val economy: String,
    val accel: Double,
    val reliability: Int,
    val problems: List<String>,
    val pros: List<String>,
    val cons: List<String>,
    val used: Boolean = false,
    val years: String = "",
    val faults: List<Fault> = emptyList(),
    val trims: List<Trim> = emptyList(),
)

data class Trim(val name: String, val price: Int, val note: String)

/** A warning sign the driver notices, why it happens, and what to do. */
data class Fault(val sign: String, val cause: String, val action: String, val red: Boolean)

/** Dashboard warning light for the general guide. */
data class WarningLight(
    val name: String, val color: String, val looks: String,
    val meaning: String, val cause: String, val action: String, val brands: String = "",
)

data class CarDb(
    val version: Int,
    val updated: String,
    val brands: List<Brand>,
    val cars: List<Car>,
    val warningLights: List<WarningLight> = emptyList(),
) {
    val brandMap: Map<String, Brand> = brands.associateBy { it.id }
    val carMap: Map<String, Car> = cars.associateBy { it.id }
    val countries: List<String> = brands.map { it.country }.distinct().sorted()

    fun brandOf(car: Car): Brand? = brandMap[car.brandId]
    fun carsOf(brandId: String): List<Car> = cars.filter { it.brandId == brandId }
    fun fullName(car: Car): String = "${brandMap[car.brandId]?.name ?: ""} ${car.name}".trim()

    companion object {
        val EMPTY = CarDb(0, "", emptyList(), emptyList(), emptyList())

        fun parse(text: String): CarDb {
            val root = JSONObject(text)
            val brands = root.getJSONArray("brands").objects().map { b ->
                Brand(
                    id = b.getString("id"),
                    name = b.getString("name"),
                    fullName = b.optString("full", ""),
                    country = b.optString("country", ""),
                    issues = b.optJSONArray("issues").strings(),
                )
            }
            val cars = root.getJSONArray("cars").objects().map { c ->
                val price = c.optJSONArray("price")
                Car(
                    id = c.getString("id"),
                    brandId = c.getString("brand"),
                    name = c.getString("name"),
                    body = c.optString("body", "Other"),
                    year = c.optInt("year", 0),
                    priceMin = price?.optInt(0, 0) ?: 0,
                    priceMax = price?.optInt(1, 0) ?: 0,
                    estimated = c.optBoolean("est", false),
                    soldInKsa = c.optBoolean("ksa", true),
                    fuel = c.optString("fuel", ""),
                    engine = c.optString("engine", ""),
                    liters = c.optDouble("liters", 0.0),
                    hp = c.optInt("hp", 0),
                    torque = c.optInt("torque", 0),
                    transmission = c.optString("trans", ""),
                    drive = c.optString("drive", ""),
                    seats = c.optInt("seats", 0),
                    economy = c.optString("economy", ""),
                    accel = c.optDouble("accel", 0.0),
                    reliability = c.optInt("rel", 0),
                    problems = c.optJSONArray("problems").strings(),
                    pros = c.optJSONArray("pros").strings(),
                    cons = c.optJSONArray("cons").strings(),
                    used = c.optBoolean("used", false),
                    years = c.optString("years", ""),
                    faults = (c.optJSONArray("faults")?.objects() ?: emptyList()).map { f ->
                        Fault(f.optString("sign"), f.optString("cause"), f.optString("action"), f.optString("sev") == "red")
                    },
                    trims = (c.optJSONArray("trims")?.objects() ?: emptyList()).map { t ->
                        Trim(t.optString("name"), t.optInt("price", 0), t.optString("note"))
                    },
                )
            }
            val lights = (root.optJSONArray("warningLights")?.objects() ?: emptyList()).map { w ->
                WarningLight(
                    w.optString("name"), w.optString("color"), w.optString("looks"),
                    w.optString("meaning"), w.optString("cause"), w.optString("action"), w.optString("brands"),
                )
            }
            return CarDb(root.optInt("version", 0), root.optString("updated", ""), brands, cars, lights)
        }
    }
}

private fun JSONArray.objects(): List<JSONObject> = (0 until length()).map { getJSONObject(it) }
private fun JSONArray?.strings(): List<String> =
    if (this == null) emptyList() else (0 until length()).map { getString(it) }

val BODY_TYPES = listOf("Sedan", "SUV", "Pickup", "Hatchback", "Coupe", "Convertible", "Van/MPV", "Wagon")
val FUEL_TYPES = listOf("Petrol", "Diesel", "Hybrid", "Plug-in Hybrid", "Electric")

private val FLAGS = mapOf(
    "Japan" to "🇯🇵", "South Korea" to "🇰🇷", "USA" to "🇺🇸", "Germany" to "🇩🇪", "UK" to "🇬🇧",
    "Italy" to "🇮🇹", "France" to "🇫🇷", "Sweden" to "🇸🇪", "China" to "🇨🇳", "India" to "🇮🇳",
    "Czech Republic" to "🇨🇿", "Saudi Arabia" to "🇸🇦",
)

fun flagOf(country: String): String = FLAGS[country] ?: "🌍"
