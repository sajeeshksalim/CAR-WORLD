package com.sajeesh.carworld.data

import android.content.Context
import java.io.File
import java.net.HttpURLConnection
import java.net.URL

object CarRepository {
    const val DATA_URL = "https://raw.githubusercontent.com/sajeeshksalim/car-world/main/data/cars.json"
    private const val LOCAL_FILE = "cars_downloaded.json"

    /** Loads whichever catalogue is newer: the one built into the APK or the last downloaded one. */
    fun load(context: Context): CarDb {
        val builtIn = runCatching {
            CarDb.parse(context.assets.open("cars.json").bufferedReader().use { it.readText() })
        }.getOrDefault(CarDb.EMPTY)
        val file = File(context.filesDir, LOCAL_FILE)
        val downloaded = if (file.exists()) runCatching { CarDb.parse(file.readText()) }.getOrNull() else null
        return if (downloaded != null && downloaded.version > builtIn.version && downloaded.cars.isNotEmpty()) downloaded else builtIn
    }

    sealed class RefreshResult {
        data class Updated(val db: CarDb) : RefreshResult()
        data object UpToDate : RefreshResult()
        data class Failed(val reason: String) : RefreshResult()
    }

    /** Blocking — call from a background dispatcher. */
    fun refresh(context: Context, current: CarDb): RefreshResult {
        return try {
            val conn = URL(DATA_URL + "?t=" + System.currentTimeMillis()).openConnection() as HttpURLConnection
            conn.connectTimeout = 12_000
            conn.readTimeout = 20_000
            conn.setRequestProperty("Cache-Control", "no-cache")
            val code = conn.responseCode
            if (code != 200) return RefreshResult.Failed("Server returned $code")
            val text = conn.inputStream.bufferedReader().use { it.readText() }
            conn.disconnect()
            val db = CarDb.parse(text)
            if (db.cars.isEmpty()) return RefreshResult.Failed("Downloaded data was empty")
            if (db.version <= current.version) return RefreshResult.UpToDate
            File(context.filesDir, LOCAL_FILE).writeText(text)
            RefreshResult.Updated(db)
        } catch (e: Exception) {
            RefreshResult.Failed(e.message ?: "No internet connection")
        }
    }
}
