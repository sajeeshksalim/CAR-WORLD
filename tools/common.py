"""Helpers for writing the CAR WORLD catalogue compactly.

B(id, name, country, issues)        -> brand; issues separated by '|'
C(brand, name, body, (lo, hi), fuel, engine, liters, hp, torque_nm, gearbox, drive,
  seats, economy, accel_0_100, reliability_1_5, problems, pros, cons, ksa=True, est=False, year=2026)
Prices are in thousands of SAR incl. VAT (approximate). est=True means converted from
another market (not a Saudi dealer price). Lists are '|' separated strings.
"""
import re

BODIES = {"Sedan", "SUV", "Pickup", "Hatchback", "Coupe", "Convertible", "Van/MPV", "Wagon"}
FUELS = {"Petrol", "Diesel", "Hybrid", "Plug-in Hybrid", "Electric"}

BRANDS, CARS = [], []

# Full form / meaning of each brand name, shown under the brand.
FULL = {
    "toyota": "Toyota Motor Corporation — named after founder Kiichiro Toyoda",
    "lexus": "Lexus — luxury division of Toyota Motor Corporation",
    "nissan": "Nissan Motor Co. — from 'Nihon Sangyo' (Japan Industries)",
    "infiniti": "Infiniti — luxury division of Nissan",
    "honda": "Honda Motor Co. — named after founder Soichiro Honda",
    "mazda": "Mazda Motor Corporation — after Ahura Mazda and founder Jujiro Matsuda",
    "mitsubishi": "Mitsubishi Motors — 'Mitsubishi' means 'three diamonds'",
    "suzuki": "Suzuki Motor Corporation — named after founder Michio Suzuki",
    "subaru": "Subaru Corporation (formerly Fuji Heavy Industries) — Japanese name of the Pleiades stars",
    "isuzu": "Isuzu Motors — named after the Isuzu River in Japan",
    "hyundai": "Hyundai Motor Company — 'Hyundai' means 'modern'",
    "kia": "Kia Corporation — roughly 'rising from Asia'",
    "genesis": "Genesis — luxury brand of Hyundai Motor Group",
    "ford": "Ford Motor Company — named after founder Henry Ford",
    "lincoln": "Lincoln — luxury brand of Ford, named after Abraham Lincoln",
    "chevrolet": "Chevrolet (Chevy) — General Motors brand, named after Louis Chevrolet",
    "gmc": "GMC — General Motors Truck Company, the truck & SUV brand of General Motors",
    "cadillac": "Cadillac — General Motors luxury brand, named after the founder of Detroit",
    "jeep": "Jeep — Stellantis brand; name thought to come from 'GP' (General Purpose) vehicle",
    "dodge": "Dodge — Stellantis brand, founded by the Dodge brothers",
    "ram": "Ram Trucks — Stellantis truck brand (split from Dodge in 2010)",
    "chrysler": "Chrysler — Stellantis brand, named after Walter P. Chrysler",
    "tesla": "Tesla, Inc. — named after inventor Nikola Tesla",
    "lucid": "Lucid Motors — majority-owned by Saudi PIF; factory in King Abdullah Economic City",
    "rivian": "Rivian Automotive — US electric-vehicle maker",
    "mercedes": "Mercedes-Benz — named after Mercedes Jellinek and Karl Benz",
    "bmw": "Bayerische Motoren Werke — Bavarian Motor Works",
    "audi": "Audi — Latin for 'listen' (translation of founder August Horch's surname)",
    "volkswagen": "Volkswagen — German for 'people's car'",
    "porsche": "Dr. Ing. h.c. F. Porsche AG — named after Ferdinand Porsche",
    "mini": "MINI — British brand owned by BMW Group",
    "landrover": "Land Rover — part of JLR (Jaguar Land Rover), owned by Tata Motors",
    "jaguar": "Jaguar — part of JLR (Jaguar Land Rover), owned by Tata Motors",
    "bentley": "Bentley Motors — named after W.O. Bentley; owned by Volkswagen Group",
    "rollsroyce": "Rolls-Royce Motor Cars — after Charles Rolls & Henry Royce; owned by BMW",
    "astonmartin": "Aston Martin Lagonda — after Aston Hill and Lionel Martin",
    "mclaren": "McLaren Automotive — named after founder Bruce McLaren",
    "ferrari": "Ferrari S.p.A. — named after founder Enzo Ferrari",
    "lamborghini": "Automobili Lamborghini — after Ferruccio Lamborghini; owned by Audi (VW Group)",
    "maserati": "Maserati — founded by the Maserati brothers; Stellantis brand",
    "alfaromeo": "Alfa Romeo — A.L.F.A. (Anonima Lombarda Fabbrica Automobili) + Nicola Romeo",
    "fiat": "FIAT — Fabbrica Italiana Automobili Torino (Italian Automobile Factory of Turin)",
    "peugeot": "Peugeot — named after the Peugeot family; Stellantis brand",
    "renault": "Renault Group — founded by the Renault brothers",
    "citroen": "Citroën — named after André Citroën; Stellantis brand",
    "volvo": "Volvo Cars — Latin for 'I roll'; owned by Geely",
    "skoda": "Škoda Auto — named after Emil Škoda; Volkswagen Group",
    "geely": "Zhejiang Geely Holding Group — 'Geely' means 'auspicious'",
    "changan": "Changan Automobile — 'Chang'an' (eternal peace), old name of Xi'an",
    "chery": "Chery Automobile Co. — Chinese state-backed carmaker",
    "haval": "Haval — SUV brand of GWM (Great Wall Motor)",
    "tank": "TANK — off-road brand of GWM (Great Wall Motor)",
    "gwm": "GWM — Great Wall Motor",
    "byd": "BYD — Build Your Dreams",
    "mg": "MG — Morris Garages (British origin, now owned by China's SAIC Motor)",
    "jetour": "Jetour — SUV brand of Chery Group",
    "hongqi": "Hongqi — 'Red Flag', luxury brand of FAW Group",
    "exeed": "Exeed — premium brand of Chery Group",
    "gac": "GAC Motor — Guangzhou Automobile Group",
    "zeekr": "Zeekr — premium electric brand of Geely",
    "mercury": "Mercury — former Ford Motor Company brand (closed 2011)",
    "baic": "BAIC — Beijing Automotive Industry Holding Co.",
    "maxus": "Maxus — commercial-vehicle brand of China's SAIC Motor (formerly LDV)",
    "ineos": "INEOS Automotive — owned by British chemicals group INEOS",
    "tata": "Tata Motors — part of India's Tata Group",
    "mahindra": "Mahindra & Mahindra — founded by J.C. and K.C. Mahindra",
}


def _split(s):
    return [x.strip() for x in s.split("|") if x.strip()] if s else []


def B(id, name, country, issues=""):
    assert id in FULL, ("missing full name", id)
    BRANDS.append({"id": id, "name": name, "full": FULL[id], "country": country, "issues": _split(issues)})


def F(sign, cause, action, sev="amber"):
    """One warning sign: what you notice -> why -> what to do. sev: red (stop now) / amber (check soon)."""
    assert sev in ("red", "amber"), sev
    return {"sign": sign, "cause": cause, "action": action, "sev": sev}


def C(brand, name, body, price, fuel, engine, liters, hp, nm, trans, drive, seats, eco, accel, rel,
      problems="", pros="", cons="", ksa=True, est=False, year=2026, years=None, used=False, faults=None):
    assert body in BODIES, (name, body)
    assert fuel in FUELS, (name, fuel)
    lo, hi = price
    cid = brand + "-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if used:
        cid += "-" + str(year)
    CARS.append({
        "id": cid, "brand": brand, "name": name, "body": body, "year": year,
        "price": [int(lo * 1000), int(hi * 1000)], "est": est or not ksa or used, "ksa": ksa,
        "used": used, "years": years or "",
        "fuel": fuel, "engine": engine, "liters": liters, "hp": hp, "torque": nm,
        "trans": trans, "drive": drive, "seats": seats, "economy": eco, "accel": accel, "rel": rel,
        "problems": _split(problems), "pros": _split(pros), "cons": _split(cons),
        "faults": list(faults or []),
        "trims": [],
    })
