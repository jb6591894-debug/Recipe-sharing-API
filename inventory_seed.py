from sqlalchemy.orm import Session

from models import Brand, Vehicle


STARTER_VEHICLES = [
    {
        "brand": "BYD",
        "model": "e2",
        "year": 2024,
        "trim": "HONOR Luxury Edition",
        "category": "Hatchback",
        "powertrain": "Battery electric (BEV)",
        "availability": "available",
        "description": (
            "2024 China-market BYD e2. Published figures match the 2024 e2 Luxury "
            "trim; confirm local HONOR trim naming and equipment with the dealer."
        ),
        "specifications": {
            "Model / trim match": "2024 e2 Luxury; local HONOR trim naming needs confirmation",
            "Body style / doors": "Hatchback / 5 doors",
            "Seating": "5",
            "Motor / drive": "Single front permanent-magnet synchronous motor; front-wheel drive",
            "Peak motor power / torque": "70 kW (94 hp) / 180 Nm",
            "Battery": "43.2 kWh LFP; BYD cells",
            "CLTC range": "405 km",
            "Energy consumption": "10.3 kWh/100 km",
            "Charging": "DC 30-80% in 30 minutes; AC approximately 9 hours (source-listed)",
            "Maximum speed / acceleration": "130 km/h / 0-50 km/h in 4.9 seconds",
            "Dimensions (L x W x H)": "4,260 x 1,760 x 1,530 mm",
            "Wheelbase": "2,610 mm",
            "Curb / gross weight": "1,340 / 1,715 kg",
            "Tyres": "205/60 R16",
            "Suspension": "MacPherson independent front; torsion beam rear",
            "Brakes": "Ventilated front discs; rear discs",
            "Cabin displays": "12.8-inch rotating touchscreen; 8.8-inch LCD instrument display",
            "Safety": "ABS, EBD, traction control, stability control, rear parking sensors, rear-view camera, ISOFIX",
            "Battery warranty (source listing)": "First owner: unlimited years/mileage",
            "Specification basis": "China-market 2024 Luxury trim; figures may differ by market",
            "Source": "https://data.carnewschina.com/database/byd/byd-e2/2024/params",
        },
    },
    {
        "brand": "BYD",
        "model": "Yuan UP",
        "year": 2025,
        "trim": "Intelligent Driver Edition 401KM Leader",
        "category": "SUV",
        "powertrain": "Battery electric (BEV)",
        "availability": "available",
        "description": (
            "2025 China-market BYD Yuan UP Intelligent Driver Edition, 401KM Leader "
            "trim. Other trims can have different equipment."
        ),
        "specifications": {
            "Body style / doors": "SUV / 5 doors",
            "Seating / layout": "5 / 2+3",
            "Motor / drive": "Single front permanent-magnet synchronous motor; front-wheel drive",
            "Peak motor power / torque": "130 kW (174 hp) / 290 Nm",
            "Battery": "45.1 kWh LFP Blade Battery; FinDreams cells",
            "CLTC range": "401 km",
            "Energy consumption": "12.2 kWh/100 km",
            "Peak DC charging power / charge time": "65 kW / 30-80% in 30 minutes",
            "Maximum speed / acceleration": "160 km/h / 0-100 km/h in 7.9 seconds",
            "Dimensions (L x W x H)": "4,310 x 1,830 x 1,675 mm",
            "Wheelbase": "2,620 mm",
            "Curb / gross weight": "1,540 / 1,915 kg",
            "Luggage capacity": "Up to 1,320 L (source listing)",
            "Tyres": "215/65 R16",
            "Suspension": "MacPherson independent front; torsion beam rear",
            "Cabin displays": "12.8-inch central display; 8.8-inch instrument display",
            "Driver assistance": "DiPilot, Level 2; NVIDIA DRIVE Orin N (84 TOPS)",
            "Sensors": "12 surround-view cameras, 12 ultrasonic radars, 5 millimeter-wave radars (source listing)",
            "Other equipment": "Heat pump, 5G connectivity, wireless charging, 6 speakers",
            "Battery warranty (source listing)": "First owner: unlimited years/mileage",
            "Specification basis": "China-market 401KM Leader trim",
            "Source": "https://data.carnewschina.com/database/byd/byd-yuan-up/2025/401km-130kw-94800-26573",
        },
    },
    {
        "brand": "Mazda",
        "model": "EZ-60",
        "year": 2025,
        "trim": "Range-Extended 200 Pro",
        "category": "SUV",
        "powertrain": "Range-extended electric (EREV)",
        "availability": "available",
        "description": (
            "The requested 'Mazda E06 200 Pro' appears to match the 2025 Mazda EZ-60 "
            "Range-Extended 200 Pro. Confirm the model designation and local-market "
            "version. The source lists both a 200 km manufacturer CLTC figure and a "
            "separate 160 km range figure."
        ),
        "specifications": {
            "Model identification": "2025 Mazda EZ-60 Range-Extended 200 Pro; confirm requested E06 name",
            "Body style / doors": "SUV / 5 doors",
            "Seating / layout": "5 / 2+3",
            "Powertrain / drive": "Single-motor EREV; rear-wheel drive",
            "Rear motor power / torque": "190 kW (255 hp) / 290 Nm",
            "Battery": "31.7 kWh LFP; Chang'an Times cells",
            "Manufacturer CLTC electric range": "200 km",
            "Other source range figures": "160 km listed separately as general CLTC and WLTC range",
            "Range note": "Source reports both 200 km manufacturer CLTC and 160 km general/WLTC figures; confirm local homologation",
            "Range extender engine": "4-cylinder, CM469NE1; 72 kW, 125 Nm; naturally aspirated; 92 RON fuel",
            "Fuel tank": "45 L",
            "Maximum speed / energy consumption": "185 km/h / 17.5 kWh/100 km (source listing)",
            "Dimensions (L x W x H)": "4,850 x 1,935 x 1,620 mm",
            "Wheelbase": "2,902 mm",
            "Curb / gross weight": "2,048 / 2,590 kg",
            "Luggage capacity": "549-2,036 L",
            "Tyres": "235/55 R19",
            "Suspension": "MacPherson strut independent front; multi-link independent rear",
            "Driver assistance": "E-ZERO Boundless Intelligent Navigation; Level 2 (source listing)",
            "Cabin / comfort": "26.4-inch central display; AR head-up display; 8 speakers; 2-zone climate control",
            "Specification basis": "China-market Range-Extended 200 Pro; range figures need market confirmation",
            "Source": "https://data.carnewschina.com/database/mazda/mazda-ez-60/2025/160km-190kw-124900-34052",
        },
    },
    {
        "brand": "Geely",
        "model": "Galaxy M9",
        "year": 2025,
        "trim": "PHEV (configuration-dependent)",
        "category": "SUV",
        "powertrain": "Plug-in hybrid (PHEV)",
        "availability": "available",
        "description": (
            "2025 Geely Galaxy M9 six-seat plug-in hybrid. Trim, battery, range and "
            "equipment vary; these specifications combine disclosed options and are "
            "not a single-trim specification."
        ),
        "specifications": {
            "Body style": "Large SUV",
            "Seating / layout": "6 / 2+2+2",
            "Powertrain": "Geely NordThor/Leishen AI Hybrid 2.0 EM-P plug-in hybrid",
            "Petrol engine": "1.5-litre turbocharged, 120 kW (161 hp); BHE15-CFZ",
            "Battery options": "18.4 or 41.46 kWh LFP (CATL)",
            "Electric range by battery (WLTC)": "85 km (18.4 kWh); 170 or 185 km (41.46 kWh configurations)",
            "Lowest WLTC fuel consumption": "5.6 L/100 km (source-reported lowest figure)",
            "Claimed combined range / acceleration": "1,500 km / 0-100 km/h in 4.5 seconds (configuration-dependent claims)",
            "Dimensions (L x W x H)": "5,205 x 1,999 x 1,800 mm",
            "Wheelbase": "3,030 mm",
            "Approach / departure angles": "19 / 17 degrees",
            "Declared curb weights": "2,180, 2,400, or 2,530 kg by configuration",
            "Tyre options": "255/50 R20 or 265/45 R21",
            "Driver assistance": "G-Pilot H5; roof-mounted lidar reported",
            "Cabin displays": "12.3-inch instrument panel, 14.6-inch central screen, 12.3-inch passenger screen; HUD",
            "Specification basis": "2025 China-market model; values are configuration-dependent",
            "Source": "https://carnewschina.com/2025/06/20/geely-galaxy-m9-flagship-suv-key-specs-revealed-by-chinese-miit/",
        },
    },
    {
        "brand": "Nissan",
        "model": "NX8",
        "year": 2026,
        "trim": "China-market trim range (not one trim)",
        "category": "SUV",
        "powertrain": "Battery electric / range-extended (trim-dependent)",
        "availability": "on request",
        "description": (
            "The Nissan NX8 source lists a 2026 China-market model with BEV and "
            "range-extended trims. This is a model-range listing, not a claim that "
            "one specific configuration is in stock."
        ),
        "specifications": {
            "Model year note": "Source identifies a 2026 model launched April 2026",
            "Body style / doors": "SUV / 5 doors",
            "Seating": "5",
            "Available powertrains": "BEV and EREV; all listed configurations are rear-wheel drive",
            "BEV CLTC ranges": "580, 630, or 650 km by trim",
            "EREV manufacturer CLTC electric ranges": "150 or 310 km by trim",
            "EREV combined CLTC range": "1,320 or 1,450 km (source-listed configurations)",
            "Battery options": "BEV: 73 or 81 kWh LFP; EREV: 20.3, 21.1, or 43.2 kWh LFP",
            "Electric motor options": "195, 215, or 250 kW; 310 Nm; single rear motor",
            "EREV engine": "1.5-litre turbocharged 4-cylinder, 109 kW, 225 Nm",
            "Maximum speed / acceleration": "180 km/h / 0-100 km/h in 6.7-7.6 seconds by trim",
            "Energy consumption": "BEV: 14.4-14.9; EREV: 16.9-19.3 kWh/100 km (source-listed)",
            "Dimensions (L x W x H)": "4,870 x 1,920 x 1,680 mm",
            "Wheelbase": "2,917 mm",
            "Curb weight": "2,035-2,245 kg by configuration",
            "Luggage capacity": "748 or 773 L; BEV front trunk 95 L on listed trims",
            "Driver assistance": "Dongfeng Nissan; some trims list Dongfeng Nissan x Momenta and lidar",
            "Specification basis": "Range-of-trims summary. Confirm exact trim, battery, range and equipment",
            "Source": "https://data.carnewschina.com/database/nissan/nissan-nx8/2026/params",
        },
    },
    {
        "brand": "XPeng",
        "model": "G9",
        "year": 2025,
        "trim": "625 LR Max",
        "category": "SUV",
        "powertrain": "Battery electric (BEV)",
        "availability": "available",
        "description": (
            "2025 China-market XPeng G9 625 LR Max. This is one specific trim; "
            "other G9 trims have different battery, range and drive configurations."
        ),
        "specifications": {
            "Body style / doors": "SUV / 5 doors",
            "Seating / layout": "5 / 2+3",
            "Motor / drive": "Single permanent-magnet synchronous rear motor; rear-wheel drive",
            "Peak motor power / torque": "258 kW (346 hp) / 465 Nm",
            "Acceleration / maximum speed": "0-100 km/h in 6.6 seconds / 200 km/h",
            "Battery": "79 kWh LFP; CALB cells",
            "CLTC range": "625 km",
            "Energy consumption": "13.9 kWh/100 km",
            "DC charging": "30-80% in approximately 12 minutes; 445 kW peak (source listing)",
            "Dimensions (L x W x H)": "4,891 x 1,937 x 1,670 mm",
            "Wheelbase": "2,998 mm",
            "Curb / gross weight": "2,196 / 2,611 kg",
            "Luggage capacity": "754-1,795 L; 71 L front trunk",
            "Tyres": "255/50 R20",
            "Suspension": "Double-wishbone independent front; multi-link independent rear",
            "Driver assistance": "XNGP, Level 2; 2 NVIDIA DRIVE Orin X chips (source listing)",
            "Cabin displays / audio": "15-inch centre and passenger screens; 10.2-inch instrument display; 20 speakers",
            "Other equipment": "5G connectivity, heat pump, panoramic non-opening roof",
            "Battery warranty (source listing)": "8 years or 160,000 km",
            "Specification basis": "China-market 2025 625 LR Max; verify imported-market specification",
            "Source": "https://data.carnewschina.com/database/xpeng/xpeng-g9/2025/625km-258kw-248800-26958",
        },
    },
    {
        "brand": "Deepal",
        "model": "S07",
        "year": 2025,
        "trim": "520Max Smart Drive AD PRO Edition",
        "category": "SUV",
        "powertrain": "Battery electric (BEV)",
        "availability": "available",
        "description": (
            "2025 China-market Deepal S07 520Max Smart Drive AD PRO Edition. Other "
            "S07 versions have different range, battery and equipment."
        ),
        "specifications": {
            "Body style / doors": "SUV / 5 doors",
            "Seating / layout": "5 / 2+3",
            "Motor / drive": "Single permanent-magnet synchronous rear motor; rear-wheel drive",
            "Peak motor power / torque": "190 kW (255 hp) / 320 Nm",
            "Acceleration / maximum speed": "0-100 km/h in 7.6 seconds / 180 km/h",
            "Battery": "68.8 kWh LFP Admiralty Battery; CATL cells",
            "CLTC range": "520 km",
            "Energy consumption": "14.5 kWh/100 km",
            "DC charging": "30-80% in approximately 15 minutes (source listing)",
            "Dimensions (L x W x H)": "4,750 x 1,930 x 1,625 mm",
            "Wheelbase": "2,900 mm",
            "Curb / gross weight": "1,975 / 2,455 kg",
            "Luggage capacity": "570-1,510 L; 125 L front trunk",
            "Tyres": "235/55 R19",
            "Suspension": "MacPherson independent front; multi-link independent rear",
            "Driver assistance": "Deepal AD PRO; Level 2 (source listing)",
            "Cabin displays": "15.6-inch 2.5K rotatable central screen; 55-inch AR HUD",
            "Other equipment": "14 speakers, panoramic roof, wireless charging, 4G connectivity",
            "Battery warranty (source listing)": "Unlimited years/mileage for first owner",
            "Specification basis": "China-market 2025 520Max AD PRO Edition; verify imported-market specification",
            "Source": "https://data.carnewschina.com/database/deepal/deepal-s07/2025/520km-190kw-0-26512",
        },
    },
]

VEHICLE_PHOTOS = {
    ("BYD", "e2"): {
        "image": "/static/images/vehicles/byd-e2-front.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:BYD_E2_2023_White_in_Kyiv_Ukraine_L.Riker_front_side.jpg",
        "credit": "Strilets; CC0 1.0 (attribution not required)",
        "license": "CC0 1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "previous_image": "/static/images/vehicles/byd-e2.jpg",
        "previous_source": "https://commons.wikimedia.org/wiki/File:BYD_e2_facelift_004.jpg",
    },
    ("BYD", "Yuan UP"): {
        "image": "/static/images/vehicles/byd-yuan-up-front.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:BYD_Yuan_Up_004.jpg",
        "credit": "JustAnotherCarDesigner; CC0 1.0 (attribution not required)",
        "license": "CC0 1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "previous_image": "/static/images/vehicles/byd-yuan-up.jpg",
        "previous_source": "https://commons.wikimedia.org/wiki/File:BYD_Yuan_Up_001.jpg",
    },
    ("Mazda", "EZ-60"): {
        "image": "/static/images/vehicles/mazda-ez-60.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:Mazda_EZ-60_004.jpg",
        "credit": "Wikimedia Commons contributor; CC0 1.0 (attribution not required)",
        "license": "CC0 1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
    ("Geely", "Galaxy M9"): {
        "image": "/static/images/vehicles/geely-galaxy-m9.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:Geely_Galaxy_M9_001.jpg",
        "credit": "Wikimedia Commons contributor; CC0 1.0 (attribution not required)",
        "license": "CC0 1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
    ("Nissan", "NX8"): {
        "image": "/static/images/vehicles/nissan-nx8.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:Nissan_NX8_001.jpg",
        "credit": "Wikimedia Commons contributor; CC0 1.0 (attribution not required)",
        "license": "CC0 1.0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    },
    ("XPeng", "G9"): {
        "image": "/static/images/vehicles/xpeng-g9.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:XPeng_G9_(2025)_IAA_2025_DSC_1805.jpg",
        "credit": "Alexander-93; image unchanged; CC BY-SA 4.0",
        "license": "CC BY-SA 4.0",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
    },
    ("Deepal", "S07"): {
        "image": "/static/images/vehicles/deepal-s07-front.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:2025_Deepal_S07.jpg",
        "credit": "Chanokchon; CC BY-SA 4.0",
        "license": "CC BY-SA 4.0",
        "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "previous_image": "/static/images/vehicles/deepal-s07.jpg",
        "previous_source": "https://commons.wikimedia.org/wiki/File:Deepal_S07_IAA_2025_DSC_1897.jpg",
    },
}

REPLACED_GALLERY_SOURCES = {
    ("BYD", "Yuan UP"): {
        "https://commons.wikimedia.org/wiki/File:BYD_Yuan_Up_001.jpg",
    },
    ("Geely", "Galaxy M9"): {
        "https://commons.wikimedia.org/wiki/File:Geely_Galaxy_M9_010.jpg",
    },
    ("Deepal", "S07"): {
        "https://commons.wikimedia.org/wiki/File:Shenlan_S7_016.jpg",
    },
}

VEHICLE_GALLERIES = {
    ("BYD", "e2"): [
        {
            "src": "/static/images/vehicles/byd-e2-front.jpg",
            "kind": "front",
            "view": "Front three-quarter view (2023 model reference)",
            "alt": "Front three-quarter view of a white BYD E2.",
            "source": "https://commons.wikimedia.org/wiki/File:BYD_E2_2023_White_in_Kyiv_Ukraine_L.Riker_front_side.jpg",
            "credit": "Strilets",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/byd-e2-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view (2023 model reference)",
            "alt": "Side and rear three-quarter view of a white BYD E2.",
            "source": "https://commons.wikimedia.org/wiki/File:BYD_E2_2023_White_in_Kyiv_Ukraine_L.Riker_rear_side.jpg",
            "credit": "Strilets",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
    ],
    ("BYD", "Yuan UP"): [
        {
            "src": "/static/images/vehicles/byd-yuan-up-front.jpg",
            "kind": "front",
            "view": "Front three-quarter view",
            "alt": "Front three-quarter view of a BYD Yuan UP.",
            "source": "https://commons.wikimedia.org/wiki/File:BYD_Yuan_Up_004.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/byd-yuan-up-side.jpg",
            "kind": "side",
            "view": "Side view",
            "alt": "Side profile of a BYD Yuan UP.",
            "source": "https://commons.wikimedia.org/wiki/File:BYD_Yuan_Up_003.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/byd-yuan-up-interior.png",
            "kind": "interior",
            "view": "Interior (2024 Colombia-market reference)",
            "alt": "Interior of a 2024 BYD Yuan UP; market and trim may differ.",
            "source": "https://commons.wikimedia.org/wiki/File:2024_BYD_Yuan_Up_(Colombia)_interior.png",
            "credit": "Autosdeprimera",
            "license": "CC BY 3.0",
            "license_url": "https://creativecommons.org/licenses/by/3.0/",
        },
    ],
    ("Mazda", "EZ-60"): [
        {
            "src": "/static/images/vehicles/mazda-ez-60.jpg",
            "kind": "front",
            "view": "Front three-quarter view",
            "alt": "Front three-quarter view of a Mazda EZ-60.",
            "source": "https://commons.wikimedia.org/wiki/File:Mazda_EZ-60_004.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/mazda-ez-60-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view",
            "alt": "Side and rear three-quarter view of a Mazda EZ-60.",
            "source": "https://commons.wikimedia.org/wiki/File:Mazda_EZ-60_005.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/mazda-ez-60-interior.jpg",
            "kind": "interior",
            "view": "Interior view",
            "alt": "Interior and dashboard of a Mazda EZ-60.",
            "source": "https://commons.wikimedia.org/wiki/File:Mazda_EZ-60_003.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
    ],
    ("Geely", "Galaxy M9"): [
        {
            "src": "/static/images/vehicles/geely-galaxy-m9.jpg",
            "kind": "front",
            "view": "Front three-quarter view",
            "alt": "Front three-quarter view of a Geely Galaxy M9.",
            "source": "https://commons.wikimedia.org/wiki/File:Geely_Galaxy_M9_001.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/geely-galaxy-m9-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view",
            "alt": "Side and rear three-quarter view of a white Geely Galaxy M9.",
            "source": "https://commons.wikimedia.org/wiki/File:Geely_Galaxy_M9_002.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
    ],
    ("Nissan", "NX8"): [
        {
            "src": "/static/images/vehicles/nissan-nx8.jpg",
            "kind": "front",
            "view": "Front three-quarter view",
            "alt": "Front three-quarter view of a Nissan NX8.",
            "source": "https://commons.wikimedia.org/wiki/File:Nissan_NX8_001.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
        {
            "src": "/static/images/vehicles/nissan-nx8-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view",
            "alt": "Side and rear three-quarter view of a Nissan NX8.",
            "source": "https://commons.wikimedia.org/wiki/File:Nissan_NX8_005.jpg",
            "credit": "JustAnotherCarDesigner",
            "license": "CC0 1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        },
    ],
    ("XPeng", "G9"): [
        {
            "src": "/static/images/vehicles/xpeng-g9-front.jpg",
            "kind": "front",
            "view": "Front three-quarter view (2025 model)",
            "alt": "Front three-quarter view of the 2025 XPeng G9.",
            "source": "https://commons.wikimedia.org/wiki/File:XPeng_G9_(2025)_IAA_2025_DSC_2054.jpg",
            "credit": "Alexander-93",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
        {
            "src": "/static/images/vehicles/xpeng-g9-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view (2025 model)",
            "alt": "Side and rear three-quarter view of the 2025 XPeng G9.",
            "source": "https://commons.wikimedia.org/wiki/File:XPeng_G9_(2025)_IAA_2025_DSC_2056.jpg",
            "credit": "Alexander-93",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
        {
            "src": "/static/images/vehicles/xpeng-g9-interior-2023.jpg",
            "kind": "interior",
            "view": "Interior (2023 model-year reference; trim may differ)",
            "alt": "Interior of a 2023 XPeng G9; it may differ from the listed 2025 trim.",
            "source": "https://commons.wikimedia.org/wiki/File:XPeng_G9_IAA_2023_1X7A0192.jpg",
            "credit": "Alexander-93",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
    ],
    ("Deepal", "S07"): [
        {
            "src": "/static/images/vehicles/deepal-s07-front.jpg",
            "kind": "front",
            "view": "Front three-quarter view (2025 model)",
            "alt": "Front three-quarter view of a 2025 Deepal S07.",
            "source": "https://commons.wikimedia.org/wiki/File:2025_Deepal_S07.jpg",
            "credit": "Chanokchon",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
        {
            "src": "/static/images/vehicles/deepal-s07-side.jpg",
            "kind": "side",
            "view": "Side / rear three-quarter view (Shenlan S7 model name)",
            "alt": "Side and rear three-quarter view of a gray Shenlan S7, also known as the Deepal S07.",
            "source": "https://commons.wikimedia.org/wiki/File:Shenlan_S7_013.jpg",
            "credit": "Quzhouliulian",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
        {
            "src": "/static/images/vehicles/deepal-s07-interior.jpg",
            "kind": "interior",
            "view": "Interior view (2025 model)",
            "alt": "Interior and dashboard of a 2025 Deepal S07.",
            "source": "https://commons.wikimedia.org/wiki/File:Deepal_S07_IAA_2025_DSC_1894.jpg",
            "credit": "Alexander Migl",
            "license": "CC BY-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        },
    ],
}


def ensure_starter_inventory(db: Session) -> None:
    changed = False
    for data in STARTER_VEHICLES:
        identity = (
            Vehicle.brand == data["brand"],
            Vehicle.model == data["model"],
            Vehicle.year == data["year"],
            Vehicle.trim == data["trim"],
        )
        photo = VEHICLE_PHOTOS[(data["brand"], data["model"])]
        gallery = VEHICLE_GALLERIES[(data["brand"], data["model"])]
        vehicle = db.query(Vehicle).filter(*identity).first()
        if vehicle:
            specs = dict(vehicle.specifications or {})
            previous_image = photo.get("previous_image")
            previous_source = photo.get("previous_source")
            if (
                previous_image
                and vehicle.image == previous_image
                and specs.get("Image source") == previous_source
            ):
                vehicle.image = photo["image"]
                specs.update(
                    {
                        "Image source": photo["source"],
                        "Image attribution": photo["credit"],
                        "Image license": photo["license"],
                        "Image license URL": photo["license_url"],
                    }
                )
                vehicle.specifications = specs
                changed = True
            elif (
                vehicle.image == photo["image"]
                and specs.get("Image source") == photo["source"]
            ):
                metadata_changed = False
                for key in ("credit", "license", "license_url"):
                    spec_key = {
                        "credit": "Image attribution",
                        "license": "Image license",
                        "license_url": "Image license URL",
                    }[key]
                    if specs.get(spec_key) != photo[key]:
                        specs[spec_key] = photo[key]
                        metadata_changed = True
                if metadata_changed:
                    vehicle.specifications = specs
                    changed = True
            if not vehicle.image:
                vehicle.image = photo["image"]
                specs = dict(vehicle.specifications or {})
                specs.update(
                    {
                        "Image source": photo["source"],
                        "Image attribution": photo["credit"],
                        "Image license": photo["license"],
                        "Image license URL": photo["license_url"],
                    }
                )
                vehicle.specifications = specs
                changed = True
            replaced_sources = REPLACED_GALLERY_SOURCES.get(
                (data["brand"], data["model"]), set()
            )
            existing_images = [
                image
                for image in list(vehicle.images or [])
                if not (
                    isinstance(image, dict)
                    and image.get("source") in replaced_sources
                )
            ]
            if len(existing_images) != len(vehicle.images or []):
                changed = True
            existing_sources = {
                image.get("source")
                for image in existing_images
                if isinstance(image, dict) and image.get("source")
            }
            new_images = [
                image for image in gallery if image["source"] not in existing_sources
            ]
            if new_images or len(existing_images) != len(vehicle.images or []):
                vehicle.images = existing_images + new_images
                changed = True
            continue

        if db.query(Brand.id).filter(Brand.name == data["brand"]).first() is None:
            db.add(Brand(name=data["brand"]))
        specs = dict(data["specifications"])
        specs.update(
            {
                "Image source": photo["source"],
                "Image attribution": photo["credit"],
                "Image license": photo["license"],
                "Image license URL": photo["license_url"],
            }
        )
        vehicle_data = dict(data)
        vehicle_data["specifications"] = specs
        db.add(
            Vehicle(
                **vehicle_data,
                currency="GHS",
                featured=True,
                image=photo["image"],
                images=gallery,
            )
        )
        changed = True

    if changed:
        db.commit()
