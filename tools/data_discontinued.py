"""Discontinued models that are common on the Saudi used market.
Prices = typical used-market range in thousands of SAR (depends on year, km and condition)."""
from common import B, C, F


def U(brand, name, years, last_year, body, price, fuel, engine, liters, hp, nm, trans, drive, seats, eco, accel, rel,
      problems="", pros="", cons="", faults=None):
    C(brand, name, body, price, fuel, engine, liters, hp, nm, trans, drive, seats, eco, accel, rel,
      problems, pros, cons, year=last_year, years=years, used=True, faults=faults)


B("mercury", "Mercury", "USA", "Brand closed in 2011 — parts shared with Ford Crown Victoria, still widely available in KSA")

# ---------------- TOYOTA / LEXUS ----------------
U("toyota", "Land Cruiser 200", "2008–2021", 2021, "SUV", (95, 260), "Petrol", "4.6L V8 / 5.7L V8 (4.0L V6 base)", 4.6, 304, 439, "6-speed auto", "4WD", 8, "15.0 L/100km", 8.6, 5,
  "Water-pump leaks at high mileage|Front lower ball joints / bushes wear after heavy desert use|Rust on underbody of coastal cars",
  "Bullet-proof V8 reliability|Massive resale and parts support", "Thirsty|Old infotainment",
  faults=[F("Pink/red coolant crust around the front of the engine; low-coolant level",
            "Water-pump seal leak (common after ~150,000 km)", "Replace water pump and thermostat together; use Toyota pink coolant only"),
          F("Clunking from front suspension over bumps; steering wanders", "Worn lower ball joints, control-arm bushes or KDSS hydraulics",
            "Inspect ball joints and KDSS for leaks; replace worn parts before long desert trips")])
U("toyota", "Land Cruiser Prado 150", "2010–2023", 2023, "SUV", (70, 190), "Petrol", "4.0L V6 / 2.7L 4-cyl", 4.0, 271, 381, "6-speed auto", "4WD", 7, "12.5 L/100km", 9.5, 5,
  "2.7 is slow when loaded|Some reports of rear differential seepage", "Very reliable|Holds value", "Bouncy ride",
  faults=[F("Whining or humming from rear at highway speed", "Rear differential bearing wear or low diff oil after desert use",
            "Check and change differential oil (every 40,000 km in sand use); inspect bearings")])
U("toyota", "FJ Cruiser", "2007–2022", 2022, "SUV", (70, 150), "Petrol", "4.0L V6", 4.0, 271, 381, "5-speed auto", "4WD", 5, "13.5 L/100km", 9.0, 5,
  "Poor rear visibility|Cracks reported in frame/body mounts on hard-used early cars", "Cult classic, holds value", "Thirsty, cramped rear",
  faults=[F("Creaks or cracks near the inner fender / body mounts", "Body-mount stress from heavy off-road use (early models)",
            "Inspect inner fenders and frame when buying; avoid cars with welded cracks")])
U("toyota", "Avalon", "2013–2022", 2022, "Sedan", (50, 120), "Petrol", "3.5L V6", 3.5, 301, 362, "8-speed auto", "FWD", 5, "9.0 L/100km", 6.3, 5,
  "Some 8-speed hesitation complaints on 2019+", "Big, quiet, reliable V6 sedan", "Low demand = slower resale",
  faults=[F("Hesitation or delayed downshift when pulling out", "Transmission shift-logic (8-speed) on 2019+ models",
            "Ask Toyota dealer for transmission ECU update")])
U("toyota", "Camry (XV70)", "2018–2024", 2024, "Sedan", (55, 105), "Petrol", "2.5L 4-cyl / 3.5L V6", 2.5, 203, 247, "8-speed auto", "FWD", 5, "6.9 L/100km", 8.2, 5,
  "Some fuel-pump recall cars (2018–2019) — check VIN", "Very reliable, cheap to run", "Firm SE ride",
  faults=[F("Engine stalls or won't start; check-engine light", "Low-pressure fuel pump failure (Toyota recall on 2018–2019 cars)",
            "Check VIN for fuel-pump recall; dealer replaces pump free", "red")])
U("toyota", "Previa", "2006–2019", 2019, "Van/MPV", (35, 80), "Petrol", "3.5L V6 / 2.4L 4-cyl", 3.5, 271, 340, "6-speed auto", "FWD", 8, "11.0 L/100km", 9.0, 4,
  "Sliding-door motor faults", "Reliable family van", "Old design",
  faults=[F("Power sliding door stops halfway or beeps", "Door motor/cable or door sensor fault", "Clean door tracks; repair cable/motor")])
U("lexus", "LX 570", "2008–2021", 2021, "SUV", (150, 380), "Petrol", "5.7L V8", 5.7, 362, 530, "8-speed auto", "4WD", 8, "16.5 L/100km", 7.5, 5,
  "AHC hydraulic suspension leaks at high mileage", "LC200 toughness with Lexus luxury", "Very thirsty",
  faults=[F("'Check AHC system' warning; car sags at one corner", "AHC hydraulic suspension accumulator or line leak",
            "Get AHC fluid and accumulator (sphere) check; replace leaking components")])
U("lexus", "GS", "2012–2020", 2020, "Sedan", (60, 140), "Petrol", "3.5L V6", 3.5, 311, 380, "8-speed auto", "RWD", 5, "10.0 L/100km", 5.7, 5,
  "Touchpad infotainment fiddly", "Reliable sports-luxury sedan", "Discontinued — fewer parts in future",
  faults=[F("Infotainment screen freezes or reboots", "Navigation/head-unit software", "Dealer software update")])

# ---------------- NISSAN / INFINITI ----------------
U("nissan", "Patrol (Y62)", "2010–2024", 2024, "SUV", (110, 330), "Petrol", "5.6L V8 / 4.0L V6", 5.6, 400, 560, "7-speed auto", "4WD", 8, "15.0 L/100km", 6.6, 5,
  "Hydraulic Body Motion Control (HBMC) suspension leaks on older cars|Timing-chain noise at very high mileage",
  "Powerful, proven V8|Huge resale and parts in KSA", "Very thirsty",
  faults=[F("Knocking/clunking from suspension, car leans more, HBMC warning", "Hydraulic Body Motion Control leaks or accumulator failure",
            "Inspect HBMC lines and accumulators; replace leaking parts (some owners convert to standard suspension)"),
          F("Rattle at cold start lasting a few seconds", "Timing-chain tensioner/guide wear at high mileage",
            "Check with dealer; replace chain kit before it jumps a tooth", "red")])
U("nissan", "Patrol Safari (Y61)", "1997–2023", 2023, "SUV", (60, 160), "Petrol", "4.8L inline-6", 4.8, 280, 451, "5-speed manual / 4AT", "4WD", 5, "17.0 L/100km", 10.5, 5,
  "Overheating when dune-bashing in summer", "Desert legend", "Basic, thirsty",
  faults=[F("Temperature gauge rising when climbing dunes", "Radiator clogged with sand, weak fan clutch", "Flush radiator, clean fins, replace fan clutch", "red")])
U("nissan", "Pathfinder (R52)", "2013–2020", 2020, "SUV", (35, 75), "Petrol", "3.5L V6", 3.5, 284, 351, "CVT", "4WD", 7, "11.0 L/100km", 8.0, 2,
  "CVT judder and failure widely reported", "Cheap used 7-seater", "CVT reliability",
  faults=[F("Shuddering at 30–60 km/h, whining, sudden loss of drive", "CVT torque-converter judder or belt/pulley wear",
            "Check CVT software update and fluid change; budget for CVT replacement on high-km cars", "red")])
U("nissan", "Maxima", "2016–2023", 2023, "Sedan", (45, 95), "Petrol", "3.5L V6", 3.5, 300, 354, "CVT", "FWD", 5, "9.0 L/100km", 6.3, 3,
  "CVT reliability concerns", "Powerful, comfortable", "CVT",
  faults=[F("CVT whine and slipping feel", "Worn CVT fluid/belt", "CVT fluid change every 40,000 km; dealer scan")])
U("nissan", "Juke", "2011–2019", 2019, "SUV", (25, 45), "Petrol", "1.6L 4-cyl / 1.6L turbo", 1.6, 115, 155, "CVT", "FWD", 5, "7.0 L/100km", 11.0, 3,
  "CVT and turbo oil-consumption complaints", "Cheap, quirky", "Small rear",
  faults=[F("Blue smoke, low oil level between services (turbo)", "Turbo seals or oil consumption", "Check oil weekly; inspect turbo")])
U("infiniti", "QX80 (Z62)", "2010–2024", 2024, "SUV", (95, 260), "Petrol", "5.6L V8", 5.6, 400, 560, "7-speed auto", "4WD", 8, "16.0 L/100km", 6.7, 4,
  "Shares Patrol Y62 HBMC suspension issues", "Luxurious V8 SUV", "Depreciation, thirsty",
  faults=[F("HBMC suspension warning, uneven ride height", "Hydraulic Body Motion Control leak", "Inspect accumulators and lines")])
U("infiniti", "Q50", "2014–2024", 2024, "Sedan", (40, 110), "Petrol", "3.0L twin-turbo V6 / 2.0T", 3.0, 300, 400, "7-speed auto", "RWD/AWD", 5, "10.0 L/100km", 5.5, 3,
  "Early 3.0TT turbo failures reported (2016–2017)|Steer-by-wire glitches on early cars", "Fast and comfortable", "Depreciation",
  faults=[F("Loss of power, check-engine light, whistling", "Turbocharger failure on early 3.0 twin-turbo", "Scan codes; inspect turbos and boost hoses")])

# ---------------- HONDA / MAZDA / MITSUBISHI ----------------
U("honda", "Accord (10th gen)", "2018–2022", 2022, "Sedan", (55, 100), "Petrol", "1.5L turbo / 2.0L turbo", 1.5, 192, 260, "CVT / 10AT", "FWD", 5, "7.0 L/100km", 7.6, 4,
  "Infotainment and AC condenser complaints", "Spacious, comfortable", "Turbo oil dilution (cold climates)",
  faults=[F("A/C blowing warm air", "A/C condenser leak (stone damage) common on this generation", "Leak test; replace condenser")])
U("mazda", "CX-9", "2016–2023", 2023, "SUV", (55, 120), "Petrol", "2.5L turbo 4-cyl", 2.5, 250, 420, "6-speed auto", "FWD/AWD", 7, "10.0 L/100km", 7.1, 4,
  "Mazda Connect touchscreen 'ghost touch' / freezing on some early cars|Carbon build-up on direct-injection intake valves at high mileage|Rear brakes wear quickly",
  "Premium cabin, excellent handling for a 7-seater", "Tight third row, small boot",
  faults=[F("Screen changes by itself, freezes or reboots", "Mazda Connect head-unit/touchscreen fault (ghost touch)",
            "Software update; screen/digitiser replacement if it continues"),
          F("Rough idle, misfire light at high mileage", "Carbon build-up on intake valves (direct injection) or worn coils",
            "Walnut-blast intake cleaning; replace spark plugs and coils")])
U("mazda", "Mazda6", "2013–2023", 2023, "Sedan", (35, 85), "Petrol", "2.5L 4-cyl / 2.5L turbo", 2.5, 187, 252, "6-speed auto", "FWD", 5, "7.5 L/100km", 8.0, 5,
  "Mazda Connect glitches", "Elegant, reliable", "Rear headroom",
  faults=[F("Brake squeal / vibration", "Rear brake wear", "Replace pads and discs")])
U("mitsubishi", "Pajero", "2006–2021", 2021, "SUV", (40, 110), "Petrol", "3.8L V6 / 3.5L V6", 3.8, 247, 329, "5-speed auto", "4WD", 7, "13.5 L/100km", 10.5, 4,
  "Automatic gearbox can overheat/slip when towing or dune-bashing in summer|Super Select 4WD warning light from sticky actuator|Dated interior",
  "Very tough monocoque 4x4, cheap to fix", "Thirsty, old tech",
  faults=[F("Flashing 4WD / Super Select light; won't shift into 4H or 4L", "Transfer-case actuator or sensor fault, or not stopped fully before 4L",
            "Stop, select N, re-select; clean/replace actuator; service transfer-case oil"),
          F("Slipping gears or delayed engagement in hot weather", "Old transmission fluid overheating",
            "Change ATF; fit an extra transmission cooler if you dune-bash or tow", "red")])
U("mitsubishi", "Lancer", "2007–2017", 2017, "Sedan", (15, 35), "Petrol", "1.6L / 2.0L 4-cyl", 2.0, 150, 197, "CVT", "FWD", 5, "7.5 L/100km", 10.5, 4,
  "CVT on 2.0 models", "Cheap, simple", "Old safety",
  faults=[F("Whine or judder from CVT", "CVT fluid wear", "Change CVT fluid; check for overheating")])

# ---------------- HYUNDAI / KIA ----------------
THETA = F("Engine knocking that gets louder, oil-pressure light, stalling or loss of power",
          "Theta II connecting-rod bearing failure (known issue on 2.0/2.4 engines approx. 2011–2019)",
          "Stop driving if knocking starts; check VIN for engine recall / KSDS software update and extended engine warranty", "red")
U("hyundai", "Sonata (LF)", "2015–2019", 2019, "Sedan", (25, 55), "Petrol", "2.4L 4-cyl", 2.4, 185, 241, "6-speed auto", "FWD", 5, "7.8 L/100km", 9.0, 3,
  "Theta II engine bearing failures", "Cheap, roomy", "Engine reputation", faults=[THETA])
U("hyundai", "Santa Fe (DM)", "2013–2018", 2018, "SUV", (30, 60), "Petrol", "2.4L 4-cyl / 3.3L V6", 3.3, 290, 336, "6-speed auto", "FWD/AWD", 7, "10.5 L/100km", 8.5, 3,
  "Theta II engine issues on 2.4", "Comfortable family SUV", "Engine reputation", faults=[THETA])
U("hyundai", "Elantra (AD)", "2016–2020", 2020, "Sedan", (25, 50), "Petrol", "2.0L 4-cyl", 2.0, 147, 179, "6-speed auto", "FWD", 5, "7.0 L/100km", 9.5, 4,
  "Piston-ring oil consumption reported on 2.0 Nu engines", "Cheap and reliable overall", "Basic",
  faults=[F("Oil level drops between services; light blue smoke", "Piston-ring oil consumption (2.0 Nu)", "Do a dealer oil-consumption test; check warranty")])
U("kia", "Optima", "2016–2020", 2020, "Sedan", (25, 55), "Petrol", "2.4L 4-cyl", 2.4, 185, 241, "6-speed auto", "FWD", 5, "7.8 L/100km", 9.0, 3,
  "Theta II engine bearing failures", "Stylish, well equipped", "Engine reputation", faults=[THETA])
U("kia", "Cadenza", "2017–2021", 2021, "Sedan", (40, 80), "Petrol", "3.3L V6", 3.3, 290, 343, "8-speed auto", "FWD", 5, "9.5 L/100km", 6.8, 4,
  "Depreciation", "Luxury features cheap", "Resale",
  faults=[F("Harsh 1–2 shift", "Transmission adaptation", "Dealer software and adaptive reset")])
U("kia", "Mohave", "2008–2023", 2023, "SUV", (50, 140), "Petrol", "3.8L V6", 3.8, 290, 355, "8-speed auto", "4WD", 7, "13.0 L/100km", 8.5, 4,
  "Old design", "Body-on-frame 7-seater", "Thirsty",
  faults=[F("4WD light on", "Transfer-case actuator", "Scan and service")])

# ---------------- FORD / MERCURY ----------------
U("ford", "Crown Victoria", "1998–2011", 2011, "Sedan", (15, 35), "Petrol", "4.6L V8", 4.6, 239, 389, "4-speed auto", "RWD", 5, "14.0 L/100km", 9.0, 4,
  "Intake-manifold coolant leaks|Window regulators fail", "Very tough, cheap to fix", "Old, thirsty",
  faults=[F("Coolant leak at the front of the engine; overheating", "Cracked plastic intake manifold coolant crossover", "Replace intake manifold (upgraded aluminium crossover)", "red")])
U("mercury", "Grand Marquis", "1998–2011", 2011, "Sedan", (15, 35), "Petrol", "4.6L V8", 4.6, 224, 373, "4-speed auto", "RWD", 6, "14.0 L/100km", 9.5, 4,
  "Intake-manifold coolant leaks|Blend-door actuator clicking", "Soft, roomy, cheap to fix", "Old, thirsty",
  faults=[F("Coolant leak and overheating", "Cracked plastic intake manifold", "Replace intake manifold", "red"),
          F("Clicking behind dashboard; A/C air goes to wrong vents", "Failed blend-door actuator", "Replace actuator")])
U("ford", "Expedition (U553)", "2018–2024", 2024, "SUV", (110, 260), "Petrol", "3.5L twin-turbo V6", 3.5, 375, 637, "10-speed auto", "4WD", 8, "14.0 L/100km", 6.5, 3,
  "Cam-phaser rattle on cold start|10-speed harsh shifts", "Huge and powerful", "Recalls",
  faults=[F("Loud rattle for 1–2 seconds at cold start; check-engine light", "Cam phaser wear (3.5 EcoBoost)", "Dealer check — cam phaser replacement (often covered under extended warranty)")])
U("ford", "Explorer (U502)", "2011–2019", 2019, "SUV", (25, 75), "Petrol", "3.5L V6 / 2.3L turbo / 3.5TT", 3.5, 290, 345, "6-speed auto", "FWD/AWD", 7, "12.0 L/100km", 7.5, 3,
  "Water-pump inside engine (3.5 V6) — leaks mix coolant with oil|Exhaust fumes in cabin complaints (recall work)",
  "Cheap used 7-seater", "Costly water-pump repair",
  faults=[F("Low coolant with no visible leak; milky oil; steam from exhaust", "Internal water-pump failure on 3.5 V6 (pump is driven by timing chain)",
            "Stop driving — coolant in oil destroys the engine; replace water pump and timing chain", "red")])
U("ford", "Edge", "2015–2024", 2024, "SUV", (40, 110), "Petrol", "2.0L turbo / 2.7TT V6", 2.0, 250, 373, "8-speed auto", "AWD", 5, "10.0 L/100km", 7.6, 3,
  "2.0T coolant intrusion into cylinders reported", "Comfortable 5-seater", "Engine issue",
  faults=[F("White smoke at start, coolant level dropping, misfire light", "Coolant intrusion (2.0 EcoBoost cylinder-head gasket design)", "Stop and get a cooling-system pressure test", "red")])
U("ford", "Fusion", "2013–2020", 2020, "Sedan", (25, 50), "Petrol", "2.5L / 1.5T / 2.0T", 2.0, 245, 373, "6-speed auto", "FWD", 5, "8.5 L/100km", 8.0, 3,
  "Shift-knob rotary dial recalls (2017+)", "Good-looking, cheap", "Resale",
  faults=[F("Car can roll after 'Park' selected (rotary shifter)", "Rotary shifter software/park recall", "Check VIN recall; always use parking brake", "red")])
U("ford", "Taurus (US-built)", "2010–2019", 2019, "Sedan", (25, 55), "Petrol", "3.5L V6", 3.5, 288, 343, "6-speed auto", "FWD/AWD", 5, "11.0 L/100km", 7.5, 3,
  "Internal water pump (3.5 V6)", "Big, comfortable", "Water-pump risk",
  faults=[F("Coolant loss, milky oil", "Internal water-pump failure (3.5 V6)", "Stop driving; replace water pump", "red")])

# ---------------- GM ----------------
U("chevrolet", "Caprice", "2011–2017", 2017, "Sedan", (35, 90), "Petrol", "3.6L V6 / 6.0L V8", 6.0, 355, 530, "6-speed auto", "RWD", 5, "14.0 L/100km", 6.5, 3,
  "3.6 V6 timing-chain stretch|Holden-built (Australia), parts getting rarer",
  "Big, powerful, very popular in KSA", "Thirsty V8",
  faults=[F("Check-engine light with timing codes, rattle at start", "Timing-chain stretch (3.6 V6)", "Replace timing chain kit early; use correct oil"),
          F("Clunk when shifting from P", "Worn differential/driveline mounts", "Inspect mounts")])
U("chevrolet", "Lumina", "2008–2017", 2017, "Sedan", (25, 60), "Petrol", "3.6L V6 / 6.0L V8", 3.6, 300, 350, "6-speed auto", "RWD", 5, "12.0 L/100km", 7.0, 3,
  "Timing-chain stretch on 3.6 V6", "Affordable RWD sedan", "Aging",
  faults=[F("Check-engine light, rough idle, rattle", "Timing-chain stretch", "Replace chain kit")])
U("chevrolet", "Impala", "2014–2020", 2020, "Sedan", (30, 60), "Petrol", "3.6L V6", 3.6, 305, 358, "6-speed auto", "FWD", 5, "10.5 L/100km", 6.8, 3,
  "Some infotainment issues", "Huge cabin", "Discontinued",
  faults=[F("MyLink screen freezes", "Infotainment software", "Update or reset head unit")])
U("chevrolet", "Malibu", "2016–2024", 2024, "Sedan", (35, 70), "Petrol", "1.5L turbo", 1.5, 163, 250, "CVT / 6AT", "FWD", 5, "7.0 L/100km", 8.5, 3,
  "Start-stop glitches", "Comfortable, cheap", "Weak resale",
  faults=[F("'Service stop/start' message", "Weak 12V AGM battery or start-stop sensor", "Test/replace AGM battery")])
U("chevrolet", "Camaro", "2016–2024", 2024, "Coupe", (70, 190), "Petrol", "2.0T / 3.6L V6 / 6.2L V8", 6.2, 455, 617, "8/10-speed auto", "RWD", 4, "13.0 L/100km", 4.0, 3,
  "8-speed transmission shudder (2016–2019)", "Muscle-car performance", "Poor visibility",
  faults=[F("Shudder like driving over rumble strips at 40–80 km/h", "Torque-converter shudder from 8-speed fluid (GM TSB)", "Transmission fluid flush with updated fluid")])
U("chevrolet", "Tahoe (K2)", "2015–2020", 2020, "SUV", (75, 180), "Petrol", "5.3L V8 / 6.2L V8", 5.3, 355, 519, "6/10-speed auto", "4WD", 8, "15.0 L/100km", 7.0, 3,
  "AFM lifter failures|A/C condenser leaks", "Popular, easy to sell", "Thirsty",
  faults=[F("Ticking noise and misfire code on one cylinder", "Collapsed AFM lifter / bent pushrod", "Stop and repair lifters; consider AFM delete when repairing", "red"),
          F("A/C weak in summer", "Condenser leak (common)", "Leak test and replace condenser")])
U("gmc", "Yukon (K2)", "2015–2020", 2020, "SUV", (80, 190), "Petrol", "5.3L V8 / 6.2L V8", 5.3, 355, 519, "6/8/10-speed auto", "4WD", 8, "15.0 L/100km", 7.0, 3,
  "Same AFM lifter issues as Tahoe", "Premium Denali trims", "Thirsty",
  faults=[F("Ticking, misfire light", "AFM lifter failure", "Repair lifters at first sign", "red")])
U("gmc", "Acadia (2nd gen)", "2017–2023", 2023, "SUV", (45, 105), "Petrol", "3.6L V6 / 2.5L 4-cyl", 3.6, 310, 367, "6/9-speed auto", "FWD/AWD", 7, "11.0 L/100km", 7.0, 3,
  "'Service shifter' / park-mode messages|9-speed shift complaints", "Practical mid-size 7-seater", "Resale",
  faults=[F("'Shift to Park' message won't clear, car won't switch off", "Faulty park switch in the gear shifter", "Shifter repair (GM bulletin)")])
U("cadillac", "Escalade (K2)", "2015–2020", 2020, "SUV", (100, 230), "Petrol", "6.2L V8", 6.2, 420, 624, "8/10-speed auto", "4WD", 8, "16.0 L/100km", 6.0, 3,
  "Magnetic-ride shocks leak; CUE screen delamination", "Luxury and presence", "Costly repairs",
  faults=[F("'Service suspension system'", "Magnetic-ride damper leak", "Replace affected shock(s)"),
          F("Touchscreen not responding, bubbles", "CUE screen delamination", "Replace CUE digitiser")])
U("cadillac", "CTS", "2014–2019", 2019, "Sedan", (40, 85), "Petrol", "2.0T / 3.6L V6", 3.6, 335, 386, "8-speed auto", "RWD", 5, "10.0 L/100km", 6.0, 3,
  "CUE screen issues", "Great chassis", "Depreciation",
  faults=[F("Touch screen unresponsive", "CUE digitiser failure", "Replace screen")])

# ---------------- DODGE / CHRYSLER / JEEP ----------------
U("dodge", "Charger", "2011–2023", 2023, "Sedan", (50, 230), "Petrol", "3.6L V6 / 5.7L / 6.4L HEMI V8", 5.7, 370, 536, "8-speed auto", "RWD", 5, "13.0 L/100km", 5.4, 3,
  "HEMI 'tick' from lifter/cam wear|Uconnect glitches", "Muscle sedan, very popular in KSA", "Thirsty",
  faults=[F("Ticking from engine, misfire light", "HEMI lifter roller/cam wear", "Diagnose early; replace lifters and cam", "red")])
U("dodge", "Challenger", "2008–2023", 2023, "Coupe", (60, 260), "Petrol", "3.6L V6 / 5.7L / 6.4L HEMI V8", 6.4, 485, 644, "8-speed auto / 6MT", "RWD", 5, "14.0 L/100km", 4.5, 3,
  "HEMI 'tick'", "Iconic muscle car", "Heavy, thirsty",
  faults=[F("Ticking noise, misfire", "HEMI lifter failure", "Lifter/cam repair", "red")])
U("chrysler", "300C", "2011–2023", 2023, "Sedan", (40, 110), "Petrol", "3.6L V6 / 5.7L HEMI V8", 3.6, 292, 353, "8-speed auto", "RWD", 5, "11.0 L/100km", 6.3, 3,
  "Oil-cooler housing leaks on 3.6 Pentastar", "Comfortable, stately", "Aging",
  faults=[F("Oil leak at top/back of engine, burning smell", "Plastic oil-filter/cooler housing cracks (3.6 Pentastar)", "Replace with updated aluminium housing")])
U("jeep", "Grand Cherokee (WK2)", "2011–2021", 2021, "SUV", (45, 140), "Petrol", "3.6L V6 / 5.7L HEMI V8", 3.6, 293, 353, "8-speed auto", "4WD", 5, "12.0 L/100km", 8.0, 2,
  "TIPM electrical failures (early)|Air-suspension faults|Oil-cooler housing leaks",
  "Capable and comfortable", "Reliability",
  faults=[F("Random electrical faults: fuel pump not priming, horn/wipers acting up", "TIPM (power distribution module) failure on early WK2", "Replace TIPM / fuel-pump relay", "red"),
          F("Car lowers to 'Entry/Exit' and won't rise; suspension warning", "Air-spring leak or compressor failure", "Leak test; replace spring/compressor")])
U("jeep", "Cherokee (KL)", "2014–2023", 2023, "SUV", (30, 75), "Petrol", "2.4L / 3.2L V6", 3.2, 271, 324, "9-speed auto", "FWD/4WD", 5, "10.0 L/100km", 8.0, 2,
  "9-speed gearbox harsh shifting|2.4 oil consumption", "Capable small Jeep", "Reliability",
  faults=[F("Jerky or harsh shifts, 'Service transmission'", "ZF 9-speed software/adaptation", "Software update and relearn")])

# ---------------- GERMANY / UK ----------------
U("mercedes", "E-Class (W213)", "2016–2023", 2023, "Sedan", (80, 220), "Petrol", "2.0L turbo / 3.0L", 2.0, 241, 370, "9-speed auto", "RWD", 5, "8.0 L/100km", 6.4, 3,
  "48V EQ Boost faults on some 2019+ cars", "Comfortable, classy", "Costly repairs",
  faults=[F("'Malfunction — visit workshop' and engine won't start", "48V starter-generator (ISG) or 48V battery fault", "Dealer diagnostic; check for campaign/warranty", "red")])
U("mercedes", "S-Class (W222)", "2014–2020", 2020, "Sedan", (120, 330), "Petrol", "3.0TT V6 / 4.7TT V8", 4.7, 455, 700, "7/9-speed auto", "RWD/AWD", 5, "10.5 L/100km", 5.0, 3,
  "Airmatic suspension failures|Expensive electronics", "Luxury for much less than new", "Repair costs",
  faults=[F("Car sits low after parking; 'Visit workshop' suspension message", "Airmatic air-strut leak or compressor failure", "Replace leaking strut early to save the compressor")])
U("mercedes", "G-Class (W463 classic)", "1990–2018", 2018, "SUV", (180, 450), "Petrol", "5.5L twin-turbo V8 (G 63)", 5.5, 563, 760, "7-speed auto", "4WD", 5, "17.0 L/100km", 5.4, 3,
  "Rust on older cars|Thirsty", "Icon, holds value", "Truck-like ride",
  faults=[F("Coolant smell, temperature rising", "Radiator/water-pump leaks", "Inspect cooling system", "red")])
U("mercedes", "ML / GLE (W166)", "2012–2019", 2019, "SUV", (50, 150), "Petrol", "3.5L V6 / 3.0TT V6", 3.0, 362, 500, "7/9-speed auto", "AWD", 5, "11.0 L/100km", 6.5, 3,
  "Airmatic and transfer-case issues", "Comfortable", "Repair costs",
  faults=[F("Clunk or bind when turning, 4MATIC warning", "Transfer case / 4MATIC fault", "Service transfer case")])
U("bmw", "X5 (F15)", "2014–2018", 2018, "SUV", (60, 140), "Petrol", "3.0L turbo inline-6 / 4.4TT V8", 3.0, 306, 400, "8-speed auto", "AWD", 7, "10.5 L/100km", 6.8, 3,
  "Oil and coolant leaks; V8 oil consumption", "Great to drive", "Repair costs",
  faults=[F("Burning-oil smell, drips under engine", "Valve-cover / oil-filter-housing gasket leak", "Replace gaskets early — leaking oil damages belts"),
          F("Low coolant warning", "Expansion tank, water pump or thermostat leak", "Pressure-test cooling system", "red")])
U("bmw", "5 Series (F10)", "2011–2016", 2016, "Sedan", (40, 90), "Petrol", "2.0L turbo / 3.0L turbo", 2.0, 245, 350, "8-speed auto", "RWD", 5, "8.0 L/100km", 6.2, 3,
  "Timing-chain wear on N20 2.0T", "Good handling", "Repair costs",
  faults=[F("Whining/rattle from engine front (2.0T N20)", "Timing-chain guide wear", "Replace timing chain kit before failure", "red")])
U("bmw", "7 Series (F01)", "2009–2015", 2015, "Sedan", (35, 80), "Petrol", "4.4L twin-turbo V8", 4.4, 400, 600, "8-speed auto", "RWD", 5, "12.0 L/100km", 5.5, 2,
  "N63 V8 oil consumption, valve-stem seals, turbo leaks", "Luxury for very little money", "Very expensive repairs",
  faults=[F("Blue smoke at start, oil level dropping fast", "N63 valve-stem seals / turbo oil lines", "Expensive repair — budget before buying", "red")])
U("audi", "A6 (C7)", "2012–2018", 2018, "Sedan", (40, 90), "Petrol", "2.0T / 3.0 supercharged V6", 3.0, 333, 440, "7-speed S tronic / 8AT", "quattro", 5, "8.5 L/100km", 5.4, 3,
  "Water-pump/thermostat leaks", "Comfortable quattro sedan", "Repair costs",
  faults=[F("Low coolant warning, sweet smell", "Water pump/thermostat housing leak", "Replace pump assembly")])
U("audi", "Q7 (4L)", "2007–2015", 2015, "SUV", (30, 75), "Petrol", "3.0 supercharged V6 / 3.6 VR6", 3.0, 333, 440, "8-speed auto", "quattro", 7, "13.0 L/100km", 6.9, 2,
  "Air suspension, electrics", "Cheap big luxury SUV", "Old, costly to fix",
  faults=[F("Car low on one side, 'Suspension' warning", "Air-bag leak or compressor", "Replace leaking bag")])
U("volkswagen", "Teramont (1st gen)", "2018–2024", 2024, "SUV", (60, 135), "Petrol", "3.6L VR6 / 2.0T", 3.6, 280, 360, "8-speed auto", "4MOTION", 7, "12.0 L/100km", 8.6, 3,
  "Electrical glitches (sensors, screens)", "Huge space", "Resale",
  faults=[F("Random driver-assist warnings ('Front Assist not available')", "Radar sensor dirty or misaligned, software", "Clean sensor; dealer calibration")])
U("volkswagen", "Touareg (7P)", "2011–2018", 2018, "SUV", (35, 85), "Petrol", "3.6L VR6", 3.6, 280, 360, "8-speed auto", "4MOTION", 5, "12.0 L/100km", 8.0, 3,
  "Air suspension on optioned cars", "Solid build", "Repair costs",
  faults=[F("Timing-chain rattle", "VR6 chain/tensioner wear", "Replace chain kit")])
U("porsche", "Cayenne (958)", "2011–2018", 2018, "SUV", (70, 200), "Petrol", "3.6L V6 / 4.8L V8", 3.6, 300, 400, "8-speed auto", "AWD", 5, "11.5 L/100km", 7.4, 3,
  "Coolant pipes (V8), air suspension", "Drives brilliantly", "Repair costs",
  faults=[F("Coolant smell, puddle under car centre", "Plastic coolant pipes in the V (V8)", "Replace with aluminium pipes", "red")])
U("landrover", "Range Rover Sport (L494)", "2014–2022", 2022, "SUV", (90, 300), "Petrol", "3.0 supercharged V6 / 5.0 supercharged V8", 3.0, 340, 450, "8-speed auto", "AWD", 5, "12.5 L/100km", 7.2, 2,
  "Air suspension, electrics, infotainment", "Luxury and capability", "Reliability",
  faults=[F("'Suspension fault — normal height only' / car sags overnight", "Air-spring leak or compressor overheating", "Replace leaking spring, then compressor if weak"),
          F("Screen blank, random warnings, battery drains", "Software or failing 12V battery", "Battery test; software update")])
U("landrover", "Discovery 4 (LR4)", "2010–2016", 2016, "SUV", (35, 90), "Petrol", "5.0L V8 / 3.0 supercharged V6", 5.0, 375, 510, "6/8-speed auto", "4WD", 7, "15.0 L/100km", 7.5, 2,
  "Air suspension, coolant leaks", "Superb off-road 7-seater", "Reliability",
  faults=[F("'Suspension fault' warning", "Air-spring or compressor failure", "Repair air suspension")])
U("jaguar", "XF", "2016–2024", 2024, "Sedan", (40, 110), "Petrol", "2.0L turbo", 2.0, 247, 365, "8-speed auto", "RWD/AWD", 5, "8.0 L/100km", 6.5, 3,
  "Infotainment glitches", "Elegant, great ride", "Depreciation",
  faults=[F("Touch Pro screen freezes", "Infotainment software", "Software update")])
U("jaguar", "XJ", "2010–2019", 2019, "Sedan", (40, 100), "Petrol", "3.0 supercharged V6 / 5.0 V8", 3.0, 340, 450, "8-speed auto", "RWD/AWD", 5, "10.5 L/100km", 5.7, 2,
  "Electrical and air-suspension faults", "Stunning luxury", "Reliability",
  faults=[F("Rear sits low, suspension warning", "Rear air-spring leak", "Replace air spring")])
