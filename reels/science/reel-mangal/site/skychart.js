// NOTE: every value in this file is COMPUTED, not measured (regenerate with research/sky_check.py).
// Engine: JPL DE421 (PyPI de421 + jplephem) for Mars/Jupiter/Sun/Moon/Earth with light-time, ERFA atco13 for the
// observer-apparent step (precession-nutation, aberration, topocentric, refraction 1013.25 hPa 15 C); star positions
// from the PyEphem catalogue. Cross-checked against PyEphem 4.2.1 (max disagreement: see research/sky_check.txt).
// Site: New Delhi 28.6139 N 77.2090 E, 0 m. Angles in degrees (alt = apparent/refracted, az from North through East).
// ratioTo2027 = how many times FARTHER 2027 is than that year. Separations use unrefracted topocentric directions.
// Magnitudes: Mars/Jupiter Mallama & Hilton 2018, Moon Allen formula, stars from the catalogue. Not a published ephemeris table.
window.SKY = {
 "place": "New Delhi 28.6139 N, 77.2090 E, 0 m",
 "utc": "2027-02-19T15:30:00Z",
 "ist": "2027-02-19 21:00 IST",
 "objects": [
  {
   "id": "mars",
   "nameHi": "मंगल",
   "nameEn": "Mars",
   "alt": 37.4,
   "az": 92.1,
   "mag": -1.28,
   "kind": "planet"
  },
  {
   "id": "jupiter",
   "nameHi": "बृहस्पति",
   "nameEn": "Jupiter",
   "alt": 47.0,
   "az": 97.9,
   "mag": -2.55,
   "kind": "planet"
  },
  {
   "id": "moon",
   "nameHi": "चंद्रमा",
   "nameEn": "Moon",
   "alt": 54.8,
   "az": 100.2,
   "mag": -12.25,
   "kind": "moon"
  },
  {
   "id": "regulus",
   "nameHi": "सिंह तारा रेगुलस",
   "nameEn": "Regulus",
   "alt": 37.6,
   "az": 97.2,
   "mag": 1.36,
   "kind": "star"
  },
  {
   "id": "pollux",
   "nameHi": "पोलक्स",
   "nameEn": "Pollux",
   "alt": 74.4,
   "az": 88.2,
   "mag": 1.16,
   "kind": "star"
  },
  {
   "id": "castor",
   "nameHi": "कैस्टर",
   "nameEn": "Castor",
   "alt": 76.6,
   "az": 72.4,
   "mag": 1.58,
   "kind": "star"
  },
  {
   "id": "procyon",
   "nameHi": "प्रोसायन",
   "nameEn": "Procyon",
   "alt": 62.0,
   "az": 143.9,
   "mag": 0.4,
   "kind": "star"
  },
  {
   "id": "sirius",
   "nameHi": "व्याध (सिरियस)",
   "nameEn": "Sirius",
   "alt": 44.6,
   "az": 176.6,
   "mag": -1.44,
   "kind": "star"
  },
  {
   "id": "betelgeuse",
   "nameHi": "आर्द्रा (बेटेलज्यूस)",
   "nameEn": "Betelgeuse",
   "alt": 66.8,
   "az": 205.7,
   "mag": 0.45,
   "kind": "star"
  },
  {
   "id": "capella",
   "nameHi": "ब्रह्महृदय (कैपेला)",
   "nameEn": "Capella",
   "alt": 66.9,
   "az": 324.1,
   "mag": 0.08,
   "kind": "star"
  },
  {
   "id": "aldebaran",
   "nameHi": "रोहिणी (एल्डेबारन)",
   "nameEn": "Aldebaran",
   "alt": 60.2,
   "az": 252.6,
   "mag": 0.87,
   "kind": "star"
  },
  {
   "id": "rigel",
   "nameHi": "रिगेल",
   "nameEn": "Rigel",
   "alt": 48.4,
   "az": 210.8,
   "mag": 0.18,
   "kind": "star"
  }
 ],
 "snap": {
  "19": [
   {
    "id": "mars",
    "nameHi": "मंगल",
    "nameEn": "Mars",
    "alt": 11.2,
    "az": 78.5,
    "mag": -1.28,
    "kind": "planet"
   },
   {
    "id": "jupiter",
    "nameHi": "बृहस्पति",
    "nameEn": "Jupiter",
    "alt": 20.6,
    "az": 83.1,
    "mag": -2.55,
    "kind": "planet"
   },
   {
    "id": "moon",
    "nameHi": "चंद्रमा",
    "nameEn": "Moon",
    "alt": 29.4,
    "az": 84.6,
    "mag": -12.22,
    "kind": "moon"
   },
   {
    "id": "regulus",
    "nameHi": "सिंह तारा रेगुलस",
    "nameEn": "Regulus",
    "alt": 11.4,
    "az": 82.6,
    "mag": 1.36,
    "kind": "star"
   },
   {
    "id": "pollux",
    "nameHi": "पोलक्स",
    "nameEn": "Pollux",
    "alt": 48.2,
    "az": 79.0,
    "mag": 1.16,
    "kind": "star"
   },
   {
    "id": "castor",
    "nameHi": "कैस्टर",
    "nameEn": "Castor",
    "alt": 51.2,
    "az": 73.7,
    "mag": 1.58,
    "kind": "star"
   },
   {
    "id": "procyon",
    "nameHi": "प्रोसायन",
    "nameEn": "Procyon",
    "alt": 40.4,
    "az": 109.3,
    "mag": 0.4,
    "kind": "star"
   },
   {
    "id": "sirius",
    "nameHi": "व्याध (सिरियस)",
    "nameEn": "Sirius",
    "alt": 34.8,
    "az": 141.1,
    "mag": -1.44,
    "kind": "star"
   },
   {
    "id": "betelgeuse",
    "nameHi": "आर्द्रा (बेटेलज्यूस)",
    "nameEn": "Betelgeuse",
    "alt": 61.5,
    "az": 134.2,
    "mag": 0.45,
    "kind": "star"
   },
   {
    "id": "capella",
    "nameHi": "ब्रह्महृदय (कैपेला)",
    "nameEn": "Capella",
    "alt": 70.7,
    "az": 22.9,
    "mag": 0.08,
    "kind": "star"
   },
   {
    "id": "aldebaran",
    "nameHi": "रोहिणी (एल्डेबारन)",
    "nameEn": "Aldebaran",
    "alt": 77.9,
    "az": 178.2,
    "mag": 0.87,
    "kind": "star"
   },
   {
    "id": "rigel",
    "nameHi": "रिगेल",
    "nameEn": "Rigel",
    "alt": 52.0,
    "az": 163.8,
    "mag": 0.18,
    "kind": "star"
   }
  ],
  "21": [
   {
    "id": "mars",
    "nameHi": "मंगल",
    "nameEn": "Mars",
    "alt": 37.4,
    "az": 92.1,
    "mag": -1.28,
    "kind": "planet"
   },
   {
    "id": "jupiter",
    "nameHi": "बृहस्पति",
    "nameEn": "Jupiter",
    "alt": 47.0,
    "az": 97.9,
    "mag": -2.55,
    "kind": "planet"
   },
   {
    "id": "moon",
    "nameHi": "चंद्रमा",
    "nameEn": "Moon",
    "alt": 54.8,
    "az": 100.2,
    "mag": -12.25,
    "kind": "moon"
   },
   {
    "id": "regulus",
    "nameHi": "सिंह तारा रेगुलस",
    "nameEn": "Regulus",
    "alt": 37.6,
    "az": 97.2,
    "mag": 1.36,
    "kind": "star"
   },
   {
    "id": "pollux",
    "nameHi": "पोलक्स",
    "nameEn": "Pollux",
    "alt": 74.4,
    "az": 88.2,
    "mag": 1.16,
    "kind": "star"
   },
   {
    "id": "castor",
    "nameHi": "कैस्टर",
    "nameEn": "Castor",
    "alt": 76.6,
    "az": 72.4,
    "mag": 1.58,
    "kind": "star"
   },
   {
    "id": "procyon",
    "nameHi": "प्रोसायन",
    "nameEn": "Procyon",
    "alt": 62.0,
    "az": 143.9,
    "mag": 0.4,
    "kind": "star"
   },
   {
    "id": "sirius",
    "nameHi": "व्याध (सिरियस)",
    "nameEn": "Sirius",
    "alt": 44.6,
    "az": 176.6,
    "mag": -1.44,
    "kind": "star"
   },
   {
    "id": "betelgeuse",
    "nameHi": "आर्द्रा (बेटेलज्यूस)",
    "nameEn": "Betelgeuse",
    "alt": 66.8,
    "az": 205.7,
    "mag": 0.45,
    "kind": "star"
   },
   {
    "id": "capella",
    "nameHi": "ब्रह्महृदय (कैपेला)",
    "nameEn": "Capella",
    "alt": 66.9,
    "az": 324.1,
    "mag": 0.08,
    "kind": "star"
   },
   {
    "id": "aldebaran",
    "nameHi": "रोहिणी (एल्डेबारन)",
    "nameEn": "Aldebaran",
    "alt": 60.2,
    "az": 252.6,
    "mag": 0.87,
    "kind": "star"
   },
   {
    "id": "rigel",
    "nameHi": "रिगेल",
    "nameEn": "Rigel",
    "alt": 48.4,
    "az": 210.8,
    "mag": 0.18,
    "kind": "star"
   }
  ],
  "23": [
   {
    "id": "mars",
    "nameHi": "मंगल",
    "nameEn": "Mars",
    "alt": 63.2,
    "az": 114.2,
    "mag": -1.28,
    "kind": "planet"
   },
   {
    "id": "jupiter",
    "nameHi": "बृहस्पति",
    "nameEn": "Jupiter",
    "alt": 71.3,
    "az": 131.3,
    "mag": -2.55,
    "kind": "planet"
   },
   {
    "id": "moon",
    "nameHi": "चंद्रमा",
    "nameEn": "Moon",
    "alt": 76.7,
    "az": 148.3,
    "mag": -12.28,
    "kind": "moon"
   },
   {
    "id": "regulus",
    "nameHi": "सिंह तारा रेगुलस",
    "nameEn": "Regulus",
    "alt": 62.5,
    "az": 122.9,
    "mag": 1.36,
    "kind": "star"
   },
   {
    "id": "pollux",
    "nameHi": "पोलक्स",
    "nameEn": "Pollux",
    "alt": 79.1,
    "az": 269.5,
    "mag": 1.16,
    "kind": "star"
   },
   {
    "id": "castor",
    "nameHi": "कैस्टर",
    "nameEn": "Castor",
    "alt": 76.6,
    "az": 287.6,
    "mag": 1.58,
    "kind": "star"
   },
   {
    "id": "procyon",
    "nameHi": "प्रोसायन",
    "nameEn": "Procyon",
    "alt": 63.1,
    "az": 212.0,
    "mag": 0.4,
    "kind": "star"
   },
   {
    "id": "sirius",
    "nameHi": "व्याध (सिरियस)",
    "nameEn": "Sirius",
    "alt": 37.4,
    "az": 213.9,
    "mag": -1.44,
    "kind": "star"
   },
   {
    "id": "betelgeuse",
    "nameHi": "आर्द्रा (बेटेलज्यूस)",
    "nameEn": "Betelgeuse",
    "alt": 46.8,
    "az": 248.5,
    "mag": 0.45,
    "kind": "star"
   },
   {
    "id": "capella",
    "nameHi": "ब्रह्महृदय (कैपेला)",
    "nameEn": "Capella",
    "alt": 47.8,
    "az": 308.2,
    "mag": 0.08,
    "kind": "star"
   },
   {
    "id": "arcturus",
    "nameHi": "स्वाति (आर्कटुरस)",
    "nameEn": "Arcturus",
    "alt": 13.2,
    "az": 75.3,
    "mag": -0.05,
    "kind": "star"
   },
   {
    "id": "aldebaran",
    "nameHi": "रोहिणी (एल्डेबारन)",
    "nameEn": "Aldebaran",
    "alt": 34.1,
    "az": 271.3,
    "mag": 0.87,
    "kind": "star"
   },
   {
    "id": "rigel",
    "nameHi": "रिगेल",
    "nameEn": "Rigel",
    "alt": 29.3,
    "az": 240.6,
    "mag": 0.18,
    "kind": "star"
   },
   {
    "id": "spica",
    "nameHi": "चित्रा (स्पाइका)",
    "nameEn": "Spica",
    "alt": 9.6,
    "az": 108.5,
    "mag": 0.98,
    "kind": "star"
   }
  ]
 },
 "moon": {
  "fraction": 0.975,
  "phaseDeg": 18.3,
  "sepFromMarsDeg": 18.2
 },
 "seps": {
  "marsJupiter": 10.4,
  "marsMoon": 18.2,
  "marsRegulus": 4.0
 },
 "times": {
  "marsRiseIST": "18:05",
  "marsRiseAz": 72.1,
  "marsAlt21": 37.4,
  "marsCulminationIST": "00:41"
 },
 "distances": [
  {
   "year": 2003,
   "date": "2003-08-27",
   "km": 55758006,
   "crore": 5.58,
   "ratioTo2027": 1.82
  },
  {
   "year": 2018,
   "date": "2018-07-31",
   "km": 57589633,
   "crore": 5.76,
   "ratioTo2027": 1.76,
   "note": "minimum distance 2018-07-31; the opposition itself was 2018-07-27"
  },
  {
   "year": 2025,
   "date": "2025-01-12",
   "km": 96084100,
   "crore": 9.61,
   "ratioTo2027": 1.06
  },
  {
   "year": 2027,
   "date": "2027-02-20",
   "km": 101415244,
   "crore": 10.14,
   "ratioTo2027": 1.0
  }
 ],
 "oppositionUTC": "2027-02-19 15:43",
 "oppositionIST": "2027-02-19 21:13",
 "oppositionKm": 101417363,
 "closestUTC": "2027-02-20 00:12",
 "closestIST": "2027-02-20 05:42"
};
