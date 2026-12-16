from common import B, C

CN = "Lots of equipment for the price|Limited long-term reliability data and lower resale than Japanese brands|Fast model changes — check parts availability before buying"

B("geely", "Geely", "China", CN + "|Parent company of Volvo, so engineering is improving fast")
C("geely", "Emgrand", "Sedan", (55, 70), "Petrol", "1.5L 4-cyl", 1.5, 122, 147, "CVT", "FWD", 5, "6.0 L/100km", 11.5, 3,
  "Resale weak", "Cheap, roomy, well equipped", "Basic driving feel")
C("geely", "Coolray", "SUV", (70, 92), "Petrol", "1.5L turbo 3-cyl", 1.5, 174, 255, "7-speed DCT", "FWD", 5, "6.5 L/100km", 7.9, 3,
  "DCT judder in traffic", "Peppy and fun", "Small rear")
C("geely", "Okavango", "SUV", (90, 112), "Petrol", "1.5L turbo mild hybrid", 1.5, 181, 300, "7-speed DCT", "FWD", 7, "7.0 L/100km", 9.0, 3,
  "Third row tight", "Affordable 7-seater", "Resale")
C("geely", "Starray", "SUV", (95, 122), "Petrol", "2.0L turbo 4-cyl", 2.0, 218, 325, "7-speed DCT", "FWD/AWD", 5, "7.5 L/100km", 7.5, 3,
  "New model", "Modern tech and space", "Resale")
C("geely", "Monjaro", "SUV", (130, 168), "Petrol", "2.0L turbo 4-cyl (Volvo-derived)", 2.0, 238, 350, "8-speed auto", "AWD", 5, "8.0 L/100km", 7.7, 3,
  "Limited long-term data", "Luxury feel for mid-range price", "Resale")
C("geely", "Tugella", "SUV", (120, 148), "Petrol", "2.0L turbo 4-cyl", 2.0, 238, 350, "8-speed auto", "AWD", 5, "8.0 L/100km", 6.9, 3,
  "Coupe roof cuts headroom", "Sporty coupe-SUV", "Resale")

B("changan", "Changan", "China", CN + "|Fast-growing dealer network in KSA")
C("changan", "Alsvin", "Sedan", (45, 58), "Petrol", "1.5L 4-cyl", 1.5, 107, 145, "7-speed DCT", "FWD", 5, "5.9 L/100km", 12.0, 3,
  "Basic build", "Very affordable", "Resale")
C("changan", "Eado Plus", "Sedan", (60, 76), "Petrol", "1.4L turbo 4-cyl", 1.4, 158, 260, "7-speed DCT", "FWD", 5, "6.3 L/100km", 9.5, 3,
  "DCT hesitation", "Good space and features", "Resale")
C("changan", "CS35 Plus", "SUV", (60, 76), "Petrol", "1.4L turbo 4-cyl", 1.4, 158, 260, "7-speed DCT", "FWD", 5, "6.8 L/100km", 9.8, 3,
  "Small boot", "Cheap compact SUV", "Resale")
C("changan", "CS75 Plus", "SUV", (85, 108), "Petrol", "1.5L / 2.0L turbo", 2.0, 230, 360, "8-speed auto", "FWD", 5, "7.8 L/100km", 8.5, 3,
  "Infotainment glitches", "Big, well-equipped SUV", "Resale")
C("changan", "UNI-T", "SUV", (95, 118), "Petrol", "1.5L / 2.0L turbo", 1.5, 178, 300, "7-speed DCT", "FWD", 5, "7.0 L/100km", 8.5, 3,
  "DCT judder", "Futuristic design", "Resale")
C("changan", "UNI-K", "SUV", (120, 148), "Petrol", "2.0L turbo 4-cyl", 2.0, 230, 390, "8-speed auto", "FWD/AWD", 5, "8.5 L/100km", 7.8, 3,
  "Limited data", "Spacious premium feel", "Resale")
C("changan", "Hunter", "Pickup", (100, 122), "Petrol", "2.0L turbo 4-cyl", 2.0, 220, 360, "8-speed auto", "4WD", 5, "10.5 L/100km", 9.5, 3,
  "Limited data", "Well-equipped pickup", "Resale")

B("chery", "Chery", "China", CN + "|Long engine warranties (often 7+ years) offered in KSA")
C("chery", "Arrizo 6", "Sedan", (60, 76), "Petrol", "1.5L turbo 4-cyl", 1.5, 145, 210, "CVT / DCT", "FWD", 5, "6.2 L/100km", 9.5, 3,
  "Resale weak", "Sporty looks, good value", "Resale")
C("chery", "Tiggo 4 Pro", "SUV", (60, 74), "Petrol", "1.5L turbo 4-cyl", 1.5, 145, 210, "CVT", "FWD", 5, "6.6 L/100km", 10.0, 3,
  "Software glitches", "Cheap, well-equipped", "Resale")
C("chery", "Tiggo 7 Pro", "SUV", (80, 102), "Petrol", "1.6L turbo 4-cyl", 1.6, 194, 290, "7-speed DCT", "FWD", 5, "7.3 L/100km", 8.5, 3,
  "DCT low-speed judder", "Good value mid-size SUV", "Resale")
C("chery", "Tiggo 8 Pro", "SUV", (105, 138), "Petrol", "2.0L turbo 4-cyl", 2.0, 251, 390, "7-speed DCT", "FWD", 7, "8.0 L/100km", 8.0, 3,
  "Third row small", "Powerful, loaded 7-seater", "Resale")
C("chery", "Tiggo 9", "SUV", (145, 178), "Petrol", "2.0L turbo 4-cyl", 2.0, 251, 390, "7-speed DCT", "AWD", 7, "8.5 L/100km", 8.0, 3,
  "New model", "Flagship with luxury features", "Resale")

B("haval", "Haval", "China", CN + "|7-speed dual-clutch: low-speed judder complaints on some models")
C("haval", "Jolion", "SUV", (65, 86), "Petrol", "1.5L turbo 4-cyl", 1.5, 150, 210, "7-speed DCT", "FWD", 5, "6.8 L/100km", 9.8, 3,
  "DCT judder", "Spacious compact SUV", "Resale")
C("haval", "H6", "SUV", (90, 122), "Petrol", "2.0L / 1.5L turbo", 2.0, 201, 320, "7-speed DCT", "FWD/AWD", 5, "7.5 L/100km", 8.5, 3,
  "DCT low-speed judder|Lane-keep assist intrusive", "Loaded with tech|Good space", "Resale")
C("haval", "Dargo", "SUV", (95, 122), "Petrol", "2.0L turbo 4-cyl", 2.0, 211, 325, "7-speed DCT", "FWD/AWD", 5, "8.0 L/100km", 8.5, 3,
  "DCT judder", "Boxy, rugged style", "Resale")
C("haval", "H9", "SUV", (140, 168), "Petrol", "2.0L turbo 4-cyl", 2.0, 218, 380, "8-speed auto", "4WD", 7, "11.0 L/100km", 9.5, 3,
  "Thirsty for a 4-cyl", "Body-on-frame 7-seater at low price", "Resale")
B("tank", "TANK", "China", "Body-on-frame toughness at a lower price than Land Cruiser/Prado|Long-term durability in Gulf heat still being proven|Thirsty")
C("tank", "Tank 300", "SUV", (155, 188), "Petrol", "2.0L turbo 4-cyl", 2.0, 248, 380, "9-speed auto", "4WD", 5, "11.5 L/100km", 9.5, 3,
  "Software glitches reported", "Retro off-roader with locking diffs", "Resale")
C("tank", "Tank 500", "SUV", (205, 248), "Petrol", "3.0L twin-turbo V6", 3.0, 349, 500, "9-speed auto", "4WD", 7, "12.5 L/100km", 8.0, 3,
  "Limited data", "Luxurious Prado rival for less", "Resale")
B("gwm", "GWM", "China", "Pickups with strong value|Resale still developing")
C("gwm", "Poer", "Pickup", (95, 128), "Petrol", "2.0L turbo 4-cyl", 2.0, 218, 360, "8-speed auto", "4WD", 5, "10.5 L/100km", 10.0, 3,
  "Limited data", "Comfortable, well-equipped pickup", "Resale")

B("byd", "BYD", "China",
  "World's largest EV and plug-in hybrid maker; Blade battery is robust|Fairly new in KSA — service network and resale still developing")
C("byd", "Atto 3", "SUV", (125, 152), "Electric", "Single motor, 60 kWh", 0, 201, 310, "Single-speed", "FWD", 5, "Range ~420 km", 7.3, 3,
  "Quirky interior design; range drops in heat", "Affordable EV", "Few chargers")
C("byd", "Seal", "Sedan", (160, 212), "Electric", "Single / dual motor, 82 kWh", 0, 530, 670, "Single-speed", "RWD/AWD", 5, "Range ~520–570 km", 3.8, 3,
  "Limited service network", "Very fast and efficient", "Resale")
C("byd", "Han", "Sedan", (190, 225), "Electric", "Dual motor, 85 kWh", 0, 509, 680, "Single-speed", "AWD", 5, "Range ~520 km", 3.9, 3,
  "Limited data", "Luxurious, fast EV sedan", "Resale")
C("byd", "Seal U DM-i", "SUV", (140, 172), "Plug-in Hybrid", "1.5L plug-in hybrid", 1.5, 321, 550, "e-CVT", "FWD/AWD", 5, "~1.5 L/100km (charged)", 5.9, 3,
  "Needs charging to get best economy", "Huge combined range", "Resale")
C("byd", "Shark 6", "Pickup", (190, 225), "Plug-in Hybrid", "1.5L turbo plug-in hybrid", 1.5, 430, 650, "e-CVT", "AWD", 5, "Mixed — PHEV", 5.7, 3,
  "New model", "Powerful, economical pickup", "Resale")

B("mg", "MG", "China",
  "Very affordable with long warranty|Fast depreciation; basic interiors on cheaper models|Dual-clutch low-speed judder complaints on some models")
C("mg", "MG5", "Sedan", (50, 63), "Petrol", "1.5L 4-cyl", 1.5, 112, 150, "CVT", "FWD", 5, "6.0 L/100km", 12.0, 3,
  "Basic build", "Cheap and roomy", "Resale")
C("mg", "MG GT", "Sedan", (60, 72), "Petrol", "1.5L turbo 4-cyl", 1.5, 170, 250, "7-speed DCT", "FWD", 5, "6.5 L/100km", 8.5, 3,
  "DCT judder", "Sporty looks", "Resale")
C("mg", "MG7", "Sedan", (95, 128), "Petrol", "2.0L turbo 4-cyl", 2.0, 261, 405, "9-speed auto", "FWD", 5, "7.5 L/100km", 6.5, 3,
  "Limited data", "Fast, stylish fastback", "Resale")
C("mg", "ZS", "SUV", (60, 76), "Petrol", "1.5L 4-cyl", 1.5, 112, 150, "CVT", "FWD", 5, "6.6 L/100km", 12.5, 3,
  "Slow", "Cheap compact SUV", "Resale")
C("mg", "HS", "SUV", (90, 112), "Petrol", "1.5L / 2.0L turbo", 2.0, 228, 360, "7-speed DCT", "FWD", 5, "7.8 L/100km", 7.5, 3,
  "DCT judder", "Well-equipped, roomy", "Resale")
C("mg", "RX9", "SUV", (135, 162), "Petrol", "2.0L turbo 4-cyl", 2.0, 228, 360, "8-speed auto", "FWD", 7, "8.5 L/100km", 8.5, 3,
  "Limited data", "Large 7-seater at low price", "Resale")

B("jetour", "Jetour", "China", "Very fast-growing brand in KSA with strong value|Limited long-term data; resale still developing")
C("jetour", "X70 Plus", "SUV", (75, 96), "Petrol", "1.5L turbo 4-cyl", 1.5, 154, 230, "7-speed DCT", "FWD", 7, "7.5 L/100km", 10.5, 3,
  "Third row cramped", "Cheap 7-seater", "Resale")
C("jetour", "Dashing", "SUV", (85, 112), "Petrol", "1.6L turbo 4-cyl", 1.6, 194, 290, "7-speed DCT", "FWD", 5, "7.2 L/100km", 8.5, 3,
  "DCT judder", "Striking design", "Resale")
C("jetour", "X90 Plus", "SUV", (105, 128), "Petrol", "1.6L / 2.0L turbo", 2.0, 251, 390, "7-speed DCT", "FWD", 7, "8.2 L/100km", 8.0, 3,
  "Limited data", "Large 7-seater", "Resale")
C("jetour", "T2", "SUV", (135, 162), "Petrol", "2.0L turbo 4-cyl", 2.0, 251, 390, "7-speed DCT", "4WD", 5, "9.5 L/100km", 8.0, 3,
  "New model", "Boxy off-road style, popular in KSA", "Resale")

B("hongqi", "Hongqi", "China", "Chinese luxury with lavish interiors|Small dealer network; weak resale")
C("hongqi", "H5", "Sedan", (95, 122), "Petrol", "1.5L / 2.0L turbo", 2.0, 224, 340, "8-speed auto", "FWD", 5, "7.0 L/100km", 8.0, 3,
  "Resale", "Luxury feel for less", "Brand awareness")
C("hongqi", "HS5", "SUV", (125, 158), "Petrol", "2.0L turbo 4-cyl", 2.0, 252, 380, "8-speed auto", "AWD", 5, "8.5 L/100km", 7.5, 3,
  "Limited data", "Plush cabin", "Resale")
C("hongqi", "H9", "Sedan", (230, 315), "Petrol", "2.0L turbo / 3.0L V6", 2.0, 252, 380, "7-speed DCT", "RWD", 5, "8.5 L/100km", 7.8, 3,
  "Depreciation", "Grand luxury sedan for the price", "Resale")
B("exeed", "Exeed", "China", "Premium Chery brand with lots of tech|Resale still developing")
C("exeed", "RX", "SUV", (145, 178), "Petrol", "2.0L turbo 4-cyl", 2.0, 261, 400, "7-speed DCT", "AWD", 5, "8.3 L/100km", 7.5, 3,
  "Limited data", "Premium feel, strong engine", "Resale")
C("exeed", "VX", "SUV", (165, 198), "Petrol", "2.0L turbo 4-cyl", 2.0, 261, 400, "7-speed DCT", "AWD", 7, "8.8 L/100km", 7.8, 3,
  "Limited data", "Roomy 7-seat luxury", "Resale")
B("gac", "GAC", "China", CN)
C("gac", "Empow", "Sedan", (90, 108), "Petrol", "1.5L turbo 4-cyl", 1.5, 177, 270, "7-speed DCT", "FWD", 5, "6.5 L/100km", 7.5, 3,
  "Resale", "Sporty sedan", "Resale")
C("gac", "GS3 Emzoom", "SUV", (65, 82), "Petrol", "1.5L turbo 4-cyl", 1.5, 177, 270, "7-speed DCT", "FWD", 5, "6.5 L/100km", 8.5, 3,
  "DCT judder", "Fun compact SUV", "Resale")
C("gac", "GS8", "SUV", (140, 178), "Petrol", "2.0L turbo 4-cyl", 2.0, 248, 400, "8-speed auto", "AWD", 7, "9.0 L/100km", 8.0, 3,
  "Limited data", "Big 7-seater", "Resale")
C("gac", "GN8", "Van/MPV", (175, 205), "Petrol", "2.0L turbo 4-cyl", 2.0, 248, 400, "8-speed auto", "FWD", 7, "8.5 L/100km", 9.5, 3,
  "Limited data", "Luxury MPV with captain chairs", "Resale")
B("zeekr", "Zeekr", "China", "Premium EVs from Geely group|Limited support in KSA")
C("zeekr", "001", "Wagon", (230, 285), "Electric", "Dual motor, 100 kWh", 0, 544, 686, "Single-speed", "AWD", 5, "Range ~620 km", 3.8, 3,
  "Software glitches reported", "Fast, long-range shooting brake", "Limited support", est=True)

# ---------------- INDIA ----------------
B("tata", "Tata", "India", "Strong Global NCAP safety ratings on newer models|Not officially sold in KSA — estimate only")
C("tata", "Nexon", "SUV", (40, 58), "Petrol", "1.2L turbo 3-cyl", 1.2, 118, 170, "6-speed AMT / DCT", "FWD", 5, "6.5 L/100km", 11.5, 3,
  "Some electrical glitches reported", "5-star safety at low price", "Not sold in KSA", ksa=False)
C("tata", "Harrier", "SUV", (60, 85), "Diesel", "2.0L turbo-diesel", 2.0, 168, 350, "6-speed auto", "FWD", 5, "6.0 L/100km", 10.5, 3,
  "Infotainment glitches", "Strong road presence, safe", "Not sold in KSA", ksa=False)
B("mahindra", "Mahindra", "India", "Rugged SUVs at low prices|Not officially sold in KSA — estimate only")
C("mahindra", "Thar", "SUV", (45, 72), "Diesel", "2.2L turbo-diesel", 2.2, 130, 300, "6-speed auto", "4WD", 4, "8.0 L/100km", 12.0, 3,
  "Rough ride", "Cheap Jeep-style off-roader", "Not sold in KSA", ksa=False)
C("mahindra", "Scorpio-N", "SUV", (55, 80), "Diesel", "2.2L turbo-diesel", 2.2, 172, 400, "6-speed auto", "RWD/4WD", 7, "8.5 L/100km", 11.0, 3,
  "Body roll", "Tough ladder-frame 7-seater", "Not sold in KSA", ksa=False)
C("mahindra", "XUV700", "SUV", (60, 88), "Petrol", "2.0L turbo 4-cyl", 2.0, 197, 380, "6-speed auto", "FWD/AWD", 7, "8.5 L/100km", 9.5, 3,
  "Early-car software glitches", "Loaded with features", "Not sold in KSA", ksa=False)
