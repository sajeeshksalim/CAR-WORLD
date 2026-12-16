"""Warning signs (what you notice -> cause -> action) for every car, plus the dashboard
warning-light guide. Model-specific entries come first, then entries derived from the
car's gearbox, engine, fuel type and brand, then general ones so every car has at least 3."""
from common import F

V35A = F("Engine knocking, rough running, loss of power or stalling (V35A twin-turbo V6)",
         "Machining debris left in some V35A engines — Toyota/Lexus 2024 recall (Tundra, LX600; check related models)",
         "Check VIN with Toyota/Lexus dealer; stop driving if knocking — dealer inspects or replaces engine under recall", "red")
ICCU = F("'Check electric vehicle system' warning, 12V battery dies, car loses drive power",
         "Integrated Charging Control Unit (ICCU) failure — Hyundai/Kia E-GMP recall",
         "Pull over safely; check VIN for ICCU recall/software update; tow to dealer if it won't drive", "red")
WOBBLE = F("Violent steering-wheel shake after a bump at 60–100 km/h ('death wobble')",
           "Worn track bar, tie-rod ends, ball joints or steering damper on the solid front axle",
           "Slow down firmly until it stops; inspect and tighten/replace track bar and steering parts; check alignment", "red")

MODEL = {
    "toyota-land-cruiser-300": [V35A], "lexus-lx-600": [V35A], "toyota-tundra": [V35A], "lexus-gx": [V35A],
    "hyundai-ioniq-5": [ICCU], "kia-ev9": [ICCU],
    "jeep-wrangler": [WOBBLE], "jeep-gladiator": [WOBBLE],
    "jeep-grand-cherokee": [F("'Service hybrid system' / plug-in battery warning on 4xe",
                              "High-voltage battery cell fault — 4xe recall (fire risk) on some 2021–2024 cars",
                              "Check VIN; follow recall advice (park outside, don't charge) until fixed", "red")],
    "gmc-acadia": [F("Infotainment screen freezes, Google apps or CarPlay drop out",
                     "Infotainment software (Google built-in) on the new 2024+ generation",
                     "Restart the system (hold power button); ask dealer for latest software update")],
    "tesla-model-3": [F("Clunk from front suspension over bumps", "Worn front upper control arms", "Tesla service inspection; replace control arms")],
    "tesla-model-y": [F("Clunk or creak from front suspension", "Control-arm wear", "Tesla service inspection")],
    "porsche-taycan": [F("High-voltage battery warning or charging limited to 80%",
                         "Battery-module recall (short-circuit risk) on some cars", "Check VIN; follow recall instructions; dealer battery check", "red")],
    "mazda-cx-90": [F("Jerky low-speed shifts or clunks", "Transmission/drive-unit software on early cars", "Dealer software update; check recalls")],
    "nissan-patrol": [F("Unfamiliar warning messages on new 2025 model", "New twin-turbo V6 and electronics — early-production software",
                        "Note the message, ask dealer for software updates; keep warranty service on time")],
}

AIR_SUSPENSION = {
    "mercedes-s-class", "mercedes-gle", "mercedes-gls", "audi-a8", "audi-q7", "audi-q8", "porsche-cayenne", "porsche-panamera",
    "bmw-7-series", "bmw-x5", "bmw-x6", "bmw-x7", "lincoln-navigator", "jeep-grand-cherokee", "jeep-grand-cherokee-l", "ram-1500",
    "volkswagen-touareg", "bentley-bentayga", "bentley-flying-spur", "rollsroyce-cullinan", "rollsroyce-ghost", "genesis-g90",
}
AIR_BRANDS = {"landrover"}


def _rules(car, brand):
    t = car["trans"].lower()
    eng = car["engine"].lower()
    fuel = car["fuel"]
    out = []
    ice = fuel in ("Petrol", "Diesel", "Hybrid", "Plug-in Hybrid")

    if ("cvt" in t or "ivt" in t) and "e-cvt" not in t:
        out.append(F("Shudder/judder when pulling away, whining, RPM flaring, or 'transmission overheat' / limp mode",
                     "CVT fluid worn or overheated (stop-go traffic and summer heat make it worse); belt/pulley wear at high km",
                     "Change CVT fluid every 40,000–60,000 km (sooner in KSA heat); ask for software update; if limp mode, stop and let it cool, then get it scanned"))
    if ("dct" in t or "dsg" in t or "s tronic" in t) and "pdk" not in t:
        out.append(F("Jerky take-off or clunks in slow traffic; 'Transmission overheating — stop' message",
                     "Dual-clutch overheating when creeping in traffic or on slopes; clutch-actuator/mechatronic fault",
                     "Don't creep or hold on slopes with throttle — use the brake; if the warning appears stop in P and let it cool; service DCT fluid; persistent jerks → clutch adaptation / mechatronic check"))
    if brand == "ford" and "10-speed" in t:
        out.append(F("Harsh or delayed shifts, clunk between gears", "10-speed automatic adaptive shift learning / valve body",
                     "Dealer software reflash and adaptive relearn; check transmission fluid level"))
    if brand in ("chevrolet", "gmc", "cadillac") and car["liters"] >= 5.3 and fuel == "Petrol":
        out.append(F("Engine knock or ticking, misfire light, low oil-pressure warning",
                     "V8 lifter collapse (cylinder deactivation) or 6.2L L87 crankshaft/rod-bearing failure (2025 recall)",
                     "Check VIN for the L87 recall; stop driving if knocking; use the correct dexos oil grade", "red"))
    if "hemi" in eng:
        out.append(F("Ticking from engine that gets louder, misfire light", "HEMI lifter roller / camshaft wear ('Hemi tick')",
                     "Get it diagnosed early — continuing to drive can wreck the camshaft", "red"))
    if fuel == "Diesel":
        out.append(F("DPF warning light, reduced power", "Diesel particulate filter clogged by short city trips",
                     "Drive 20–30 min at steady highway speed to regenerate; if the light stays on get a forced regeneration; use low-ash (C-spec) oil"))
    elif "turbo" in eng and ice:
        out.append(F("Loss of power with whistling or 'reduced engine power' check-engine light",
                     "Boost leak (cracked intercooler hose), turbo actuator fault, or clogged air filter from dust",
                     "Check/replace air filter more often in dusty conditions; inspect boost hoses; scan codes; change oil on time to protect turbo bearings"))
    if "mild hybrid" in eng:
        out.append(F("'48V system' or 'Malfunction — visit workshop' message; start-stop not working",
                     "48V mild-hybrid battery or starter-generator fault", "Dealer diagnostic — often covered by warranty or campaign"))
    if fuel == "Hybrid" and "mild" not in eng:
        out.append(F("'Check hybrid system' warning (red triangle), reduced power",
                     "Hybrid battery overheating (cooling fan/filter blocked by dust), inverter coolant issue or weak 12V battery",
                     "Stop safely and restart; clean the hybrid-battery fan filter regularly; get a hybrid scan at the dealer — don't ignore it"))
    if fuel == "Plug-in Hybrid":
        out.append(F("Charging stops or 'Hybrid system' warning", "Charge-port/charger fault or high-voltage battery too hot",
                     "Try another charger/cable; park in shade; dealer scan if warning stays"))
    if fuel == "Electric":
        out.append(F("Turtle icon / reduced power, slow charging in summer", "Battery too hot or very low state of charge",
                     "Park in shade, precondition before fast-charging, keep charge between 20–80%; dealer scan if it repeats"))
        out.append(F("Car won't power on although main battery is charged", "Weak 12V auxiliary battery",
                     "Jump/charge the 12V battery; replace it if older than 3 years"))
    if car["id"] in AIR_SUSPENSION or brand in AIR_BRANDS:
        out.append(F("'Suspension fault' warning, car sits low after parking, compressor running a long time",
                     "Leaking air spring (rubber cracks faster in heat), worn compressor or valve block",
                     "Avoid high speed if the car is low; get a leak test; replace the leaking spring early to save the compressor"))
    if "4wd" in car["drive"].lower() and car["body"] in ("SUV", "Pickup"):
        out.append(F("4WD / 4LO light flashing or 'Check 4WD system'",
                     "Transfer-case actuator/sensor fault or 4WD not fully engaged",
                     "Stop, shift to N and re-select 4H/4L as the manual says; if it keeps flashing avoid off-road and get it scanned; change transfer-case and diff oils after desert use"))
    if brand == "bmw" and ice:
        out.append(F("Burning-oil smell, drips under engine, low-coolant warning",
                     "Valve-cover / oil-filter-housing gasket leaks; expansion-tank or water-pump leaks",
                     "Fix leaks early — oil on the belts can cause belt failure; pressure-test cooling system"))
    if brand in ("audi", "volkswagen", "skoda") and "2.0l turbo" in eng:
        out.append(F("Low-coolant warning, sweet smell after driving", "Water-pump / thermostat-housing leak (EA888 2.0T)",
                     "Check coolant level; replace pump/thermostat assembly; use only G13 coolant"))
    if brand in ("jeep", "dodge", "ram", "chrysler"):
        out.append(F("Uconnect screen freezes/reboots, random electrical warnings", "Software or weak 12V battery / poor ground",
                     "Dealer software update; test 12V battery and grounds"))
    if brand in ("landrover", "jaguar"):
        out.append(F("Black infotainment screen, multiple random warnings, battery drains", "Software faults or weak 12V battery",
                     "Software update at dealer; test/replace 12V battery; use battery maintainer if parked long"))
    return out


GENERAL_ICE = [
    F("Temperature gauge rising / red coolant warning in summer traffic",
      "Low coolant, leak, radiator blocked with dust/sand, cooling fan or thermostat fault",
      "Pull over, switch off A/C, stop the engine; never open a hot radiator cap; check coolant once cool; tow if it repeats", "red"),
    F("Check-engine light (amber, steady)",
      "Loose fuel cap, oxygen/air-flow sensor, ignition coil or spark plug — many possible causes",
      "Tighten fuel cap; get the OBD code read soon. If it FLASHES, slow down and stop — active misfire can destroy the catalytic converter"),
    F("Battery light or slow cranking in the morning",
      "Battery weakened by heat (batteries often last only 2–3 years in KSA), alternator or belt fault",
      "Test battery and alternator; replace battery every 2–3 years"),
]
GENERAL_ALL = [
    F("A/C blowing warm air", "Low refrigerant from a leak, compressor fault, condenser blocked by dust, dirty cabin filter",
      "Leak test and recharge; wash condenser; change cabin filter every 6 months"),
    F("Tyre pressure (TPMS) warning", "Pressure loss — heat and under-inflation cause blow-outs in KSA summer",
      "Check pressures cold (door-sticker values) every 2 weeks; replace tyres older than 5 years even if tread looks fine", "red"),
]


def faults_for(car):
    brand = car["brand"]
    out = list(car.get("faults", [])) + MODEL.get(car["id"], []) + _rules(car, brand)
    fillers = (GENERAL_ICE if car["fuel"] != "Electric" else []) + GENERAL_ALL
    topics = ("4wd", "suspension", "cvt", "hybrid", "knock", "tick", "screen", "a/c")
    uniq, seen_topics = [], set()
    for f in out:
        sign = f["sign"].lower()
        t = {k for k in topics if k in sign}
        if any(u["sign"] == f["sign"] for u in uniq) or (t & seen_topics):
            continue
        seen_topics |= t
        uniq.append(f)
    for f in fillers:
        if len(uniq) >= 5:
            break
        if all(u["sign"] != f["sign"] for u in uniq):
            uniq.append(f)
    return uniq[:7]


def L(name, color, looks, meaning, cause, action, brands=""):
    return {"name": name, "color": color, "looks": looks, "meaning": meaning, "cause": cause, "action": action,
            "brands": brands}


WARNING_LIGHTS = [
    L("Oil pressure", "red", "Oil can with a drop", "Engine oil pressure too low — engine damage can happen in minutes",
      "Low oil level, oil-pump failure, leak", "Stop as soon as safe and switch off. Check oil level. Do not drive if the light stays on — tow it"),
    L("Engine temperature", "red", "Thermometer in waves", "Engine overheating",
      "Low coolant, leak, fan failure, blocked radiator, thermostat", "Pull over, switch off A/C and engine. Don't open the hot cap. Check coolant when cool; tow if it repeats",
      brands="Same thermometer symbol on all brands; Mercedes/BMW also show a coolant-level message"),
    L("Brake system", "red", "Circle with ! (or 'BRAKE')", "Parking brake on, low brake fluid or brake-system fault",
      "Brake fluid leak, worn pads, hydraulic fault", "Release parking brake; if still on, brake gently, stop and check fluid. Don't drive with a soft pedal"),
    L("Battery / charging", "red", "Battery with + and −", "The alternator is not charging the battery",
      "Alternator, belt, battery or wiring fault", "Switch off non-essential electrics and drive straight to a workshop — car may stop when battery is empty"),
    L("Airbag (SRS)", "red", "Seated person with a circle in front", "Airbag system fault — airbags may not deploy",
      "Seat connector, clock spring, sensor or module fault", "Get it checked soon; avoid putting heavy items under the front seats"),
    L("Seat belt", "red", "Person wearing a belt", "Belt not fastened", "Someone not buckled", "Fasten seat belts"),
    L("Door / boot open", "red", "Car outline with open door", "A door, bonnet or boot is not closed", "Not latched, or faulty switch", "Close firmly; if it stays on, latch switch needs cleaning or replacing"),
    L("Check engine (steady)", "amber", "Engine outline", "Engine or emissions fault detected",
      "Fuel cap, sensors, coils, plugs, catalytic converter", "Safe to drive gently; get the OBD code read within a few days",
      brands="All brands use the engine-outline symbol; Toyota/Lexus/Honda may also show 'Check Engine'; Mercedes 'Check engine'; Ford 'Service engine soon' on older models"),
    L("Check engine (flashing)", "amber", "Engine outline — flashing", "Active misfire", "Coil, plug, injector failure",
      "Reduce speed and stop soon — continuing can overheat and destroy the catalytic converter"),
    L("ABS", "amber", "'ABS' in a circle", "Anti-lock braking is off; normal brakes still work", "Wheel-speed sensor dirty/damaged, ABS module",
      "Drive carefully with more distance; get it scanned"),
    L("Stability / traction (ESP, VSC, ESC)", "amber", "Car with wavy skid lines", "Flashing = system working on slippery surface; steady = system off or faulty",
      "Steady light: sensor fault or system switched off (often after sand driving)", "Flashing: ease off throttle. Steady: switch the system back on; get it scanned if it stays",
      brands="Toyota/Lexus: VSC · Nissan/Infiniti: VDC · Honda: VSA · Mazda: DSC · Mitsubishi: ASC · Hyundai/Kia/Genesis: ESC · GM (Chevrolet/GMC/Cadillac): StabiliTrak · Ford/Lincoln: AdvanceTrac · Mercedes/VW/Audi/Porsche: ESP/ESC/PSM · BMW/MINI: DSC · Land Rover/Jaguar: DSC · Subaru: VDC"),
    L("Tyre pressure (TPMS)", "amber", "Horseshoe tyre with !", "One or more tyres under-inflated", "Puncture, heat-related pressure loss, sensor fault",
      "Check pressures cold and inflate to the door-sticker value; inspect for punctures"),
    L("Power steering (EPS)", "amber", "Steering wheel with !", "Power-steering assist reduced or off", "Electric steering motor/sensor fault, low voltage",
      "Steering will be heavy — drive slowly to a workshop"),
    L("Transmission temperature / fault", "amber", "Gear wheel with thermometer or !", "Gearbox too hot or fault detected",
      "Stop-go traffic heat, towing, low fluid, CVT/DCT fault", "Stop in P with engine idling to cool; if it repeats, service fluid and scan",
      brands="Nissan/Infiniti CVT: 'CVT overheat' or flashing 'D' · Mitsubishi: 'CVT overheat' · VW/Audi DSG/S tronic: 'Gearbox overheating — stop' · Ford: 'Transmission overheating' · GM: 'Transmission hot — idle engine' · Hyundai/Kia DCT: 'Transmission temperature high' · Toyota: 'AT oil temp' lamp"),
    L("4WD / AWD", "amber", "Car with four wheels / '4WD'", "Flashing: changing modes or fault. Steady amber: system fault",
      "Transfer-case actuator, sensors", "Stop, shift to N and re-select mode; get scanned if it stays",
      brands="Toyota/Lexus: 4WD / center-diff lock / 'Check 4WD system' · Nissan/Infiniti: 4WD / 4LO / 'Check 4WD' · Mitsubishi: Super Select 4WD lamps · GM: 'Service 4WD' · Ford: 'Check 4x4' · Jeep: 'Service 4WD' · Land Rover: Terrain Response / 'Transmission fault' · Mercedes: 4MATIC · BMW: xDrive"),
    L("Low fuel", "amber", "Fuel pump", "Fuel reserve reached", "Low tank", "Refuel soon — running dry can damage the fuel pump"),
    L("DPF (diesel)", "amber", "Box with dots inside", "Diesel particulate filter is clogging", "Too many short trips",
      "Drive 20–30 minutes at steady highway speed; workshop regeneration if it stays",
      brands="Isuzu/Toyota/Mitsubishi: DPF lamp · Ford: 'Exhaust filter' · Mercedes: 'Exhaust filter' message"),
    L("Glow plug (diesel)", "amber", "Coil spring", "Steady at start = preheating (normal). Flashing = engine fault",
      "Glow-plug or engine-management fault", "Wait for it to go out before starting; flashing → get scanned"),
    L("Hybrid system warning", "amber", "Triangle with ! or 'Check hybrid system'", "Fault in the hybrid drive system",
      "Battery cooling blocked, inverter or 12V issue", "Stop safely, restart; get a dealer hybrid scan",
      brands="Toyota/Lexus: 'Check hybrid system' · Hyundai/Kia: 'Check hybrid system' · Honda: 'Check IMA/hybrid system' · Ford: 'Stop safely now' · Mercedes/BMW mild hybrids: '48V system' / 'Drive system' message"),
    L("Reduced power (EV turtle)", "amber", "Turtle", "Power limited to protect the battery", "Battery too hot/cold or very low charge",
      "Charge and let the battery cool; dealer scan if it repeats"),
    L("Driver-assist unavailable", "amber", "Car with radar waves / camera crossed out", "Adaptive cruise, lane-keep or emergency braking unavailable",
      "Radar/camera blocked by dust, sand, mud or sun glare", "Clean the front radar badge and windscreen camera area; if it stays, dealer calibration",
      brands="Toyota: Toyota Safety Sense (PCS/LTA) · Lexus: Safety System+ · Honda: Honda Sensing · Nissan: Safety Shield 360 / ProPILOT · Hyundai/Kia: SmartSense / Drive Wise · Ford: Co-Pilot360 · GM: Chevy Safety Assist / Super Cruise · Mercedes: 'Distronic' / 'Active Brake Assist' · BMW: 'Driving Assistant' · VW/Audi: 'Front Assist'"),
    L("Brake pad wear", "amber", "Circle with dashed brackets", "Pads near the end of their life", "Normal wear", "Replace pads (and check discs) soon"),
    L("Service due", "amber", "Spanner / 'SERVICE'", "Scheduled maintenance due", "Time or mileage interval", "Book a service; reset after"),
    L("Key not detected", "amber", "Key with !", "Smart key not found or battery low", "Weak key battery, interference",
      "Hold the key against the start button to start; replace the key battery (CR2032 in most keys)",
      brands="Toyota: 'Key not detected' · Nissan: 'No key' · Hyundai/Kia: 'Key not in vehicle' · Mercedes: 'Key not detected' · BMW: 'Key not detected'"),
    L("Master warning", "amber", "Triangle with !", "General warning — read the message on the screen", "Many possible causes", "Read the instrument-panel message and follow it",
      brands="Toyota/Lexus/Nissan/Honda: red/amber triangle with ! — always read the message on the screen"),
    L("Headlights / high beam", "green", "Lamp symbol (blue = high beam)", "Lights on — information only", "—", "No action needed; dip high beam for oncoming traffic"),
]
