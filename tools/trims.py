"""Trims / variants for popular models. (name, approx. price in thousand SAR or None, short note)
Search matches trim names without spaces, so 'c200' finds 'C 200'."""

TRIMS = {
    # ---- Mercedes ----
    "mercedes-c-class": [("C 200", 225, "2.0T 204 hp mild hybrid"), ("C 300", 265, "2.0T 258 hp"), ("C 43 AMG", 375, "2.0T 408 hp"), ("C 63 S AMG", 480, "2.0T plug-in hybrid 680 hp")],
    "mercedes-c-class-w205-2021": [("C 200", 60, "used price from"), ("C 300", 75, "used price from"), ("C 43 AMG", 120, ""), ("C 63 AMG", 150, "4.0 V8")],
    "mercedes-c-class-w204-2014": [("C 200", 25, ""), ("C 250", 30, ""), ("C 300", 35, "3.0 V6"), ("C 63 AMG", 55, "6.2 V8")],
    "mercedes-e-class": [("E 200", 300, "2.0T 204 hp"), ("E 300", 340, "2.0T 258 hp"), ("E 450 4MATIC", 400, "3.0 I6 375 hp"), ("E 53 AMG", 480, "")],
    "mercedes-e-class-w213-2023": [("E 200", 80, ""), ("E 300", 100, ""), ("E 350", 115, ""), ("E 450 / E 53", 160, "")],
    "mercedes-e-class-w212-2016": [("E 200", 30, ""), ("E 250", 35, ""), ("E 300 / E 350", 40, "3.5 V6"), ("E 63 AMG", 75, "")],
    "mercedes-s-class": [("S 450", 520, "3.0 I6"), ("S 500 4MATIC", 600, "3.0 I6 429 hp"), ("S 580", 720, "4.0 V8"), ("Maybach S 580 / S 680", 1100, "Ultra-luxury")],
    "mercedes-s-class-w222-2020": [("S 450", 140, ""), ("S 500 / S 560", 180, ""), ("S 63 AMG", 260, ""), ("Maybach S 560", 300, "")],
    "mercedes-gle": [("GLE 450", 360, "3.0 I6"), ("GLE 53 AMG", 450, ""), ("GLE 63 S AMG", 620, "4.0 V8")],
    "mercedes-glc": [("GLC 200", 250, ""), ("GLC 300", 285, ""), ("GLC 43 AMG", 370, "")],
    "mercedes-g-class": [("G 500", 750, "4.0 V8 / I6"), ("G 63 AMG", 900, "4.0 V8 585 hp")],
    "mercedes-a-class-sedan": [("A 200", 165, "1.3T 163 hp"), ("A 35 AMG", 240, "2.0T 306 hp")],
    "mercedes-cla": [("CLA 200", 190, ""), ("CLA 250", 215, ""), ("CLA 45 S AMG", 300, "")],
    # ---- BMW ----
    "bmw-3-series": [("320i", 220, "2.0T 184 hp"), ("330i", 255, "2.0T 255 hp"), ("M340i xDrive", 305, "3.0 I6 382 hp"), ("M3", 420, "3.0 I6 510 hp")],
    "bmw-3-series-f30-2019": [("318i / 320i", 35, ""), ("328i / 330i", 45, ""), ("335i / 340i", 60, "")],
    "bmw-5-series": [("520i", 300, ""), ("530i", 340, ""), ("540i xDrive", 385, ""), ("M5", 650, "V8 plug-in hybrid")],
    "bmw-7-series": [("735i", 520, ""), ("740i", 580, ""), ("760i xDrive", 760, "V8")],
    "bmw-x5": [("xDrive40i", 360, "3.0 I6"), ("M60i", 470, "4.4 V8"), ("X5 M Competition", 620, "")],
    "bmw-x7": [("xDrive40i", 500, ""), ("M60i", 620, "")],
    "bmw-2-series-gran-coupe": [("218 Gran Coupe", 165, "1.5T 156 hp"), ("220 Gran Coupe", 190, "2.0T"), ("M235 xDrive", 265, "2.0T 300 hp AWD")],
    "bmw-2-series-coupe": [("220i Coupe", 205, "2.0T 184 hp"), ("230i Coupe", 235, "2.0T 245 hp"), ("M240i xDrive", 305, "3.0 I6 374 hp")],
    "bmw-m2": [("M2", 360, "473 hp, 8AT or 6MT"), ("M2 CS", 450, "")],
    "bmw-2-series-active-tourer": [("218i Active Tourer", 160, ""), ("220i Active Tourer", 175, "")],
    "bmw-2-series-gran-coupe-f44-2024": [("218i Gran Coupe", 70, "used price from"), ("220i Gran Coupe", 85, ""), ("M235i xDrive", 130, "")],
    "bmw-2-series-coupe-f22-2021": [("220i / 230i Coupe", 45, "used price from"), ("M235i / M240i", 80, ""), ("M2 (F87)", 120, "")],
    # ---- Audi ----
    "audi-a6": [("40 TFSI", 260, ""), ("45 TFSI quattro", 295, ""), ("55 TFSI quattro", 345, "3.0 V6")],
    "audi-q7": [("45 TFSI", 330, ""), ("55 TFSI", 380, ""), ("SQ7", 480, "4.0 V8")],
    "audi-q5": [("40 TFSI", 230, ""), ("45 TFSI", 265, ""), ("SQ5", 320, "")],
    # ---- Toyota / Lexus ----
    "toyota-land-cruiser-300": [("GX", 290, "4.0 V6"), ("GXR", 330, "3.5 twin-turbo"), ("VX", 390, ""), ("VXR", 440, ""), ("GR Sport", 470, "")],
    "toyota-land-cruiser-200-2021": [("GX / GXR V6", 95, "4.0 V6"), ("GXR V8", 140, "4.6 V8"), ("VXR V8", 180, "5.7 V8"), ("VXS", 220, "")],
    "toyota-land-cruiser-prado": [("TX (2.7)", 215, ""), ("TXL (2.4T)", 255, ""), ("VX", 290, ""), ("First Edition", 320, "")],
    "toyota-land-cruiser-prado-150-2023": [("TX", 70, "2.7"), ("TXL", 95, ""), ("VX / VXR", 130, "4.0 V6")],
    "toyota-camry": [("LE", 108, ""), ("SE", 120, ""), ("GLE", 135, ""), ("Grande", 150, "")],
    "toyota-corolla": [("XLI", 85, "1.6"), ("GLI", 98, "2.0"), ("Sport / Elite", 112, "")],
    "toyota-hilux": [("Single cab 2.7", 85, ""), ("Double cab GLX", 110, ""), ("SR5 4.0 V6", 140, ""), ("Adventure / GR Sport", 155, "")],
    "toyota-fortuner": [("EXR 2.7", 135, ""), ("GXR V6", 160, ""), ("VXR V6", 175, ""), ("Legender", 190, "")],
    "toyota-yaris-sedan": [("Y", 62, ""), ("Y Plus", 70, ""), ("Y Plus Top", 76, "")],
    "lexus-lx-600": [("LX 600 Premier", 520, ""), ("LX 600 Luxury", 600, ""), ("LX 600 F Sport", 640, ""), ("LX 600 VIP", 720, "4-seat")],
    "lexus-lx-570-2021": [("LX 570 S", 150, ""), ("LX 570 Platinum", 220, ""), ("LX 570 Black Edition", 300, "")],
    "lexus-es": [("ES 250", 190, ""), ("ES 300h", 210, "hybrid"), ("ES 350 F Sport", 250, "V6")],
    # ---- Nissan / Infiniti ----
    "nissan-patrol": [("XE", 300, "3.8 V6"), ("SE", 330, ""), ("LE", 380, "3.5 twin-turbo"), ("LE Platinum / Titanium", 430, ""), ("NISMO", 460, "")],
    "nissan-patrol-y62-2024": [("XE / SE", 110, "4.0 V6"), ("LE (V8)", 170, "5.6 V8"), ("LE Platinum", 230, ""), ("NISMO", 330, "")],
    "nissan-altima": [("S", 95, ""), ("SV", 105, ""), ("SL", 120, ""), ("SR", 132, "")],
    "nissan-sunny": [("S", 55, ""), ("SV", 62, ""), ("SL", 70, "")],
    # ---- GM ----
    "chevrolet-tahoe": [("LS", 265, "5.3 V8"), ("LT", 300, ""), ("Z71", 330, ""), ("High Country", 385, "6.2 V8")],
    "chevrolet-silverado": [("WT", 165, ""), ("LT", 200, ""), ("Trail Boss", 240, ""), ("High Country / ZR2", 305, "")],
    "gmc-yukon": [("SLE", 300, ""), ("SLT", 340, ""), ("AT4", 370, ""), ("Denali", 400, ""), ("Denali Ultimate", 420, "6.2 V8")],
    "gmc-acadia": [("Elevation", 175, ""), ("AT4", 192, "off-road trim"), ("Denali", 215, "")],
    "gmc-sierra": [("SLE", 175, ""), ("SLT", 230, ""), ("AT4", 270, ""), ("Denali", 300, ""), ("AT4X / Denali Ultimate", 345, "")],
    "cadillac-escalade": [("Luxury", 420, ""), ("Premium Luxury", 460, ""), ("Sport Platinum", 520, ""), ("ESV (long)", 470, ""), ("Escalade-V", 570, "supercharged")],
    # ---- Ford ----
    "ford-explorer": [("XLT", 175, "2.3T"), ("Limited", 205, ""), ("Platinum", 235, ""), ("ST", 265, "3.0 twin-turbo")],
    "ford-f-150": [("XL", 165, ""), ("XLT", 195, ""), ("Lariat", 240, ""), ("Platinum", 280, ""), ("Raptor", 335, "")],
    "ford-expedition": [("XLT", 260, ""), ("Limited", 300, ""), ("King Ranch", 340, ""), ("Platinum", 385, "")],
    # ---- Hyundai / Kia ----
    "hyundai-elantra": [("Smart", 75, ""), ("Comfort", 85, ""), ("Premium", 98, ""), ("N Line", 108, "1.6T")],
    "hyundai-tucson": [("Smart", 100, ""), ("Comfort", 115, ""), ("Premium AWD", 145, "")],
    "hyundai-sonata": [("Smart", 105, ""), ("Comfort", 118, ""), ("N Line", 142, "2.5T")],
    "kia-k5": [("LX", 95, ""), ("EX", 108, ""), ("GT-Line", 120, ""), ("GT", 128, "1.6T")],
    "kia-sportage": [("LX", 95, ""), ("EX", 110, ""), ("GT-Line AWD", 138, "")],
    # ---- Land Rover ----
    "landrover-defender": [("90 P300", 330, ""), ("110 P400", 420, ""), ("130 P400", 470, "8 seats"), ("110 V8 / OCTA", 710, "")],
    "landrover-range-rover": [("SE", 600, ""), ("HSE", 700, ""), ("Autobiography", 850, ""), ("SV", 1050, "")],
    # ---- Porsche ----
    "porsche-911": [("Carrera", 520, ""), ("Carrera S", 600, ""), ("Carrera 4 GTS", 720, ""), ("Turbo S", 1150, "")],
    "porsche-cayenne": [("Cayenne", 430, "3.0 V6"), ("Cayenne S", 520, ""), ("Cayenne GTS", 620, ""), ("Turbo E-Hybrid", 760, "")],
}
