from common import B, C

GM_V8 = "GM 6.2L V8 (L87) engines in 2021–2024 trucks/SUVs were recalled in 2025 for possible crankshaft/rod-bearing failure — check VIN"

# ---------------- FORD ----------------
B("ford", "Ford", "USA",
  "Several recent models have had many recalls — check the VIN at a Ford dealer|10-speed automatic: some harsh or erratic shift complaints (software updates help)|Older 3.5 EcoBoost engines had cam-phaser rattle on cold start")
C("ford", "Taurus", "Sedan", (110, 148), "Petrol", "2.0L turbo 4-cyl", 2.0, 245, 350, "8-speed auto", "FWD", 5, "8.0 L/100km", 8.0, 3,
  "China-built Gulf model; resale is weak", "Very spacious large sedan|Good equipment", "Low resale value")
C("ford", "Territory", "SUV", (95, 125), "Petrol", "1.5L turbo 4-cyl", 1.5, 168, 248, "7-speed DCT", "FWD", 5, "7.5 L/100km", 10.0, 3,
  "Dual-clutch hesitation in traffic|China-built; long-term data limited", "Big screens and features for price", "Resale")
C("ford", "Explorer", "SUV", (175, 265), "Petrol", "2.3L turbo / 3.0L twin-turbo V6 (ST)", 2.3, 300, 420, "10-speed auto", "RWD/4WD", 7, "10.5 L/100km", 6.5, 3,
  "2020–2022 Explorer had many recalls (rear axle bolt, seat belts, etc.) and build-quality complaints|10-speed shift-quality complaints",
  "Strong engines, especially ST|Roomy 7-seater", "Reliability record|Cheap-feeling plastics")
C("ford", "Expedition", "SUV", (260, 385), "Petrol", "3.5L twin-turbo V6", 3.5, 440, 678, "10-speed auto", "4WD", 8, "14.0 L/100km", 6.0, 3,
  "Older 3.5 EcoBoost: cam-phaser rattle|Many recalls on recent Ford SUVs — check VIN", "Huge space and towing|Powerful", "Thirsty|Large")
C("ford", "Everest", "SUV", (155, 218), "Petrol", "2.3L turbo 4-cyl", 2.3, 296, 445, "10-speed auto", "4WD", 7, "11.0 L/100km", 8.0, 4,
  "Newer model — long-term data in KSA limited", "Modern, comfortable body-on-frame 7-seater|Good off-road", "Resale below Fortuner/Prado")
C("ford", "Bronco", "SUV", (230, 335), "Petrol", "2.7L twin-turbo V6", 2.7, 330, 563, "10-speed auto", "4WD", 5, "13.5 L/100km", 6.8, 3,
  "Removable hardtop leaks/noise on early cars|Some valve failures reported on 2.7 engines (recall on early 2021–22 cars)", "Iconic, brilliant off-road", "Wind noise|Firm ride")
C("ford", "Ranger", "Pickup", (95, 165), "Petrol", "2.5L 4-cyl / 2.3L turbo", 2.5, 166, 238, "6-speed auto / 10AT", "RWD/4WD", 5, "10.5 L/100km", 11.0, 4,
  "Base 2.5 feels slow", "Modern, car-like cabin|Tough chassis", "Pricey top trims")
C("ford", "Ranger Raptor", "Pickup", (230, 265), "Petrol", "3.0L twin-turbo V6", 3.0, 397, 583, "10-speed auto", "4WD", 5, "13.8 L/100km", 5.8, 4,
  "Thirsty", "Desert-racer suspension (Fox shocks)|Very fast off-road", "Expensive")
C("ford", "F-150", "Pickup", (165, 335), "Petrol", "3.5L twin-turbo V6 / 5.0L V8", 3.5, 400, 678, "10-speed auto", "4WD", 5, "13.0 L/100km", 6.0, 3,
  "Cam-phaser rattle on older 3.5 EcoBoost|Many recalls on recent years — check VIN", "America's best-selling truck|Huge capability", "Large size")
C("ford", "Mustang", "Coupe", (210, 295), "Petrol", "2.3L turbo / 5.0L V8", 5.0, 480, 567, "10-speed auto / 6MT", "RWD", 4, "12.0 L/100km", 4.3, 4,
  "Tight rear seats", "Classic V8 muscle car|Good value for power", "Thirsty V8")

# ---------------- LINCOLN ----------------
B("lincoln", "Lincoln", "USA",
  "Quiet, comfortable luxury with strong engines|Infotainment glitches and electrical recalls reported|Resale lower than Lexus")
C("lincoln", "Corsair", "SUV", (175, 218), "Petrol", "2.0L turbo 4-cyl", 2.0, 250, 380, "8-speed auto", "AWD", 5, "9.0 L/100km", 7.0, 3,
  "Electrical glitches reported", "Plush and quiet", "Resale")
C("lincoln", "Nautilus", "SUV", (230, 292), "Petrol", "2.0L turbo 4-cyl", 2.0, 250, 380, "8-speed auto", "AWD", 5, "9.5 L/100km", 7.4, 3,
  "New 2024 model (China-built) — limited data", "48-inch panoramic screen|Luxury feel", "Resale")
C("lincoln", "Aviator", "SUV", (270, 345), "Petrol", "3.0L twin-turbo V6", 3.0, 400, 563, "10-speed auto", "AWD", 7, "11.5 L/100km", 6.0, 3,
  "Early Aviators had many recalls and electrical faults", "Powerful, elegant 7-seater", "Reliability")
C("lincoln", "Navigator", "SUV", (420, 560), "Petrol", "3.5L twin-turbo V6", 3.5, 440, 691, "10-speed auto", "4WD", 8, "14.5 L/100km", 6.0, 3,
  "Shares Expedition's recall history|Thirsty", "Huge luxury SUV|Very comfortable", "Depreciation")

# ---------------- CHEVROLET ----------------
B("chevrolet", "Chevrolet", "USA",
  GM_V8 + "|5.3L/6.2L V8s with cylinder deactivation: lifter failures reported|Wide parts availability in KSA")
C("chevrolet", "Monza", "Sedan", (55, 70), "Petrol", "1.5L 4-cyl", 1.5, 113, 141, "6-speed DCT", "FWD", 5, "6.0 L/100km", 12.0, 3,
  "China-built; long-term data limited", "Cheap and roomy", "Low resale")
C("chevrolet", "Groove", "SUV", (55, 66), "Petrol", "1.5L 4-cyl", 1.5, 107, 141, "CVT", "FWD", 5, "6.3 L/100km", 12.5, 3,
  "Basic build quality", "Very affordable crossover", "Slow")
C("chevrolet", "Captiva", "SUV", (85, 108), "Petrol", "1.5L turbo 4-cyl", 1.5, 145, 250, "CVT", "FWD", 7, "7.5 L/100km", 10.5, 3,
  "Third row tiny|China-built", "Cheap 7-seater", "Resale")
C("chevrolet", "Traverse", "SUV", (185, 245), "Petrol", "2.5L turbo 4-cyl", 2.5, 328, 563, "8-speed auto", "FWD/AWD", 8, "10.5 L/100km", 6.8, 3,
  "All-new 2024 generation — limited data|Infotainment glitches", "Very roomy 8-seater|Strong 2.5T", "Interior plastics")
C("chevrolet", "Tahoe", "SUV", (265, 385), "Petrol", "5.3L V8 / 6.2L V8", 5.3, 355, 518, "10-speed auto", "RWD/4WD", 8, "14.5 L/100km", 7.0, 3,
  GM_V8 + "|Lifter failures on some 5.3 V8s", "Huge space, smooth V8|Popular in KSA, good resale", "Thirsty")
C("chevrolet", "Suburban", "SUV", (300, 400), "Petrol", "5.3L V8 / 6.2L V8", 5.3, 355, 518, "10-speed auto", "4WD", 8, "15.0 L/100km", 7.3, 3,
  GM_V8, "Massive cargo space", "Very long to park")
C("chevrolet", "Colorado", "Pickup", (140, 195), "Petrol", "2.7L turbo 4-cyl", 2.7, 310, 583, "8-speed auto", "4WD", 5, "11.5 L/100km", 7.2, 3,
  "New 2024 generation — limited data", "Strong engine for midsize truck", "Price")
C("chevrolet", "Silverado", "Pickup", (165, 305), "Petrol", "5.3L V8 / 6.2L V8", 5.3, 355, 518, "10-speed auto", "4WD", 5, "14.5 L/100km", 7.0, 3,
  GM_V8 + "|8-speed transmission shudder on older trucks", "Big V8 workhorse", "Fuel use")
C("chevrolet", "Corvette", "Coupe", (420, 520), "Petrol", "6.2L V8 (mid-engine)", 6.2, 495, 637, "8-speed DCT", "RWD", 2, "13.0 L/100km", 2.9, 4,
  "Front-lift and DCT issues reported on early C8s", "Supercar speed for less", "Two seats")

# ---------------- GMC ----------------
B("gmc", "GMC", "USA",
  GM_V8 + "|Shares platforms with Chevrolet with more premium trims (AT4, Denali)")
C("gmc", "Terrain", "SUV", (130, 162), "Petrol", "1.5L turbo 4-cyl", 1.5, 175, 275, "8-speed auto", "FWD/AWD", 5, "8.5 L/100km", 9.5, 3,
  "New 2025 generation", "Rugged styling", "Average power")
C("gmc", "Acadia", "SUV", (175, 215), "Petrol", "2.5L turbo 4-cyl", 2.5, 328, 441, "8-speed auto", "FWD/AWD", 7, "10.5 L/100km", 7.0, 3,
  "All-new 2024 generation — limited long-term data in Gulf heat|Some owners report infotainment / Google built-in glitches",
  "Spacious 3rd row|Strong 2.5T|AT4 has off-road gear", "Firm ride on AT4")
C("gmc", "Yukon", "SUV", (300, 420), "Petrol", "5.3L V8 / 6.2L V8", 6.2, 420, 624, "10-speed auto", "4WD", 8, "15.0 L/100km", 6.2, 3,
  GM_V8, "Premium full-size SUV, Denali is luxurious|Good resale in KSA", "Thirsty")
C("gmc", "Canyon", "Pickup", (150, 205), "Petrol", "2.7L turbo 4-cyl", 2.7, 310, 583, "8-speed auto", "4WD", 5, "11.5 L/100km", 7.0, 3,
  "Limited long-term data", "Premium midsize truck", "Price")
C("gmc", "Sierra", "Pickup", (175, 345), "Petrol", "5.3L V8 / 6.2L V8", 6.2, 420, 624, "10-speed auto", "4WD", 5, "14.5 L/100km", 6.0, 3,
  GM_V8, "Luxurious Denali trims", "Large size")

# ---------------- CADILLAC ----------------
B("cadillac", "Cadillac", "USA",
  GM_V8 + "|Infotainment and Super Cruise glitches reported|Higher depreciation than German rivals")
C("cadillac", "CT4", "Sedan", (150, 182), "Petrol", "2.0L turbo / 2.7L turbo", 2.0, 237, 350, "10-speed auto", "RWD", 5, "9.0 L/100km", 6.5, 3,
  "Small cabin", "Good handling", "Resale")
C("cadillac", "CT5", "Sedan", (170, 265), "Petrol", "2.0L turbo / 3.0L twin-turbo V6", 2.0, 237, 350, "10-speed auto", "RWD/AWD", 5, "9.5 L/100km", 6.5, 3,
  "Depreciation", "Great chassis", "Interior quality")
C("cadillac", "XT4", "SUV", (160, 192), "Petrol", "2.0L turbo 4-cyl", 2.0, 237, 350, "9-speed auto", "AWD", 5, "9.0 L/100km", 7.0, 3,
  "Being phased out", "Compact luxury", "Dated")
C("cadillac", "XT5", "SUV", (190, 232), "Petrol", "2.0L turbo / 3.6L V6", 2.0, 235, 350, "9-speed auto", "AWD", 5, "10.0 L/100km", 7.5, 3,
  "Infotainment glitches", "Comfortable ride", "Resale")
C("cadillac", "XT6", "SUV", (220, 262), "Petrol", "3.6L V6", 3.6, 310, 367, "9-speed auto", "AWD", 7, "11.5 L/100km", 7.0, 3,
  "Third row tight", "Quiet 7-seater", "Resale")
C("cadillac", "Escalade", "SUV", (420, 570), "Petrol", "6.2L V8", 6.2, 420, 624, "10-speed auto", "4WD", 8, "15.5 L/100km", 6.1, 3,
  GM_V8 + "|Complex electronics (curved OLED screens)", "Status-symbol luxury|Huge, powerful", "Very thirsty")
C("cadillac", "Lyriq", "SUV", (260, 310), "Electric", "Dual motor, 102 kWh", 0, 500, 610, "Single-speed", "AWD", 5, "Range ~500 km", 4.9, 3,
  "Early software bugs reported", "Quiet, refined EV", "Few chargers in KSA")

# ---------------- JEEP ----------------
B("jeep", "Jeep", "USA",
  "Electrical and Uconnect infotainment glitches are common complaints|Below-average reliability in owner surveys|Outstanding off-road ability")
C("jeep", "Compass", "SUV", (105, 132), "Petrol", "2.4L 4-cyl", 2.4, 177, 230, "9-speed auto", "FWD/4WD", 5, "8.5 L/100km", 10.0, 2,
  "Old 2.4 Tigershark engine: oil-consumption complaints|9-speed shift issues", "Compact with real 4x4 option", "Reliability")
C("jeep", "Wrangler", "SUV", (190, 285), "Petrol", "2.0L turbo / 3.6L V6", 3.6, 285, 353, "8-speed auto", "4WD", 5, "12.0 L/100km", 7.5, 3,
  "'Death wobble' steering shake reported on solid-axle Wranglers — check steering damper and track bar|Wind noise and water leaks from removable tops|Some 3.6 Pentastar oil-cooler housing leaks",
  "Legendary off-road ability|Holds value well|Removable doors and roof", "Noisy on highway|Rough ride")
C("jeep", "Gladiator", "Pickup", (220, 285), "Petrol", "3.6L V6", 3.6, 285, 353, "8-speed auto", "4WD", 5, "12.5 L/100km", 8.0, 3,
  "Same steering wobble and leak complaints as Wrangler", "Wrangler with a bed", "Long, thirsty")
C("jeep", "Grand Cherokee", "SUV", (210, 345), "Petrol", "3.6L V6 (2.0T plug-in 4xe option)", 3.6, 293, 353, "8-speed auto", "4WD", 5, "11.5 L/100km", 7.5, 2,
  "Air-suspension faults|Electrical and infotainment glitches|4xe plug-in hybrid battery recall (fire risk) on some 2021–2024 cars",
  "Luxurious cabin with real off-road ability", "Reliability record")
C("jeep", "Grand Cherokee L", "SUV", (240, 360), "Petrol", "3.6L V6", 3.6, 293, 353, "8-speed auto", "4WD", 7, "12.0 L/100km", 7.8, 2,
  "Same electrical/air-suspension complaints as Grand Cherokee", "3-row Jeep with premium cabin", "Reliability")

# ---------------- DODGE / RAM / CHRYSLER ----------------
B("dodge", "Dodge", "USA", "HEMI V8 'tick' (lifter/camshaft wear) is a known issue|Older platforms and interiors")
C("dodge", "Durango", "SUV", (180, 265), "Petrol", "3.6L V6 / 5.7L HEMI V8", 5.7, 360, 529, "8-speed auto", "RWD/AWD", 7, "13.5 L/100km", 6.5, 3,
  "5.7 HEMI lifter/camshaft wear ('Hemi tick')|Older platform", "Muscle-car feel in a 7-seater|Can tow a lot", "Thirsty|Dated interior")
B("ram", "Ram", "USA", "Comfortable coil-spring ride|Electrical and air-suspension complaints reported")
C("ram", "1500", "Pickup", (220, 335), "Petrol", "3.0L twin-turbo inline-6 (Hurricane)", 3.0, 420, 636, "8-speed auto", "4WD", 5, "12.5 L/100km", 5.8, 3,
  "New Hurricane I6 replaces 5.7 HEMI V8 — long-term data limited|Air-suspension faults reported", "Best-riding full-size truck|Luxurious cabin", "Price")
B("chrysler", "Chrysler", "USA", "Very small presence in KSA; parts may take time")
C("chrysler", "Pacifica", "Van/MPV", (190, 230), "Petrol", "3.6L V6", 3.6, 287, 355, "9-speed auto", "FWD", 7, "10.5 L/100km", 7.5, 2,
  "9-speed transmission complaints|Electrical issues", "Stow 'n Go seats — very practical", "Reliability", ksa=False)

# ---------------- TESLA / LUCID / RIVIAN ----------------
B("tesla", "Tesla", "USA",
  "Over-the-air updates keep adding features|Panel-gap and paint-finish complaints|Officially launched in KSA in 2025 — service network still small")
C("tesla", "Model 3", "Sedan", (190, 240), "Electric", "Single / dual motor", 0, 283, 420, "Single-speed", "RWD/AWD", 5, "Range ~510–630 km", 6.1, 4,
  "Front suspension control-arm wear reported|Build-quality inconsistencies", "Very low running cost|Great Supercharger network", "Hard ride on rough roads")
C("tesla", "Model Y", "SUV", (200, 260), "Electric", "Single / dual motor", 0, 299, 420, "Single-speed", "RWD/AWD", 5, "Range ~500–600 km", 5.9, 4,
  "Panel gaps and wind noise reported|Firm ride", "Spacious, efficient EV|Fast software updates", "Few service centres")
C("tesla", "Cybertruck", "Pickup", (390, 460), "Electric", "Dual / tri motor", 0, 600, 1000, "Single-speed", "AWD", 5, "Range ~500 km", 4.1, 3,
  "Several recalls (accelerator pedal pad, wiper motor, trim panel)|Very large", "Unique stainless-steel design|Very fast", "Polarising, huge", est=True)
B("lucid", "Lucid", "USA",
  "Cars assembled in King Abdullah Economic City (KAEC), Saudi Arabia|Class-leading range|Early-car software bugs and small service network")
C("lucid", "Air", "Sedan", (300, 560), "Electric", "Single / dual / tri motor", 0, 420, 600, "Single-speed", "RWD/AWD", 5, "Range ~650–830 km", 3.8, 3,
  "Software bugs and screen freezes reported on early cars", "Longest range EV|Luxury cabin", "Few service points")
C("lucid", "Gravity", "SUV", (380, 490), "Electric", "Dual motor", 0, 828, 1229, "Single-speed", "AWD", 7, "Range ~700 km", 3.5, 3,
  "Brand-new model — limited data", "7-seat luxury EV with huge range", "Expensive")
B("rivian", "Rivian", "USA", "Not officially sold in KSA — import only|Early-car software and quality complaints")
C("rivian", "R1S", "SUV", (320, 420), "Electric", "Dual / quad motor", 0, 533, 829, "Single-speed", "AWD", 7, "Range ~520 km", 3.5, 3,
  "Software glitches and early build-quality complaints", "Brilliant adventure EV", "No support in KSA", ksa=False)
C("rivian", "R1T", "Pickup", (310, 410), "Electric", "Dual / quad motor", 0, 533, 829, "Single-speed", "AWD", 5, "Range ~530 km", 3.5, 3,
  "Same early-quality complaints as R1S", "Fast, clever electric pickup", "No support in KSA", ksa=False)
