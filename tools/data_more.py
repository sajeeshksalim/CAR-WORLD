"""More models: extra current models and older generations that are common on the Saudi used market."""
from common import B, C, F


def U(brand, name, years, last_year, body, price, fuel, engine, liters, hp, nm, trans, drive, seats, eco, accel, rel,
      problems="", pros="", cons="", faults=None):
    C(brand, name, body, price, fuel, engine, liters, hp, nm, trans, drive, seats, eco, accel, rel,
      problems, pros, cons, year=last_year, years=years, used=True, faults=faults)


# ================= CURRENT MODELS =================
C("toyota", "Crown", "Sedan", (175, 215), "Hybrid", "2.5L hybrid", 2.5, 236, 221, "e-CVT", "AWD", 5, "5.7 L/100km", 7.6, 5,
  "Low-slung crossover-sedan body scrapes on ramps", "Plush, efficient flagship Toyota", "Odd styling for some")
C("toyota", "Veloz", "Van/MPV", (75, 92), "Petrol", "1.5L 4-cyl", 1.5, 105, 138, "CVT", "FWD", 7, "6.8 L/100km", 13.0, 5,
  "Slow with 7 people", "Affordable modern 7-seater (replaced Avanza)", "Underpowered")
C("toyota", "Granvia", "Van/MPV", (190, 240), "Petrol", "3.5L V6", 3.5, 278, 343, "6-speed auto", "RWD", 9, "12.5 L/100km", 10.0, 5,
  "Large to park", "Luxury people-mover", "Price")
C("lexus", "TX", "SUV", (280, 360), "Petrol", "2.4L turbo (500h hybrid option)", 2.4, 275, 430, "8-speed auto", "AWD", 7, "9.5 L/100km", 7.5, 5,
  "New model", "Roomy 3-row Lexus", "Big")
C("lexus", "LM", "Van/MPV", (520, 650), "Hybrid", "2.5L hybrid", 2.5, 246, 239, "e-CVT", "AWD", 7, "6.5 L/100km", 9.0, 5,
  "Very expensive", "Ultra-luxury chauffeur van", "Price")
C("nissan", "X-Terra", "SUV", (115, 150), "Petrol", "2.5L 4-cyl", 2.5, 165, 241, "7-speed auto", "4WD", 7, "11.5 L/100km", 12.0, 4,
  "Slow 2.5 engine", "Tough body-on-frame 7-seater", "Underpowered")
C("nissan", "Magnite", "SUV", (50, 62), "Petrol", "1.0L 3-cyl / 1.0T", 1.0, 99, 160, "CVT", "FWD", 5, "5.9 L/100km", 12.5, 3,
  "Light build", "Very cheap mini SUV", "Basic")
C("honda", "Civic Type R", "Hatchback", (230, 255), "Petrol", "2.0L turbo 4-cyl", 2.0, 315, 420, "6-speed manual", "FWD", 4, "9.0 L/100km", 5.4, 4,
  "Manual only; firm ride", "Track-ready hot hatch", "Price")
C("mitsubishi", "Eclipse Cross", "SUV", (90, 115), "Petrol", "1.5L turbo 4-cyl", 1.5, 150, 250, "CVT", "FWD/AWD", 5, "7.5 L/100km", 9.5, 4,
  "CVT drone", "Stylish compact SUV", "Small boot")
C("mitsubishi", "Mirage", "Hatchback", (45, 55), "Petrol", "1.2L 3-cyl", 1.2, 78, 100, "CVT", "FWD", 5, "4.9 L/100km", 13.5, 4,
  "Very slow", "Cheapest to run", "Basic")
C("suzuki", "Fronx", "SUV", (60, 72), "Petrol", "1.5L 4-cyl", 1.5, 103, 138, "4-speed auto", "FWD", 5, "6.0 L/100km", 12.0, 4,
  "Basic gearbox", "Cheap stylish crossover", "Slow")
C("suzuki", "Celerio", "Hatchback", (38, 45), "Petrol", "1.0L 3-cyl", 1.0, 67, 89, "AMT", "FWD", 5, "4.5 L/100km", 15.0, 4,
  "AMT gearbox jerky", "Very cheap", "Very basic")
C("suzuki", "Baleno", "Hatchback", (55, 68), "Petrol", "1.5L 4-cyl", 1.5, 103, 138, "4-speed auto", "FWD", 5, "5.8 L/100km", 12.0, 4,
  "Light build", "Roomy for size", "Basic")
C("hyundai", "Grand i10", "Hatchback", (45, 55), "Petrol", "1.2L 4-cyl", 1.2, 83, 114, "4-speed auto", "FWD", 5, "5.5 L/100km", 14.0, 4,
  "Slow on highway", "Cheap and reliable city car", "Basic")
C("hyundai", "Ioniq 6", "Sedan", (185, 225), "Electric", "Dual motor, 77 kWh", 0, 320, 605, "Single-speed", "AWD", 5, "Range ~520 km", 5.1, 4,
  "ICCU issues reported on related Hyundai/Kia EVs", "Very efficient, fast charging", "Rear headroom")
C("kia", "Picanto", "Hatchback", (45, 55), "Petrol", "1.2L 4-cyl", 1.2, 83, 114, "4-speed auto", "FWD", 5, "5.4 L/100km", 14.0, 4,
  "Slow on highway", "Cheap, reliable, easy to park", "Basic")
C("chevrolet", "Aveo", "Sedan", (52, 62), "Petrol", "1.5L 4-cyl", 1.5, 107, 141, "CVT", "FWD", 5, "5.9 L/100km", 12.5, 3,
  "Basic build", "Cheap new sedan", "Resale")
C("chevrolet", "Trailblazer", "SUV", (80, 95), "Petrol", "1.3L turbo 3-cyl", 1.3, 155, 236, "CVT", "FWD", 5, "6.8 L/100km", 9.5, 3,
  "Small engine", "Roomy small SUV", "Resale")
C("chevrolet", "Equinox", "SUV", (105, 130), "Petrol", "1.5L turbo 4-cyl", 1.5, 175, 275, "8-speed auto / CVT", "FWD/AWD", 5, "8.0 L/100km", 9.0, 3,
  "Some oil-consumption complaints on older 1.5T", "Comfortable family SUV", "Average performance")
C("chevrolet", "Blazer", "SUV", (140, 180), "Petrol", "2.0L turbo / 3.6L V6", 3.6, 308, 365, "9-speed auto", "FWD/AWD", 5, "11.0 L/100km", 6.9, 3,
  "9-speed shift complaints", "Sporty styling, strong V6", "Rear visibility")
C("gmc", "Hummer EV", "Pickup", (420, 520), "Electric", "Tri motor, 212 kWh", 0, 1000, 1593, "Single-speed", "AWD", 5, "Range ~500 km", 3.5, 3,
  "Extremely heavy (4+ tonnes)", "Crab-walk, huge power", "Price, weight", est=True)
C("mercedes", "CLA", "Sedan", (190, 245), "Petrol", "1.3L / 2.0L turbo", 2.0, 221, 350, "7/8-speed DCT", "FWD/AWD", 5, "6.8 L/100km", 6.3, 3,
  "DCT low-speed jerks", "Coupe-style Mercedes", "Tight rear headroom")
C("mercedes", "GLB", "SUV", (200, 250), "Petrol", "1.3L / 2.0L turbo", 2.0, 221, 350, "8-speed DCT", "FWD/AWD", 7, "7.5 L/100km", 6.9, 3,
  "Third row only for kids", "Boxy, practical 7-seat Mercedes", "Firm ride")
C("mercedes", "EQS", "Sedan", (480, 650), "Electric", "Dual motor, 108 kWh", 0, 516, 855, "Single-speed", "AWD", 5, "Range ~650 km", 4.3, 3,
  "Software glitches reported", "Longest-range luxury EV", "Depreciation")
C("bmw", "4 Series", "Coupe", (260, 340), "Petrol", "2.0L turbo / 3.0L turbo inline-6", 2.0, 255, 400, "8-speed auto", "RWD/AWD", 4, "7.5 L/100km", 5.8, 3,
  "Big grille polarising", "Sharp handling coupe / Gran Coupe", "Rear space")
C("bmw", "X2", "SUV", (200, 245), "Petrol", "2.0L turbo 4-cyl", 2.0, 241, 400, "7-speed DCT", "AWD", 5, "7.2 L/100km", 6.4, 3,
  "Firm ride", "Coupe-SUV styling", "Small boot")
C("bmw", "X4", "SUV", (280, 345), "Petrol", "2.0L turbo / 3.0L turbo inline-6", 2.0, 248, 350, "8-speed auto", "AWD", 5, "8.5 L/100km", 6.3, 3,
  "Rear headroom", "Sporty coupe-SUV", "Less practical than X3")
C("bmw", "iX", "SUV", (380, 500), "Electric", "Dual motor, 105 kWh", 0, 516, 765, "Single-speed", "AWD", 5, "Range ~600 km", 4.6, 3,
  "Polarising styling", "Quiet, luxurious EV", "Few chargers")
C("bmw", "i4", "Sedan", (260, 340), "Electric", "Single / dual motor", 0, 340, 430, "Single-speed", "RWD/AWD", 5, "Range ~500–590 km", 5.7, 3,
  "Heavy", "Drives like a 3 Series EV", "Rear space")
C("audi", "A7", "Sedan", (340, 420), "Petrol", "3.0L turbo V6", 3.0, 340, 500, "7-speed S tronic", "quattro", 5, "8.8 L/100km", 5.3, 3,
  "Complex electronics", "Stunning sportback design", "Price")
C("audi", "e-tron GT", "Sedan", (450, 650), "Electric", "Dual motor, 105 kWh", 0, 670, 740, "2-speed", "quattro", 4, "Range ~560 km", 3.4, 3,
  "Shares Taycan battery recall history", "Gorgeous, fast EV", "Price")
C("volkswagen", "T-Roc", "SUV", (110, 135), "Petrol", "1.4L turbo 4-cyl", 1.4, 150, 250, "8-speed auto", "FWD", 5, "6.5 L/100km", 8.4, 3,
  "Hard plastics", "Fun compact SUV", "Small boot")
C("volkswagen", "ID.4", "SUV", (165, 200), "Electric", "Single motor, 77 kWh", 0, 204, 310, "Single-speed", "RWD", 5, "Range ~500 km", 8.5, 3,
  "Infotainment slow/buggy (improved with updates)", "Roomy, comfortable EV", "Slow charging vs rivals")
C("peugeot", "408", "Sedan", (110, 140), "Petrol", "1.6L turbo 4-cyl", 1.6, 180, 250, "8-speed auto", "FWD", 5, "6.8 L/100km", 8.5, 3,
  "Limited data", "Striking fastback crossover", "Resale")
C("changan", "CS95", "SUV", (130, 158), "Petrol", "2.0L turbo 4-cyl", 2.0, 230, 360, "8-speed auto", "AWD", 7, "9.5 L/100km", 8.5, 3,
  "Limited data", "Big 7-seater for less", "Resale")

B("baic", "BAIC", "China", "Rugged off-roaders popular in KSA at low prices|Limited long-term data; resale still developing")
C("baic", "BJ40", "SUV", (95, 125), "Petrol", "2.0L turbo 4-cyl", 2.0, 218, 380, "8-speed auto", "4WD", 5, "11.5 L/100km", 10.0, 3,
  "Wind noise; firm ride", "Wrangler-style 4x4 for much less|Removable roof panels", "Resale")
C("baic", "X7", "SUV", (80, 100), "Petrol", "1.5L turbo 4-cyl", 1.5, 188, 305, "7-speed DCT", "FWD", 5, "7.5 L/100km", 9.0, 3,
  "DCT judder", "Lots of features for price", "Resale")
B("maxus", "Maxus", "China", "Value-priced pickups and vans|Smaller dealer network")
C("maxus", "T60", "Pickup", (80, 110), "Diesel", "2.0L turbo-diesel", 2.0, 161, 375, "6-speed auto", "4WD", 5, "9.0 L/100km", 12.0, 3,
  "DPF needs highway runs", "Well-equipped workhorse", "Resale")
C("maxus", "D90", "SUV", (110, 140), "Petrol", "2.0L turbo 4-cyl", 2.0, 220, 360, "6-speed auto", "4WD", 7, "10.5 L/100km", 9.5, 3,
  "Limited data", "Big body-on-frame 7-seater", "Resale")
B("ineos", "INEOS", "UK", "Built to be a tough, simple off-roader (spiritual successor to old Defender)|Early cars had recalls and software issues")
C("ineos", "Grenadier", "SUV", (330, 420), "Petrol", "3.0L turbo inline-6 (BMW)", 3.0, 282, 450, "8-speed auto", "4WD", 5, "14.4 L/100km", 8.6, 3,
  "Early-production recalls and electrical/software glitches", "Hard-core off-road ability, BMW engine", "Heavy, thirsty")

# ================= OLDER GENERATIONS (used market) =================
U("mercedes", "C-Class (W205)", "2015–2021", 2021, "Sedan", (60, 150), "Petrol", "2.0L turbo / 1.5T mild hybrid", 2.0, 255, 370, "9-speed auto", "RWD", 5, "7.5 L/100km", 5.9, 3,
  "M274 2.0T timing-chain / camshaft adjuster noise|48V EQ Boost faults on 2019+ C200|Airmatic on optioned cars",
  "Classy cabin, comfortable", "Repair costs",
  faults=[F("Rattle at cold start, check-engine light (camshaft codes)", "Camshaft adjuster / timing-chain wear on M274 2.0T engine",
            "Replace camshaft adjusters (and chain if stretched) before it gets worse")])
U("mercedes", "C-Class (W204)", "2008–2014", 2014, "Sedan", (25, 55), "Petrol", "1.8L turbo / 3.5L V6", 1.8, 184, 270, "7-speed auto", "RWD", 5, "8.0 L/100km", 8.2, 3,
  "Timing-chain wear on M271 1.8T|Transmission conductor plate faults", "Cheap way into a Mercedes", "Aging",
  faults=[F("Gearbox stuck in one gear ('limp mode')", "7G-Tronic conductor plate / speed sensor fault", "Replace conductor plate; fresh ATF")])
U("mercedes", "E-Class (W212)", "2010–2016", 2016, "Sedan", (30, 75), "Petrol", "2.0T / 3.5L V6", 3.5, 302, 370, "7-speed auto", "RWD", 5, "9.0 L/100km", 6.8, 3,
  "Balance-shaft gear wear on M272 V6 (early)|Airmatic on optioned cars", "Very comfortable, solid", "Aging",
  faults=[F("Check-engine light with camshaft-position codes", "Balance-shaft / idler gear wear (early M272 V6)", "Diagnose early — costly repair if ignored")])
U("mercedes", "S-Class (W221)", "2006–2013", 2013, "Sedan", (30, 90), "Petrol", "5.5L V8 / 4.7L twin-turbo V8", 5.5, 382, 530, "7-speed auto", "RWD", 5, "12.5 L/100km", 5.4, 2,
  "Airmatic, electronics, ABC on some", "Huge luxury for little money", "Very expensive repairs",
  faults=[F("Car sinks overnight; 'Airmatic visit workshop'", "Air-strut leak", "Replace strut early")])
U("bmw", "3 Series (F30)", "2012–2019", 2019, "Sedan", (35, 80), "Petrol", "2.0L turbo (N20/B48) / 3.0L turbo", 2.0, 248, 350, "8-speed auto", "RWD", 5, "7.0 L/100km", 6.0, 3,
  "N20 timing-chain guide wear (2012–2015)|Oil leaks", "Superb handling", "Repair costs",
  faults=[F("Whining/rattle from front of engine (N20 2.0T)", "Timing-chain guide wear", "Replace chain and guides before failure", "red")])
U("audi", "A4 (B9)", "2016–2024", 2024, "Sedan", (55, 130), "Petrol", "2.0L turbo 4-cyl", 2.0, 248, 370, "7-speed S tronic", "FWD/quattro", 5, "7.0 L/100km", 6.3, 3,
  "Water pump leaks|S tronic jerks", "Refined, quality interior", "Repair costs")
U("toyota", "Land Cruiser 100", "1998–2007", 2007, "SUV", (40, 110), "Petrol", "4.7L V8 / 4.5L inline-6", 4.7, 235, 434, "5-speed auto", "4WD", 8, "17.0 L/100km", 10.5, 5,
  "Age-related rust and suspension wear", "Classic legend, holds value", "Old safety tech",
  faults=[F("Front suspension clunks, steering wander", "Worn torsion-bar bushes / ball joints", "Rebuild front suspension")])
U("toyota", "Camry (XV50)", "2012–2017", 2017, "Sedan", (25, 55), "Petrol", "2.5L 4-cyl / 3.5L V6", 2.5, 178, 231, "6-speed auto", "FWD", 5, "7.8 L/100km", 9.0, 5,
  "Dashboard 'melting'/sticky dash in heat on some", "Very reliable", "Dated",
  faults=[F("Sticky, shiny or cracking dashboard top", "Dashboard material degradation in heat (Toyota warranty extension on some)", "Ask dealer about dashboard replacement program")])
U("toyota", "Corolla (E170)", "2014–2019", 2019, "Sedan", (25, 50), "Petrol", "1.6L / 2.0L 4-cyl", 2.0, 140, 187, "CVT", "FWD", 5, "6.5 L/100km", 10.5, 5,
  "Basic interior", "Very reliable", "Bland",
  faults=[F("CVT whine at speed", "Aging CVT fluid", "CVT fluid change")])
U("nissan", "Altima (L33)", "2013–2018", 2018, "Sedan", (20, 40), "Petrol", "2.5L 4-cyl / 3.5L V6", 2.5, 182, 244, "CVT", "FWD", 5, "7.5 L/100km", 8.5, 2,
  "CVT failures common", "Cheap, comfortable", "CVT reliability",
  faults=[F("Judder, slipping, 'CVT overheat'", "CVT belt/pulley or valve-body wear", "Check for CVT warranty extension; budget for replacement", "red")])
U("nissan", "Sunny (N17)", "2012–2019", 2019, "Sedan", (15, 30), "Petrol", "1.5L 4-cyl", 1.5, 98, 134, "CVT / 4AT", "FWD", 5, "6.0 L/100km", 12.5, 3,
  "CVT judder", "Cheap, roomy", "Basic")
U("nissan", "X-Trail (T32)", "2014–2021", 2021, "SUV", (30, 65), "Petrol", "2.5L 4-cyl", 2.5, 169, 233, "CVT", "FWD/AWD", 7, "8.5 L/100km", 10.5, 3,
  "CVT judder", "Practical", "CVT")
U("hyundai", "Tucson (TL)", "2016–2021", 2021, "SUV", (35, 70), "Petrol", "2.0L / 2.4L 4-cyl", 2.4, 181, 237, "6-speed auto", "FWD/AWD", 5, "8.5 L/100km", 10.0, 3,
  "Theta II on 2.4 versions", "Comfortable SUV", "Engine reputation (2.4)",
  faults=[F("Engine knocking, oil light", "Theta II bearing failure (2.4)", "Check recall/extended warranty; stop if knocking", "red")])
U("hyundai", "Accent (HC)", "2018–2022", 2022, "Sedan", (25, 42), "Petrol", "1.6L 4-cyl", 1.6, 121, 151, "6-speed auto", "FWD", 5, "6.2 L/100km", 11.0, 4,
  "Basic", "Reliable, cheap", "Basic")
U("kia", "Cerato (BD)", "2019–2024", 2024, "Sedan", (35, 60), "Petrol", "2.0L 4-cyl", 2.0, 147, 179, "IVT (CVT)", "FWD", 5, "6.8 L/100km", 9.8, 4,
  "Piston-ring oil consumption on some 2.0", "Good value", "Basic engine")
U("kia", "Rio", "2017–2023", 2023, "Sedan", (20, 40), "Petrol", "1.4L / 1.6L 4-cyl", 1.6, 121, 151, "6-speed auto", "FWD", 5, "6.0 L/100km", 11.0, 4,
  "Basic", "Reliable small sedan", "Basic")
U("kia", "Stinger", "2018–2023", 2023, "Sedan", (70, 140), "Petrol", "2.0T / 3.3L twin-turbo V6", 3.3, 365, 510, "8-speed auto", "RWD/AWD", 5, "11.0 L/100km", 4.9, 4,
  "Tyre and brake wear", "Fast, practical fastback", "Discontinued")
U("honda", "Civic (FC)", "2016–2021", 2021, "Sedan", (35, 65), "Petrol", "2.0L / 1.5L turbo", 1.5, 174, 220, "CVT", "FWD", 5, "6.5 L/100km", 8.0, 4,
  "A/C condenser failures; 1.5T oil dilution", "Fun and economical", "Road noise",
  faults=[F("A/C blowing warm", "A/C condenser leak (common on this generation)", "Replace condenser")])
U("honda", "Pilot (3rd gen)", "2016–2022", 2022, "SUV", (55, 110), "Petrol", "3.5L V6", 3.5, 280, 355, "6/9-speed auto", "AWD", 8, "11.5 L/100km", 7.2, 4,
  "9-speed hesitation on 2016–2018 top trims", "Roomy, reliable V6", "Infotainment dated")
U("lexus", "ES (6th gen)", "2013–2018", 2018, "Sedan", (45, 90), "Petrol", "3.5L V6 / 2.5 hybrid", 3.5, 268, 336, "6-speed auto", "FWD", 5, "9.5 L/100km", 7.1, 5,
  "Dashboard material can get sticky in heat", "Bullet-proof reliability", "Dated")
U("lexus", "RX (4th gen)", "2016–2022", 2022, "SUV", (90, 190), "Petrol", "3.5L V6", 3.5, 295, 362, "8-speed auto", "AWD", 5, "10.5 L/100km", 7.7, 5,
  "Touchpad controls fiddly", "Very reliable luxury SUV", "Small 3rd row (L)")
U("ford", "Mustang (S550)", "2015–2023", 2023, "Coupe", (60, 180), "Petrol", "2.3L turbo / 5.0L V8", 5.0, 460, 569, "10-speed auto / 6MT", "RWD", 4, "12.5 L/100km", 4.4, 4,
  "10-speed harsh shifts", "Great V8 value", "Thirsty")
U("chevrolet", "Traverse (2nd gen)", "2018–2023", 2023, "SUV", (50, 110), "Petrol", "3.6L V6", 3.6, 310, 361, "9-speed auto", "FWD/AWD", 8, "11.5 L/100km", 7.5, 3,
  "9-speed shift complaints", "Huge cabin", "Resale")
U("chevrolet", "Cruze", "2016–2019", 2019, "Sedan", (20, 40), "Petrol", "1.4L turbo", 1.4, 153, 240, "6-speed auto", "FWD", 5, "6.5 L/100km", 8.5, 3,
  "Coolant leaks and PCV issues on 1.4T", "Comfortable compact", "Reliability",
  faults=[F("Coolant smell, low coolant", "Water-outlet / thermostat housing leaks on 1.4T", "Replace housing; pressure-test")])
U("cadillac", "CT6", "2016–2020", 2020, "Sedan", (60, 140), "Petrol", "3.6L V6 / 3.0TT V6", 3.6, 335, 386, "8/10-speed auto", "AWD", 5, "10.5 L/100km", 5.9, 3,
  "CUE infotainment issues", "Big, comfortable luxury sedan", "Depreciation")
U("infiniti", "QX60 (1st gen)", "2014–2020", 2020, "SUV", (35, 75), "Petrol", "3.5L V6", 3.5, 295, 366, "CVT", "AWD", 7, "11.0 L/100km", 8.0, 2,
  "CVT judder/failure", "Comfortable 7-seater", "CVT reliability",
  faults=[F("Shudder at low speed, whining", "CVT torque-converter judder", "CVT software update and fluid change; check extended warranty", "red")])
U("infiniti", "QX70", "2009–2017", 2017, "SUV", (30, 65), "Petrol", "3.7L V6", 3.7, 325, 360, "7-speed auto", "AWD", 5, "12.0 L/100km", 6.8, 4,
  "Thirsty", "Sporty, reliable V6", "Old tech")

# ================= BMW 2 SERIES =================
B3 = F("Vibration at idle or rough idle, sometimes with check-engine light (1.5L 3-cylinder)",
       "3-cylinder engines vibrate more by nature; worn engine mounts or a failing ignition coil make it worse",
       "Check engine mounts and ignition coils; idle vibration with no warning light is usually normal for this engine")
C("bmw", "2 Series Gran Coupe", "Sedan", (165, 265), "Petrol", "1.5L turbo 3-cyl (218) / 2.0L turbo (M235)", 1.5, 156, 230, "7-speed DCT", "FWD/AWD", 5, "6.2 L/100km", 8.7, 3,
  "Dual-clutch can be jerky in slow traffic|Firm ride on M Sport wheels",
  "Premium cabin with BMW curved screen|Economical 218 engine|Fast M235 version", "Tight rear headroom|Not rear-wheel drive like bigger BMWs",
  faults=[B3])
C("bmw", "2 Series Coupe", "Coupe", (205, 305), "Petrol", "2.0L turbo 4-cyl / 3.0L turbo inline-6 (M240i)", 2.0, 184, 300, "8-speed auto", "RWD/AWD", 4, "7.0 L/100km", 7.5, 4,
  "Small rear seats and boot", "Rear-wheel-drive fun|Proven B48/B58 engines", "Two-door practicality")
C("bmw", "M2", "Coupe", (360, 395), "Petrol", "3.0L twin-turbo inline-6", 3.0, 473, 600, "8-speed auto / 6MT", "RWD", 4, "10.2 L/100km", 4.1, 4,
  "Very firm ride; costly tyres and brakes", "Pure M-car performance", "Heavy for its size")
C("bmw", "2 Series Active Tourer", "Van/MPV", (160, 195), "Petrol", "1.5L turbo 3-cyl", 1.5, 156, 230, "7-speed DCT", "FWD", 5, "6.3 L/100km", 8.9, 3,
  "Dual-clutch low-speed jerks", "Practical tall family hatch", "Not officially sold in KSA", ksa=False, faults=[B3])
U("bmw", "2 Series Gran Coupe (F44)", "2020–2024", 2024, "Sedan", (70, 160), "Petrol", "1.5L turbo 3-cyl / 2.0L turbo", 1.5, 140, 220, "7-speed DCT / 8AT", "FWD/AWD", 5, "6.0 L/100km", 9.0, 3,
  "Dual-clutch jerky at low speed on 218i|Oil leaks as cars age", "Premium small sedan", "Tight rear",
  faults=[B3])
U("bmw", "2 Series Coupe (F22)", "2014–2021", 2021, "Coupe", (45, 120), "Petrol", "2.0L turbo (N20/B48) / 3.0L turbo (M240i)", 2.0, 184, 270, "8-speed auto", "RWD", 4, "7.0 L/100km", 7.0, 3,
  "N20 timing-chain guide wear on 2014–2016 220i|Oil and coolant leaks", "Fun rear-drive BMW", "Small rear seats",
  faults=[F("Whining or rattle from front of engine (2014–2016 220i, N20)", "Timing-chain guide wear", "Replace chain and guides before failure", "red")])
