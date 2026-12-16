package com.sajeesh.carworld.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import kotlin.math.abs
import kotlin.math.pow
import kotlin.math.roundToInt

private fun d(s: String): Double = s.replace(",", "").trim().toDoubleOrNull() ?: 0.0

/** Monthly payment on a reducing balance with a balloon at the end. */
private fun reducingPayment(financed: Double, annualRate: Double, months: Int, balloon: Double): Double {
    val r = annualRate / 100 / 12
    if (r == 0.0) return (financed - balloon) / months
    val pvBalloon = balloon / (1 + r).pow(months)
    return (financed - pvBalloon) * r / (1 - (1 + r).pow(-months))
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun EmiScreen(initialPrice: Int, bottomPadding: PaddingValues) {
    var price by rememberSaveable(initialPrice) { mutableStateOf(if (initialPrice > 0) initialPrice.toString() else "150000") }
    var down by rememberSaveable { mutableStateOf("15000") }
    var rate by rememberSaveable { mutableStateOf("5.25") }
    var months by rememberSaveable { mutableStateOf("60") }
    var balloon by rememberSaveable { mutableStateOf("0") }
    var insurance by rememberSaveable { mutableStateOf("0") }
    var flat by rememberSaveable { mutableStateOf(true) }
    val accent = LocalAccent.current

    val p = d(price); val dp0 = d(down); val n = d(months).roundToInt().coerceAtLeast(1)
    val rt = d(rate); val bl = d(balloon); val ins = d(insurance)
    val financed = (p - dp0).coerceAtLeast(0.0)

    val monthlyFinance: Double
    val totalProfit: Double
    if (flat) {
        totalProfit = financed * rt / 100 * n / 12.0
        monthlyFinance = (financed + totalProfit - bl) / n
    } else {
        monthlyFinance = reducingPayment(financed, rt, n, bl)
        totalProfit = monthlyFinance * n + bl - financed
    }
    val monthly = monthlyFinance + ins / 12.0
    val totalCost = dp0 + monthly * n + bl

    // Equivalent reducing-balance APR for a flat quote (what the flat rate really costs)
    var apr = rt
    if (flat && financed > 0 && monthlyFinance > 0) {
        var lo = 0.0; var hi = 60.0
        repeat(80) {
            val mid = (lo + hi) / 2
            if (reducingPayment(financed, mid, n, bl) > monthlyFinance) hi = mid else lo = mid
        }
        apr = (lo + hi) / 2
    }

    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState())
            .padding(start = 16.dp, end = 16.dp, bottom = bottomPadding.calculateBottomPadding() + 16.dp)
    ) {
        Column(Modifier.statusBarsPadding().padding(top = 14.dp, bottom = 12.dp, start = 4.dp)) {
            Text("EMI / Lease Calculator", style = MaterialTheme.typography.headlineMedium)
            Text("Car finance and Islamic lease (Ijara / Murabaha)", style = MaterialTheme.typography.bodyMedium, color = TextMid)
        }

        GlassCard(Modifier.fillMaxWidth(), strong = true) {
            Text("Monthly payment", style = MaterialTheme.typography.labelLarge, color = TextMid)
            Text(if (monthly.isFinite() && monthly > 0) sar(monthly.roundToInt()) else "—", style = MaterialTheme.typography.displaySmall, color = accent)
            if (ins > 0) Text("includes ${sar((ins / 12).roundToInt())}/month insurance", style = MaterialTheme.typography.bodySmall, color = TextMid)
            Spacer(Modifier.height(10.dp))
            KeyValue("Amount financed", sar(financed.roundToInt()))
            KeyValue("Total profit / interest", sar(totalProfit.coerceAtLeast(0.0).roundToInt()))
            KeyValue("Payments (${n} × monthly)", sar((monthly * n).roundToInt()))
            if (bl > 0) KeyValue("Balloon at the end", sar(bl.roundToInt()))
            KeyValue("Total you pay (incl. down)", sar(totalCost.roundToInt()))
            if (flat && abs(apr - rt) > 0.01) KeyValue("Real yearly rate (APR)", String.format(java.util.Locale.US, "≈ %.2f%%", apr))
        }

        Text("Rate type", style = MaterialTheme.typography.titleSmall, color = accent, modifier = Modifier.padding(top = 16.dp, bottom = 8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            GlassChip("Flat rate (Saudi banks)", flat, { flat = true })
            GlassChip("Reducing balance", !flat, { flat = false })
        }

        Spacer(Modifier.height(8.dp))
        NumField("Car price (SAR)", price) { price = it }
        NumField("Down payment (SAR)", down) { down = it }
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf(0, 10, 15, 20, 30).forEach { pc -> GlassChip("$pc%", false, { down = (p * pc / 100).roundToInt().toString() }) }
        }
        NumField("Profit rate % per year", rate) { rate = it }
        NumField("Term (months)", months) { months = it }
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf(24, 36, 48, 60, 72).forEach { m -> GlassChip("$m", n == m, { months = m.toString() }) }
        }
        NumField("Balloon / final payment (SAR)", balloon) { balloon = it }
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            listOf(0, 20, 30, 35, 45).forEach { pc -> GlassChip("$pc%", false, { balloon = (p * pc / 100).roundToInt().toString() }) }
        }
        NumField("Insurance per year (SAR, optional)", insurance) { insurance = it }

        Text(
            "Flat rate: profit = amount financed × rate × years, spread over the months (how most Saudi banks quote car finance). " +
                "The bank's final quote can differ because of admin fees, insurance and VAT.",
            style = MaterialTheme.typography.bodySmall, color = TextLow, modifier = Modifier.padding(top = 16.dp),
        )
    }
}

@Composable
private fun NumField(label: String, value: String, onChange: (String) -> Unit) {
    val accent = LocalAccent.current
    TextField(
        value = value,
        onValueChange = { v -> onChange(v.filter { it.isDigit() || it == '.' }) },
        label = { Text(label) },
        singleLine = true,
        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
        textStyle = MaterialTheme.typography.titleMedium,
        shape = RoundedCornerShape(16.dp),
        modifier = Modifier.fillMaxWidth().padding(top = 12.dp, bottom = 4.dp).glass(RoundedCornerShape(16.dp)),
        colors = TextFieldDefaults.colors(
            focusedContainerColor = Color.Transparent, unfocusedContainerColor = Color.Transparent,
            focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent,
            focusedLabelColor = accent, unfocusedLabelColor = TextMid,
            focusedTextColor = TextHigh, unfocusedTextColor = TextHigh, cursorColor = accent,
        ),
    )
}
