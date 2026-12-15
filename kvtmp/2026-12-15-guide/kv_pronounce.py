#!/usr/bin/env python3
"""Konala Vadda? pronunciation layer: turns a Telugu gadget script line into the spelling Dhileep's
IndicF5 voice reads best, BEFORE it goes to his my-voice server (~/indic-tts/server.py).

- Gadget English words (brands, chips, display/camera terms, units) -> Telugu-script phonetics
  the way Telugu tech channels say them (Motorola -> మోటరోలా, Android -> ఆండ్రాయిడ్).
- Numbers that belong to English (model numbers, specs with units) are read in English:
  "Signature 27" -> సిగ్నేచర్ ట్వెంటీ సెవెన్, "12 GB" -> ట్వెల్వ్ జీబీ, "6.8 ఇంచుల" -> సిక్స్ పాయింట్ ఎయిట్ ఇంచుల.
  Other numbers (prices, counts) are left for the server, which reads them in Telugu.
- Unknown Latin words are reported, so new names can be added to TERMS (the server would guess them).

    python3 kv_pronounce.py "Motorola Signature 27 లో 12 GB RAM ఉంది"
    from kv_pronounce import pronounce; text, unknown = pronounce(line)
"""
import re
import sys

TERMS = {
    # 2026-12-15 laptop guide
    "aspire": "ఆస్పైర్", "engineering": "ఇంజనీరింగ్", "ideapad": "ఐడియాప్యాడ్", "iris": "ఐరిస్", "pdfs": "పీ డీ ఎఫ్స్", "primeos": "ప్రైమ్ ఓ ఎస్", "primex": "ప్రైమ్ ఎక్స్", "primebook": "ప్రైమ్‌బుక్", "ryzen": "రైజెన్", "techarc": "టెక్ ఆర్క్", "travellite": "ట్రావెల్ లైట్", "xe": "ఎక్స్ ఈ", "zen": "జెన్", "board": "బోర్డ్", "course": "కోర్స్", "demand": "డిమాండ్", "firm": "ఫర్మ్", "i5": "ఐ ఫైవ్", "images": "ఇమేజెస్", "integrated": "ఇంటిగ్రేటెడ్", "kg": "కేజీ", "maximum": "మ్యాక్సిమమ్", "monitor": "మానిటర్", "research": "రీసెర్చ్", "sheet": "షీట్", "shortage": "షార్టేజ్", "soldered": "సోల్డర్డ్", "student": "స్టూడెంట్", "threads": "థ్రెడ్స్", "3200u": "థర్టీ టూ హండ్రెడ్ యూ", "3500u": "థర్టీ ఫైవ్ హండ్రెడ్ యూ", "5400u": "ఫిఫ్టీ ఫోర్ హండ్రెడ్ యూ", "5500u": "ఫిఫ్టీ ఫైవ్ హండ్రెడ్ యూ", "7330u": "సెవెంటీ త్రీ థర్టీ యూ", "1235u": "ట్వెల్వ్ థర్టీ ఫైవ్ యూ", "82r4": "ఎయిట్ టూ ఆర్ ఫోర్",
    # 2026-12-12 earbuds guide
    "air8": "ఎయిర్ ఎయిట్", "dial": "డయల్", "dirac": "డిరాక్", "gold": "గోల్డ్", "grey": "గ్రే", "january": "జనవరి", "lag": "లాగ్",
    "master": "మాస్టర్", "adjust": "అడ్జస్ట్", "advantage": "అడ్వాంటేజ్", "advantages": "అడ్వాంటేజెస్", "balanced": "బ్యాలెన్స్‌డ్", "bud": "బడ్",
    "cafe": "కేఫ్", "coated": "కోటెడ్", "codecs": "కోడెక్స్", "driver": "డ్రైవర్", "extras": "ఎక్స్‌ట్రాస్", "hands": "హ్యాండ్స్",
    "headline": "హెడ్‌లైన్", "high": "హై", "hook": "హుక్", "indoor": "ఇండోర్", "line": "లైన్", "micro": "మైక్రో", "ok": "ఓకే",
    "planar": "ప్లానర్", "street": "స్ట్రీట్", "tea": "టీ", "translation": "ట్రాన్స్‌లేషన్", "translator": "ట్రాన్స్‌లేటర్",
    "trap": "ట్రాప్", "traps": "ట్రాప్స్", "treble": "ట్రెబుల్", "codec": "కోడెక్",
    "lhdc": "ఎల్ హెచ్ డీ సీ", "ip55": "ఐ పీ ఫిఫ్టీ ఫైవ్", "ip54": "ఐ పీ ఫిఫ్టీ ఫోర్", "eq": "ఈ క్యూ", "aac": "ఏ ఏ సీ", "mrp": "ఎం ఆర్ పీ",
    # 2026-12-08 smartwatches guide
    "amazfit": "అమాజ్‌ఫిట్", "bip": "బిప్", "beidou": "బైడూ", "glonass": "గ్లోనాస్", "galileo": "గెలీలియో", "qzss": "క్యూ జెడ్ ఎస్ ఎస్",
    "chatgpt": "చాట్ జీ పీ టీ", "endeavour": "ఎండెవర్", "noisefit": "నాయిస్‌ఫిట్", "noise": "నాయిస్", "fit3": "ఫిట్ త్రీ", "spo2": "ఎస్ పీ ఓ టూ",
    "strava": "స్ట్రావా", "zepp": "జెప్", "cmf": "సీ ఎమ్ ఎఫ్", "swimming": "స్విమ్మింగ్", "trekking": "ట్రెకింగ్",
    "alloy": "అల్లాయ్", "altitude": "ఆల్టిట్యూడ్", "built-in": "బిల్ట్ ఇన్", "classy": "క్లాసీ", "coaching": "కోచింగ్",
    "comments": "కామెంట్స్", "compass": "కంపాస్", "cycling": "సైక్లింగ్", "dual-band": "డ్యూయల్ బ్యాండ్", "fall": "ఫాల్",
    "flashlight": "ఫ్లాష్‌లైట్", "looks": "లుక్స్", "reduction": "రిడక్షన్", "regular": "రెగ్యులర్", "standby": "స్టాండ్‌బై",
    "stress": "స్ట్రెస్", "sync": "సింక్", "systems": "సిస్టమ్స్", "typical": "టిపికల్", "walk": "వాక్", "gps": "జీ పీ ఎస్", "s2": "ఎస్ టూ", "medical": "మెడికల్", "devices": "డివైసెస్", "doctor": "డాక్టర్", "trend": "ట్రెండ్", "hospital": "హాస్పిటల్", "report": "రిపోర్ట్", "honest": "హానెస్ట్", "recovery": "రికవరీ", "runs": "రన్స్",
    # 2026-12-05 tablets guide
    "acer": "ఏసర్", "iconia": "ఐకోనియా", "im11": "ఐ ఎమ్ ఇలెవెన్", "helio": "హీలియో", "pen": "పెన్", "stylus": "స్టైలస్",
    "buying": "బయింగ్", "guides": "గైడ్స్", "picks": "పిక్స్", "documents": "డాక్యుమెంట్స్", "flash": "ఫ్లాష్", "hotspot": "హాట్‌స్పాట్",
    "left": "లెఫ్ట్", "letters": "లెటర్స్", "metal": "మెటల్", "only": "ఓన్లీ", "reader": "రీడర్",
    "title": "టైటిల్", "variants": "వేరియంట్స్", "mistake": "మిస్టేక్", "window": "విండో", "g100": "జీ వన్ హండ్రెడ్", "g99": "జీ నైంటీ నైన్", "g85": "జీ ఎయిటీ ఫైవ్",
    # brands / products
    "motorola": "మోటరోలా", "moto": "మోటో", "signature": "సిగ్నేచర్", "edge": "ఎడ్జ్", "razr": "రేజర్",
    "apple": "యాపిల్", "iphone": "ఐఫోన్", "ipad": "ఐప్యాడ్", "macbook": "మ్యాక్‌బుక్", "imac": "ఐమ్యాక్",
    "mac": "మ్యాక్", "airpods": "ఎయిర్‌పాడ్స్", "watch": "వాచ్", "duo": "డ్యూయో", "homepod": "హోమ్‌పాడ్",
    "samsung": "శామ్‌సంగ్", "galaxy": "గెలాక్సీ", "google": "గూగుల్", "pixel": "పిక్సెల్",
    "oneplus": "వన్‌ప్లస్", "nord": "నార్డ్", "vivo": "వివో", "iqoo": "ఐకూ", "xiaomi": "షావోమీ",
    "redmi": "రెడ్‌మీ", "poco": "పోకో", "oppo": "ఒప్పో", "find": "ఫైండ్", "realme": "రియల్‌మీ",
    "nothing": "నథింగ్", "asus": "ఏసుస్", "zenbook": "జెన్‌బుక్", "rog": "ఆర్ ఓ జీ", "lenovo": "లెనోవో",
    "dell": "డెల్", "hp": "హెచ్‌పీ", "sony": "సోనీ", "tecno": "టెక్నో", "spark": "స్పార్క్",
    "lava": "లావా", "karbonn": "కార్బన్", "rebel": "రెబెల్", "honor": "ఆనర్", "huawei": "హువావే",
    "microsoft": "మైక్రోసాఫ్ట్", "surface": "సర్ఫేస్", "amazon": "అమెజాన్", "flipkart": "ఫ్లిప్‌కార్ట్",
    "bang": "బ్యాంగ్", "olufsen": "ఒలుఫ్సెన్", "dolby": "డాల్బీ", "vision": "విజన్", "atmos": "అట్మాస్",
    # chips / software
    "snapdragon": "స్నాప్‌డ్రాగన్", "qualcomm": "క్వాల్‌కామ్", "mediatek": "మీడియాటెక్",
    "dimensity": "డైమెన్సిటీ", "exynos": "ఎక్సినోస్", "tensor": "టెన్సర్", "bionic": "బయోనిక్",
    "elite": "ఎలీట్", "extreme": "ఎక్స్‌ట్రీమ్", "gen": "జెన్", "chip": "చిప్", "chipset": "చిప్‌సెట్",
    "processor": "ప్రాసెసర్", "android": "ఆండ్రాయిడ్", "ios": "ఐ ఓ ఎస్", "ipados": "ఐప్యాడ్ ఓ ఎస్",
    "macos": "మ్యాక్ ఓ ఎస్", "windows": "విండోస్", "hyperos": "హైపర్ ఓ ఎస్", "oneui": "వన్ యూ ఐ",
    "ui": "యూ ఐ", "os": "ఓ ఎస్", "ai": "ఏ ఐ", "app": "యాప్", "apps": "యాప్స్", "update": "అప్‌డేట్",
    "beta": "బీటా", "feature": "ఫీచర్", "features": "ఫీచర్స్",
    "intel": "ఇంటెల్", "core": "కోర్", "cores": "కోర్స్", "thunderbolt": "థండర్‌బోల్ట్", "college": "కాలేజీ",
    "hour": "అవర్", "power": "పవర్", "touchscreen": "టచ్‌స్క్రీన్", "students": "స్టూడెంట్స్",
    "aina": "ఐనా", "bengaluru": "బెంగళూరు", "san": "శాన్", "francisco": "ఫ్రాన్సిస్కో", "uber": "ఊబర్",
    "call": "కాల్", "delivery": "డెలివరీ", "reviews": "రివ్యూస్", "agents": "ఏజెంట్స్", "approve": "అప్రూవ్",
    "company": "కంపెనీ", "flick": "ఫ్లిక్", "mic": "మైక్", "music": "మ్యూజిక్", "pre-order": "ప్రీ ఆర్డర్",
    "routine": "రొటీన్", "startup": "స్టార్టప్", "twenty": "ట్వెంటీ", "seven": "సెవెన్",
    # trackers / everyday words (2026-11-11 Pixel Tag)
    "tag": "ట్యాగ్", "tags": "ట్యాగ్స్", "tracker": "ట్రాకర్", "hub": "హబ్", "store": "స్టోర్", "keys": "కీస్", "bag": "బ్యాగ్",
    "arrow": "యారో", "button": "బటన్", "guide": "గైడ్", "map": "మ్యాప్", "network": "నెట్‌వర్క్",
    "twist": "ట్విస్ట్", "uwb": "యూ డబ్ల్యూ బీ",
    # variants
    "pro": "ప్రో", "max": "మ్యాక్స్", "ultra": "అల్ట్రా", "plus": "ప్లస్", "mini": "మినీ", "lite": "లైట్",
    "air": "ఎయిర్", "fold": "ఫోల్డ్", "flip": "ఫ్లిప్", "neo": "నియో", "turbo": "టర్బో", "touch": "టచ్",
    # display / camera / battery
    "display": "డిస్‌ప్లే", "screen": "స్క్రీన్", "amoled": "అమోలెడ్", "oled": "ఓలెడ్", "ltpo": "ఎల్ టీ పీ ఓ",
    "lcd": "ఎల్ సీ డీ", "ips": "ఐ పీ ఎస్", "refresh": "రిఫ్రెష్", "rate": "రేట్", "brightness": "బ్రైట్‌నెస్",
    "nits": "నిట్స్", "camera": "కెమెరా", "cameras": "కెమెరాలు", "sensor": "సెన్సార్", "zoom": "జూమ్",
    "telephoto": "టెలిఫోటో", "periscope": "పెరిస్కోప్", "ultrawide": "అల్ట్రావైడ్", "selfie": "సెల్ఫీ",
    "video": "వీడియో", "battery": "బ్యాటరీ", "charging": "ఛార్జింగ్", "charger": "ఛార్జర్",
    "wireless": "వైర్‌లెస్", "fast": "ఫాస్ట్", "storage": "స్టోరేజ్", "ram": "ర్యామ్", "memory": "మెమరీ",
    "design": "డిజైన్", "premium": "ప్రీమియం", "flagship": "ఫ్లాగ్‌షిప్", "budget": "బడ్జెట్",
    "gaming": "గేమింగ్", "performance": "పర్ఫార్మెన్స్", "laptop": "ల్యాప్‌టాప్", "tablet": "టాబ్లెట్",
    "phone": "ఫోన్", "smartphone": "స్మార్ట్‌ఫోన్", "earbuds": "ఇయర్‌బడ్స్", "smartwatch": "స్మార్ట్‌వాచ్",
    "wifi": "వైఫై", "bluetooth": "బ్లూటూత్", "usb": "యూ ఎస్ బీ", "type": "టైప్", "nfc": "ఎన్ ఎఫ్ సీ",
    "esim": "ఈ సిమ్", "ip67": "ఐ పీ సిక్స్టీ సెవెన్", "ip68": "ఐ పీ సిక్స్టీ ఎయిట్", "ip69": "ఐ పీ సిక్స్టీ నైన్",
    # news words
    "vs": "వర్సెస్", "launch": "లాంచ్", "launched": "లాంచ్ అయ్యింది", "price": "ప్రైస్", "sale": "సేల్", "offer": "ఆఫర్",
    "india": "ఇండియా", "global": "గ్లోబల్", "verdict": "వెర్డిక్ట్", "rumour": "రూమర్", "rumor": "రూమర్",
    "leak": "లీక్", "redmagic": "రెడ్‌మ్యాజిక్", "gamers": "గేమర్స్", "updates": "అప్‌డేట్స్",
    "wait": "వెయిట్", "winner": "విన్నర్", "confirmed": "కన్ఫర్మ్డ్", "official": "అఫీషియల్", "review": "రివ్యూ", "specs": "స్పెక్స్",
    # added 2026-11-09 (news: Xiaomi 18 Pro, OPPO Reno 17, Vivo X500, ColorOS 17, iQOO 15)
    "reno": "రెనో", "pad": "ప్యాడ్", "paris": "ప్యారిస్", "leica": "లైకా", "coloros": "కలర్ ఓ ఎస్",
    "originos": "ఆరిజిన్ ఓ ఎస్", "open": "ఓపెన్", "encounter": "ఎన్‌కౌంటర్", "cat": "క్యాట్",
    "extender": "ఎక్స్‌టెండర్", "zeiss": "జైస్", "gt": "జీ టీ", "ce": "సీ ఈ", "notebookcheck": "నోట్‌బుక్‌చెక్", "smartprix": "స్మార్ట్‌ప్రిక్స్",
    # added 2026-11-09 (launch: OPPO Pad Air6)
    "air5": "ఎయిర్ ఫైవ్", "air6": "ఎయిర్ సిక్స్", "china": "చైనా", "super": "సూపర్", "confirm": "కన్ఫర్మ్",
    "phones": "ఫోన్స్", "skip": "స్కిప్", "smooth": "స్మూత్", "upgrade": "అప్‌గ్రేడ్",
    # added 2026-11-10 (launch: Honor 700 series)
    "8s": "ఎయిట్ ఎస్", "certification": "సర్టిఫికేషన్", "normal": "నార్మల్", "rear": "రియర్", "sixteen": "సిక్స్‌టీన్",
    "accurate": "యాక్యురేట్", "announce": "అనౌన్స్", "back": "బ్యాక్", "blood": "బ్లడ్", "clock": "క్లాక్",
    "colours": "కలర్స్", "colors": "కలర్స్", "date": "డేట్", "flight": "ఫ్లైట్", "heart": "హార్ట్", "idea": "ఐడియా",
    "info": "ఇన్ఫో", "leaks": "లీక్స్", "main": "మెయిన్", "models": "మోడల్స్", "oxygen": "ఆక్సిజన్", "pet": "పెట్",
    "pre-orders": "ప్రీ ఆర్డర్స్", "readings": "రీడింగ్స్", "rumours": "రూమర్స్", "series": "సిరీస్",
    "teaser": "టీజర్", "tipsters": "టిప్‌స్టర్స్", "700s": "సెవెన్ హండ్రెడ్ ఎస్",
    "europe": "యూరప్", "model": "మోడల్", "top": "టాప్",
    # added 2026-11-11 (verdict: vivo X500 Pro Max)
    "x500": "ఎక్స్ ఫైవ్ హండ్రెడ్", "lofic": "లోఫిక్", "2nm": "టూ నానోమీటర్", "black": "బ్లాక్", "digital": "డిజిటల్",
    "full": "ఫుల్", "malaysia": "మలేషియా", "photo": "ఫోటో", "photos": "ఫోటోస్", "simple": "సింపుల్", "world": "వరల్డ్",
    "artificial": "ఆర్టిఫిషియల్", "bump": "బంప్", "channel": "ఛానల్", "clear": "క్లియర్", "coming": "కమింగ్",
    "soon": "సూన్", "concerts": "కాన్సర్ట్స్", "decide": "డిసైడ్", "editing": "ఎడిటింగ్", "extra": "ఎక్స్‌ట్రా",
    "gadget": "గ్యాడ్జెట్", "king": "కింగ్", "live": "లైవ్", "macro": "మ్యాక్రో", "minus": "మైనస్", "number": "నంబర్",
    "optical": "ఆప్టికల్", "outstanding": "ఔట్‌స్టాండింగ్", "peak": "పీక్", "point": "పాయింట్", "problem": "ప్రాబ్లమ్",
    "process": "ప్రాసెస్", "processing": "ప్రాసెసింగ్", "protection": "ప్రొటెక్షన్", "rating": "రేటింగ్",
    "reports": "రిపోర్ట్స్", "resolution": "రిజల్యూషన్", "rivals": "రైవల్స్", "sharp": "షార్ప్", "side": "సైడ్",
    "site": "సైట్", "speed": "స్పీడ్", "stars": "స్టార్స్", "starting": "స్టార్టింగ్", "status": "స్టేటస్",
    "strong": "స్ట్రాంగ్", "subscribe": "సబ్‌స్క్రైబ్", "tipster": "టిప్‌స్టర్", "twist": "ట్విస్ట్", "use": "యూజ్",
    "value": "వాల్యూ", "verdicts": "వెర్డిక్ట్స్", "website": "వెబ్‌సైట్", "wildlife": "వైల్డ్‌లైఫ్", "wired": "వైర్డ్",
    # 2026-11-11 Signature 27 vs S26 Ultra
    "s26": "ఎస్ ట్వెంటీ సిక్స్", "s27": "ఎస్ ట్వెంటీ సెవెన్", "qhd": "క్యూ హెచ్ డీ",
}
# units after a number (read the number in English, then the unit)
UNITS = {
    "gb": "జీ బీ", "tb": "టీ బీ", "mb": "ఎం బీ", "mah": "ఎం ఏ హెచ్", "w": "వాట్", "watt": "వాట్",
    "hz": "హెర్ట్జ్", "ghz": "గిగాహెర్ట్జ్", "mp": "ఎం పీ", "x": "ఎక్స్", "inch": "ఇంచ్", "inches": "ఇంచెస్",
    "nits": "నిట్స్", "g": "జీ", "k": "కే",
}
# a bare model number before these words is read in English ("18 Pro" -> ఎయిటీన్ ప్రో; added 2026-11-09)
MODEL_AFTER = {"pro", "max", "ultra", "plus", "mini", "lite", "fe", "neo", "air"}
TE_UNIT_AFTER = ("ఇంచుల", "ఇంచ్", "ఇంచెస్", "వాట్", "మెగాపిక్సెల్", "జీబీ", "ఎంఏహెచ్", "హెర్ట్జ్", "ఎక్స్")

_ONES = ["జీరో", "వన్", "టూ", "త్రీ", "ఫోర్", "ఫైవ్", "సిక్స్", "సెవెన్", "ఎయిట్", "నైన్", "టెన్",
         "ఎలెవెన్", "ట్వెల్వ్", "థర్టీన్", "ఫోర్టీన్", "ఫిఫ్టీన్", "సిక్స్‌టీన్", "సెవెంటీన్", "ఎయిటీన్", "నైన్‌టీన్"]
_TENS = ["", "", "ట్వెంటీ", "థర్టీ", "ఫార్టీ", "ఫిఫ్టీ", "సిక్స్టీ", "సెవెంటీ", "ఎయిటీ", "నైంటీ"]


def en_int(n):
    """Integer (0..999,999) in English words, written in Telugu script."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("" if n % 10 == 0 else " " + _ONES[n % 10])
    if n < 1000:
        return _ONES[n // 100] + " హండ్రెడ్" + ("" if n % 100 == 0 else " " + en_int(n % 100))
    if n < 1_000_000:
        return en_int(n // 1000) + " థౌజండ్" + ("" if n % 1000 == 0 else " " + en_int(n % 1000))
    return " ".join(_ONES[int(d)] for d in str(n))


def en_num(s):
    s = s.replace(",", "")
    if "." in s:
        a, b = s.split(".", 1)
        return en_int(int(a or 0)) + " పాయింట్ " + " ".join(_ONES[int(d)] for d in b)
    return en_int(int(s))


_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9+\-']*|\d[\d,]*(?:\.\d+)?|\S")
_LATIN = re.compile(r"[A-Za-z]")


def pronounce(text):
    """Returns (spoken text for the voice server, sorted list of Latin words not in TERMS)."""
    text = text.replace("\"", " ఇంచ్ ").replace("”", " ఇంచ్ ")
    parts = re.split(r"(\s+)", text)
    out, unknown = [], set()
    words = [p for p in parts]
    prev_latin = False
    for i, w in enumerate(words):
        if not w or w.isspace():
            out.append(w)
            continue
        m = re.match(r"^([^\w₹]*)(.*?)([^\w]*)$", w, re.UNICODE)
        lead, core, trail = m.groups() if m else ("", w, "")
        nxt = next((x for x in words[i + 1:] if x and not x.isspace()), "")
        nxt_core = re.sub(r"[^\w]", "", nxt).lower()
        low = core.lower()
        if re.fullmatch(r"\d[\d,]*(?:\.\d+)?", core):
            english = prev_latin or nxt_core in UNITS or nxt_core in MODEL_AFTER or nxt.startswith(TE_UNIT_AFTER) or "." in core
            out.append(lead + (en_num(core) if english else core) + trail)
            prev_latin = False
            continue
        num_unit = re.fullmatch(r"(\d[\d,]*(?:\.\d+)?)([A-Za-z]+)", core)
        if num_unit and num_unit.group(2).lower() in UNITS:  # 100W, 5G, 200MP
            out.append(lead + en_num(num_unit.group(1)) + " " + UNITS[num_unit.group(2).lower()] + trail)
            prev_latin = False
            continue
        if _LATIN.search(core):
            if low in TERMS:
                out.append(lead + TERMS[low] + trail)
            elif low in UNITS:
                out.append(lead + UNITS[low] + trail)
            elif re.fullmatch(r"[A-Z0-9]{2,6}", core):  # acronym: let the server spell it letter by letter
                out.append(w)
            else:
                unknown.add(core)
                out.append(w)
            prev_latin = True
            continue
        out.append(w)
        prev_latin = False
    spoken = re.sub(r"\s{2,}", " ", "".join(out)).strip()
    return spoken, sorted(unknown)


TERMS.update({"91mobiles": "నైంటీ వన్ మొబైల్స్", "answers": "ఆన్సర్స్", "conversation": "కన్వర్సేషన్", "digit": "డిజిట్",
              "drag": "డ్రాగ్", "hardware": "హార్డ్‌వేర్", "hyperai": "హైపర్ ఏ ఐ", "m8s": "ఎమ్ ఎయిట్ ఎస్",
              "tablets": "టాబ్లెట్స్", "wave": "వేవ్", "waves": "వేవ్స్", "x8s": "ఎక్స్ ఎయిట్ ఎస్", "build": "బిల్డ్",
              "cloud": "క్లౌడ్", "computing": "కంప్యూటింగ్", "encryption": "ఎన్‌క్రిప్షన్", "end-to-end": "ఎండ్ టు ఎండ్",
              "estimate": "ఎస్టిమేట్", "folders": "ఫోల్డర్స్", "layers": "లేయర్స్", "logo": "లోగో", "meeting": "మీటింగ్",
              "milliseconds": "మిల్లీ సెకండ్స్", "mind": "మైండ్", "neat": "నీట్", "outline": "అవుట్‌లైన్",
              "post-quantum": "పోస్ట్ క్వాంటమ్", "results": "రిజల్ట్స్", "second": "సెకండ్", "tech-ish": "టెక్ ఇష్",
              "transparency": "ట్రాన్స్‌పరెన్సీ", "wide": "వైడ్"})

TERMS.update({"17t": "సెవెంటీన్ టీ", "15t": "ఫిఫ్టీన్ టీ", "14t": "ఫోర్టీన్ టీ", "13t": "థర్టీన్ టీ",
              "17c": "సెవెంటీన్ సీ", "15c": "ఫిఫ్టీన్ సీ", "14c": "ఫోర్టీన్ సీ", "f9": "ఎఫ్ నైన్", "f8": "ఎఫ్ ఎయిట్",
              "f7": "ఎఫ్ సెవెన్", "f6": "ఎఫ్ సిక్స్", "m8": "ఎమ్ ఎయిట్", "m7": "ఎమ్ సెవెన్", "m1": "ఎమ్ వన్",
              "x1": "ఎక్స్ వన్", "x6": "ఎక్స్ సిక్స్", "c95": "సీ నైంటీ ఫైవ్", "c85": "సీ ఎయిటీ ఫైవ్",
              "c81": "సీ ఎయిటీ వన్", "a3": "ఏ త్రీ", "mix": "మిక్స్"})

# 2026-12-03 kv long (update list: Samsung One UI 9)
TERMS.update({"account": "అకౌంట్", "brief": "బ్రీఫ్", "detection": "డిటెక్షన్", "fancam": "ఫ్యాన్‌క్యామ్", "flip8": "ఫ్లిప్ ఎయిట్",
              "foldables": "ఫోల్డబుల్స్", "interpreter": "ఇంటర్‌ప్రెటర్", "m": "ఎం", "malware": "మాల్‌వేర్", "meals": "మీల్స్",
              "now": "నౌ", "nudge": "నడ్జ్", "pending": "పెండింగ్", "scam": "స్కామ్", "tab": "ట్యాబ్", "thread": "థ్రెడ్",
              "alerts": "అలర్ట్స్", "bad": "బ్యాడ్", "basics": "బేసిక్స్", "cardio": "కార్డియో", "care": "కేర్",
              "changelog": "చేంజ్‌లాగ్", "customise": "కస్టమైజ్", "diagnostics": "డయాగ్నస్టిక్స్", "done": "డన్", "down": "డౌన్",
              "eligible": "ఎలిజిబుల్", "expected": "ఎక్స్‌పెక్టెడ్", "gradually": "గ్రాడ్యువల్లీ", "guarantee": "గ్యారంటీ",
              "load": "లోడ్", "login": "లాగిన్", "newsroom": "న్యూస్‌రూమ్", "permissions": "పర్మిషన్స్", "player": "ప్లేయర్",
              "policy": "పాలసీ", "promise": "ప్రామిస్", "publish": "పబ్లిష్", "reframe": "రీఫ్రేమ్", "resize": "రీసైజ్",
              "sliders": "స్లైడర్స్", "sounds": "సౌండ్స్", "wise": "వైజ్", "fe": "ఎఫ్ ఈ", "members": "మెంబర్స్"})
_SM = {"a": "ఏ", "s": "ఎస్", "m": "ఎం", "f": "ఎఫ్"}
for _l, _t in _SM.items():
    for _n in list(range(5, 80)):
        for _suf, _st in (("", ""), ("e", " ఈ"), ("s", " ఎస్")):
            _code = "%s%02d%s" % (_l, _n, _suf) if _n < 10 else "%s%d%s" % (_l, _n, _suf)
            TERMS.setdefault(_code, _t + " " + (("జీరో " + en_int(_n)) if _n < 10 else en_int(_n)) + _st)

TERMS.update({"creative": "క్రియేటివ్", "document": "డాక్యుమెంట్", "scan": "స్కాన్", "studio": "స్టూడియో", "birthday": "బర్త్‌డే",
              "events": "ఈవెంట్స్", "friend": "ఫ్రెండ్", "headings": "హెడింగ్స్", "ideas": "ఐడియాస్", "image": "ఇమేజ్",
              "late": "లేట్", "over": "ఓవర్", "pages": "పేజెస్", "papers": "పేపర్స్", "tables": "టేబుల్స్"})

if __name__ == "__main__":
    for line in (sys.argv[1:] or [l.rstrip("\n") for l in sys.stdin if l.strip()]):
        s, unk = pronounce(line)
        print(s + (f"   [unknown: {', '.join(unk)}]" if unk else ""))


# 2026-11-12 (C3 iPad mini)
TERMS.update({"liquid": "లిక్విడ్", "retina": "రెటీనా", "water": "వాటర్", "resistance": "రెసిస్టెన్స్",
              "a17": "ఏ సెవెంటీన్", "a20": "ఏ ట్వెంటీ"})

# 2026-11-12 (long news: HomeView, Apple TV, OSTA, Xiaomi/Vivo watches)
TERMS.update({"a18": "ఏ ఎయిటీన్", "a19": "ఏ నైన్‌టీన్", "k100": "కే హండ్రెడ్", "o1": "ఓ వన్", "osta": "ఓస్టా",
              "s5": "ఎస్ ఫైవ్", "41mm": "ఫార్టీ వన్ ఎం ఎం", "5atm": "ఫైవ్ ఏ టీ ఎం", "tv": "టీవీ",
              "homeview": "హోమ్‌వ్యూ", "home": "హోమ్", "siri": "సిరి", "remote": "రిమోట్", "sofa": "సోఫా",
              "buy": "బై", "chat": "చాట్", "station": "స్టేషన్", "english": "ఇంగ్లీష్", "my": "మై",
              "news": "న్యూస్", "november": "నవంబర్", "off": "ఆఫ్", "white": "వైట్", "pay": "పే",
              "richard": "రిచర్డ్", "yu": "యూ", "xingmang": "షింగ్‌మాంగ్", "telugu": "తెలుగు",
              "konala": "కొనాలా", "vadda": "వద్దా", "available": "అవైలబుల్", "base": "బేస్", "box": "బాక్స్",
              "brand": "బ్రాండ్", "business": "బిజినెస్", "chairman": "ఛైర్మన్", "chance": "ఛాన్స్",
              "charge": "ఛార్జ్", "consumer": "కన్స్యూమర్", "event": "ఈవెంట్", "far-field": "ఫార్ ఫీల్డ్",
              "feeds": "ఫీడ్స్", "flat": "ఫ్లాట్", "gadgets": "గ్యాడ్జెట్స్", "just": "జస్ట్",
              "lovers": "లవర్స్", "maps": "మ్యాప్స్", "microphones": "మైక్రోఫోన్స్", "modes": "మోడ్స్",
              "offline": "ఆఫ్‌లైన్", "speaker": "స్పీకర్", "sports": "స్పోర్ట్స్", "surprise": "సర్‌ప్రైజ్",
              "trend": "ట్రెండ్", "user": "యూజర్", "watches": "వాచెస్"})
TERMS.update({"carl": "కార్ల్", "pei": "పెయ్", "december": "డిసెంబర్", "recorder": "రికార్డర్", "bonus": "బోనస్",
              "circle": "సర్కిల్", "device": "డివైస్", "gray": "గ్రే", "lights": "లైట్స్", "pink": "పింక్",
              "rose": "రోజ్", "ship": "షిప్", "silver": "సిల్వర్", "space": "స్పేస్", "starlight": "స్టార్‌లైట్",
              "voice": "వాయిస్", "ceo": "సీ ఈ ఓ"})
TERMS.update({"telangana": "తెలంగాణ", "loss": "లాస్", "unit": "యూనిట్", "watt-hours": "వాట్ అవర్స్",
              "zero": "జీరో"})

# 2026-11-12 (T4 best 5G phones under 15,000)
TERMS.update({"bold": "బోల్డ్", "ads": "యాడ్స్", "clean": "క్లీన్", "description": "డిస్క్రిప్షన్",
              "order": "ఆర్డర్", "links": "లింక్స్", "n2": "ఎన్ టూ", "n4": "ఎన్ ఫోర్", "a7": "ఏ సెవెన్",
              "ip64": "ఐ పీ సిక్స్టీ ఫోర్", "hertz": "హెర్ట్జ్", "pick": "పిక్"})

# 2026-11-12 (C4 AirPods 5 vs AirPods Pro 3)
TERMS.update({"hearing": "హియరింగ్", "noise": "నాయిస్", "test": "టెస్ట్", "calls": "కాల్స్",
              "cancellation": "క్యాన్సిలేషన్", "ear": "ఇయర్", "fit": "ఫిట్", "gym": "జిమ్",
              "in-ear": "ఇన్ ఇయర్", "open-ear": "ఓపెన్ ఇయర్", "sensing": "సెన్సింగ్", "tips": "టిప్స్",
              "workouts": "వర్కౌట్స్"})

# 2026-11-12 (C5 Samsung + Google Intelligent Eyewear)
TERMS.update({"gemini": "జెమినై", "gentle": "జెంటిల్", "monster": "మాన్‌స్టర్", "korea": "కొరియా",
              "meta": "మెటా", "ray-ban": "రే బాన్", "directions": "డైరెక్షన్స్", "frames": "ఫ్రేమ్స్",
              "glasses": "గ్లాసెస్", "import": "ఇంపోర్ట్", "menu": "మెనూ", "translate": "ట్రాన్స్‌లేట్"})

# 2026-11-13 (T3 iPhone cost per day)
TERMS.update({"17e": "సెవెంటీన్ ఈ", "divide": "డివైడ్", "foldable": "ఫోల్డబుల్", "worth": "వర్త్",
              "years": "ఇయర్స్", "duo": "డ్యూయో"})

# 2026-11-13 (T5 Apple HomeView)
TERMS.update({"calendar": "క్యాలెండర్", "control": "కంట్రోల్", "door": "డోర్", "face": "ఫేస్", "faces": "ఫేసెస్",
              "locks": "లాక్స్", "messages": "మెసేజెస్", "reminders": "రిమైండర్స్", "smart": "స్మార్ట్",
              "wall": "వాల్", "wow": "వావ్", "homeview": "హోమ్ వ్యూ"})

# 2026-11-13 (long: November Pixel Drop update explainer)
TERMS.update({"background": "బ్యాక్‌గ్రౌండ్", "calculator": "కాల్క్యులేటర్", "carrier": "క్యారియర్",
              "coach": "కోచ్", "drop": "డ్రాప్", "family": "ఫ్యామిలీ", "health": "హెల్త్", "hilight": "హైలైట్",
              "hindi": "హిందీ", "intelligence": "ఇంటెలిజెన్స్", "mode": "మోడ్", "notification": "నోటిఫికేషన్",
              "pixels": "పిక్సెల్స్", "rambler": "రాంబ్లర్", "real": "రియల్", "reps": "రెప్స్",
              "settings": "సెట్టింగ్స్", "software": "సాఫ్ట్‌వేర్", "system": "సిస్టమ్", "takeout": "టేక్‌అవుట్",
              "thursday": "థర్స్‌డే", "transit": "ట్రాన్సిట్", "unknown": "అన్‌నోన్", "wednesday": "వెడ్నెస్‌డే",
              "wi-fi": "వై ఫై", "active": "యాక్టివ్", "blog": "బ్లాగ్", "book": "బుక్", "by": "బై",
              "calendars": "క్యాలెండర్స్", "catch": "క్యాచ్", "chats": "చాట్స్", "connect": "కనెక్ట్",
              "contacts": "కాంటాక్ట్స్", "conversion": "కన్వర్షన్", "countdown": "కౌంట్‌డౌన్",
              "currency": "కరెన్సీ", "default": "డీఫాల్ట్", "details": "డీటెయిల్స్", "emails": "ఈమెయిల్స్",
              "favourite": "ఫేవరెట్", "focus": "ఫోకస్", "follow": "ఫాలో", "free": "ఫ్రీ", "glow": "గ్లో",
              "good": "గుడ్", "groceries": "గ్రోసరీస్", "icon": "ఐకాన్", "icons": "ఐకాన్స్",
              "install": "ఇన్‌స్టాల్", "language": "లాంగ్వేజ్", "languages": "లాంగ్వేజెస్", "location": "లొకేషన్",
              "log": "లాగ్", "look": "లుక్", "manage": "మేనేజ్", "markets": "మార్కెట్స్", "on": "ఆన్",
              "passwords": "పాస్‌వర్డ్స్", "phases": "ఫేజెస్", "proactive": "ప్రోయాక్టివ్", "regions": "రీజియన్స్",
              "reservation": "రిజర్వేషన్", "restart": "రీస్టార్ట్", "restaurant": "రెస్టారెంట్", "ride": "రైడ్",
              "routines": "రొటీన్స్", "search": "సెర్చ్", "select": "సెలెక్ట్", "share": "షేర్",
              "sharing": "షేరింగ్", "step": "స్టెప్", "styles": "స్టైల్స్", "subscription": "సబ్‌స్క్రిప్షన్",
              "suggestions": "సజెషన్స్", "summaries": "సమ్మరీస్", "summary": "సమ్మరీ", "tap": "ట్యాప్",
              "text": "టెక్స్ట్", "time": "టైమ్", "train": "ట్రైన్", "trip": "ట్రిప్", "typing": "టైపింగ్",
              "unlock": "అన్‌లాక్", "users": "యూజర్స్", "vacation": "వెకేషన్", "weight": "వెయిట్",
              "widget": "విడ్జెట్", "eta": "ఈ టీ ఏ", "uwb": "యూ డబ్ల్యూ బీ", "premium": "ప్రీమియం"})
# 2026-11-12 T1 (iPhone Name Recognition)
TERMS.update({"accessibility": "యాక్సెసిబిలిటీ", "name": "నేమ్", "office": "ఆఫీస్", "recognition": "రికగ్నిషన్",
              "set": "సెట్", "sound": "సౌండ్", "up": "అప్", "and": "అండ్", "bus": "బస్", "earphones": "ఇయర్‌ఫోన్స్",
              "list": "లిస్ట్", "miss": "మిస్", "music": "మ్యూజిక్", "record": "రికార్డ్", "setting": "సెట్టింగ్"})
# 2026-11-12 C1 (HyperOS 4)
TERMS.update({"about": "అబౌట్", "check": "చెక్", "f": "ఎఫ్", "lock": "లాక్", "note": "నోట్", "notes": "నోట్స్",
              "region": "రీజియన్", "backup": "బ్యాకప్", "dates": "డేట్స్", "eight": "ఎయిట్", "fifteen": "ఫిఫ్టీన్",
              "for": "ఫర్", "fourteen": "ఫోర్టీన్", "glass": "గ్లాస్", "lab": "ల్యాబ్", "light": "లైట్", "list": "లిస్ట్",
              "memo": "మెమో", "notifications": "నోటిఫికేషన్స్", "seventeen": "సెవెంటీన్", "soft": "సాఫ్ట్",
              "to-do": "టు డూ", "widgets": "విడ్జెట్స్", "stack": "స్టాక్"})
# 2026-11-12 T2 (Apple Support Community closing)
TERMS.update({"community": "కమ్యూనిటీ", "support": "సపోర్ట్", "com": "కామ్", "dot": "డాట్", "fix": "ఫిక్స్",
              "fixes": "ఫిక్సెస్", "forum": "ఫోరమ్", "help": "హెల్ప్", "posts": "పోస్ట్స్", "problems": "ప్రాబ్లమ్స్",
              "questions": "క్వశ్చన్స్", "repair": "రిపేర్", "save": "సేవ్", "start": "స్టార్ట్"})
# 2026-11-13 C2 (Apple Watch battle)
TERMS.update({"fitness": "ఫిట్‌నెస్", "score": "స్కోర్", "sleep": "స్లీప్", "steps": "స్టెప్స్", "tracking": "ట్రాకింగ్"})
# 2026-11-13 T4 (best soundbars under ₹15,000)
TERMS.update({"aavante": "ఆవాంటే", "cinema": "సినిమా", "ht-s20r": "హెచ్ టీ ఎస్ ట్వెంటీ ఆర్", "m.r.p": "ఎం ఆర్ పీ",
              "prime": "ప్రైమ్", "bar": "బార్", "boat": "బోట్", "center": "సెంటర్", "dialogues": "డైలాగ్స్",
              "room": "రూమ్", "separate": "సెపరేట్", "soundbars": "సౌండ్‌బార్స్", "soundbar": "సౌండ్‌బార్",
              "speakers": "స్పీకర్స్", "subwoofer": "సబ్‌వూఫర్", "sb510": "ఎస్ బీ ఫైవ్ టెన్",
              "5000da": "ఫైవ్ థౌజండ్ డీ ఏ"})
# 2026-11-13 C4 (Galaxy Buds4 Pro vs Buds4)
TERMS.update({"amazon.in": "అమెజాన్ డాట్ ఇన్", "buds4": "బడ్స్ ఫోర్", "better": "బెటర్", "metro": "మెట్రో",
              "seal": "సీల్", "tweeter": "ట్వీటర్", "woofer": "వూఫర్", "ip57": "ఐ పీ ఫిఫ్టీ సెవెన్",
              "ip54": "ఐ పీ ఫిఫ్టీ ఫోర్"})
# 2026-11-13 C5 (Ray-Ban Meta Gen 3 vs Gen 2)
TERMS.update({"action": "యాక్షన్", "press": "ప్రెస్", "style": "స్టైల్"})
# 2026-11-13 T1 (Google TV app phone remote)
TERMS.update({"pair": "పెయిర్", "quick": "క్విక్", "tvs": "టీవీస్", "add": "యాడ్", "code": "కోడ్",
              "cushions": "కుషన్స్", "keyboard": "కీబోర్డ్", "movie": "మూవీ", "nearby": "నియర్‌బై",
              "tension": "టెన్షన్", "volume": "వాల్యూమ్"})
# 2026-11-13 T2 (Amazon Alexa for Shopping)
TERMS.update({"alexa": "అలెక్సా", "history": "హిస్టరీ", "shopping": "షాపింగ్", "alert": "అలర్ట్",
              "compare": "కంపేర్", "confusion": "కన్‌ఫ్యూజన్", "discount": "డిస్కౌంట్"})
# 2026-11-13 C1 (OnePlus ColorOS 17)
TERMS.update({"guard": "గార్డ్", "oxygenos": "ఆక్సిజన్ ఓ ఎస్", "fake": "ఫేక్", "six": "సిక్స్", "smoothness": "స్మూత్‌నెస్",
              "swap": "స్వాప్", "three": "త్రీ", "twelve": "ట్వెల్వ్", "warning": "వార్నింగ్"})
# 2026-11-14 long (Gadget News: Google Wallet home key, realme service, QPR3, Redmi Note 18, Nothing)
TERMS.update({"4a": "ఫోర్ ఏ", "4b": "ఫోర్ బీ", "6a": "సిక్స్ ఏ", "absolute": "ఆబ్సల్యూట్", "akis": "ఆకిస్",
              "aliro": "అలీరో", "approach": "అప్రోచ్", "aqara": "అకారా", "august": "ఆగస్ట్", "centres": "సెంటర్స్",
              "centre": "సెంటర్", "day": "డే", "developer": "డెవలపర్", "disable": "డిసేబుల్", "evangelidis": "ఎవాంజెలిడిస్",
              "interiors": "ఇంటీరియర్స్", "keypad": "కీప్యాడ్", "labour": "లేబర్", "launcher": "లాంచర్", "nuki": "నూకీ",
              "preview": "ప్రివ్యూ", "public": "పబ్లిక్", "random": "రాండమ్", "schlage": "ష్లాగ్", "sense": "సెన్స్",
              "service": "సర్వీస్", "wallet": "వాలెట్", "branding": "బ్రాండింగ్", "bug": "బగ్", "certified": "సర్టిఫైడ్",
              "charges": "ఛార్జెస్", "cities": "సిటీస్", "cleaning": "క్లీనింగ్", "co-founder": "కో ఫౌండర్",
              "crashes": "క్రాషెస్", "database": "డేటాబేస్", "double": "డబుల్", "drain": "డ్రెయిన్", "engineers": "ఇంజనీర్స్",
              "genuine": "జెన్యూన్", "key": "కీ", "lineup": "లైనప్", "options": "ఆప్షన్స్", "panel": "ప్యానెల్",
              "parts": "పార్ట్స్", "plan": "ప్లాన్", "protector": "ప్రొటెక్టర్", "reboots": "రీబూట్స్", "repairs": "రిపేర్స్",
              "report": "రిపోర్ట్", "section": "సెక్షన్", "spare": "స్పేర్", "stable": "స్టేబుల్", "to": "టు",
              "toggle": "టాగుల్", "towns": "టౌన్స్", "useful": "యూస్‌ఫుల్", "version": "వెర్షన్", "watts": "వాట్స్",
              "way": "వే", "wear": "వేర్"})
# 2026-11-15 long (Weekly Roundup: HomeView, Apple TV 4K, Pixel Tag, Samsung eyewear, Pixel Drop, Alexa, vivo X500)
TERMS.update({"a": "ఏ", "airtag": "ఎయిర్‌ట్యాగ్", "airtel": "ఎయిర్‌టెల్", "basic": "బేసిక్", "echo": "ఎకో",
              "eyewear": "ఐవేర్", "facetime": "ఫేస్‌టైమ్", "fog": "ఫాగ్", "homepods": "హోమ్‌పాడ్స్",
              "intelligent": "ఇంటెలిజెంట్", "jio": "జియో", "kit": "కిట్", "kitchen": "కిచెన్", "movies": "మూవీస్",
              "multi": "మల్టీ", "parker": "పార్కర్", "photographer": "ఫోటోగ్రాఫర్", "privacy": "ప్రైవసీ",
              "s": "ఎస్", "safety": "సేఫ్టీ", "schneider": "ష్నైడర్", "south": "సౌత్", "stage": "స్టేజ్",
              "table": "టేబుల్", "warby": "వార్బీ", "wideband": "వైడ్‌బ్యాండ్", "assistant": "అసిస్టెంట్",
              "bedroom": "బెడ్‌రూమ్", "blur": "బ్లర్", "brands": "బ్రాండ్స్", "built": "బిల్ట్", "capture": "క్యాప్చర్",
              "car": "కార్", "case": "కేస్", "cell": "సెల్", "coin": "కాయిన్", "colour": "కలర్",
              "connections": "కనెక్షన్స్", "content": "కంటెంట్", "data": "డేటా", "decoder": "డీకోడర్", "deep": "డీప్",
              "degree": "డిగ్రీ", "designs": "డిజైన్స్", "devices": "డివైసెస్", "direction": "డైరెక్షన్",
              "dollars": "డాలర్స్", "doubt": "డౌట్", "ecosystem": "ఎకోసిస్టమ్", "eighteen": "ఎయిటీన్",
              "experience": "ఎక్స్‌పీరియన్స్", "finding": "ఫైండింగ్", "five": "ఫైవ్", "format": "ఫార్మాట్",
              "future": "ఫ్యూచర్", "grams": "గ్రామ్స్", "graphics": "గ్రాఫిక్స్", "group": "గ్రూప్", "guess": "గెస్",
              "hundred": "హండ్రెడ్", "iphones": "ఐఫోన్స్", "in": "ఇన్", "internet": "ఇంటర్నెట్", "item": "ఐటమ్",
              "items": "ఐటమ్స్", "lighting": "లైటింగ్", "moment": "మొమెంట్", "money": "మనీ", "mount": "మౌంట్",
              "nineteen": "నైన్‌టీన్", "pack": "ప్యాక్", "perfect": "పర్ఫెక్ట్", "personal": "పర్సనల్",
              "precision": "ప్రెసిషన్", "prices": "ప్రైసెస్", "product": "ప్రోడక్ట్", "quality": "క్వాలిటీ",
              "release": "రిలీజ్", "return": "రిటర్న్", "rollout": "రోల్‌అవుట్", "rule": "రూల్", "shop": "షాప్",
              "sign": "సైన్", "silent": "సైలెంట్", "stainless": "స్టెయిన్‌లెస్", "steel": "స్టీల్",
              "storefronts": "స్టోర్‌ఫ్రంట్స్", "streaming": "స్ట్రీమింగ్", "suggest": "సజెస్ట్", "surround": "సరౌండ్",
              "tasks": "టాస్క్స్", "ten": "టెన్", "thirteen": "థర్టీన్", "thirty": "థర్టీ", "trick": "ట్రిక్",
              "try": "ట్రై", "tuning": "ట్యూనింగ్", "turn": "టర్న్", "two": "టూ", "view": "వ్యూ",
              "warranty": "వారంటీ", "week": "వీక్", "s10": "ఎస్ టెన్", "cr2032": "సీ ఆర్ ట్వెంటీ థర్టీ టూ",
              "x500": "ఎక్స్ ఫైవ్ హండ్రెడ్"})

# 2026-11-16 (long news: Reno 17, Xiaomi 18 Pro global, Edge 70 Neo, Lava Probuds, Apple glasses)
TERMS.update({"7s": "సెవెన్ ఎస్", "13mm": "థర్టీన్ ఎం ఎం", "bloomberg": "బ్లూమ్‌బర్గ్", "blue": "బ్లూ",
              "cosmic": "కాస్మిక్", "velvet": "వెల్వెట్", "red": "రెడ్", "gurman": "గర్మన్", "mark": "మార్క్",
              "italy": "ఇటలీ", "june": "జూన్", "nov": "నవంబర్", "probuds": "ప్రోబడ్స్", "xplore": "ఎక్స్‌ప్లోర్",
              "recent": "రీసెంట్", "consider": "కన్సిడర్", "dark": "డార్క్", "green": "గ్రీన్",
              "drivers": "డ్రైవర్స్", "edit": "ఎడిట్", "link": "లింక్", "listing": "లిస్టింగ్", "page": "పేజ్",
              "retail": "రీటైల్", "welcome": "వెల్కమ్", "ip69k": "ఐ పీ సిక్స్టీ నైన్ కే", "wwdc": "డబ్ల్యూ డబ్ల్యూ డీ సీ",
              "ifa": "ఐ ఎఫ్ ఏ", "anc": "ఏ ఎన్ సీ", "ois": "ఓ ఐ ఎస్", "hint": "హింట్"})

# 2026-11-18 (long verdict: Xiaomi 18 Pro series global)
TERMS.update({"75mm": "సెవెంటీ ఫైవ్ ఎం ఎం", "asia": "ఏషియా", "bright": "బ్రైట్", "cable": "కేబుల్", "compact": "కాంపాక్ట్",
              "creators": "క్రియేటర్స్", "france": "ఫ్రాన్స్", "french": "ఫ్రెంచ్", "front": "ఫ్రంట్", "gimmick": "గిమ్మిక్",
              "gorilla": "గొరిల్లా", "philippines": "ఫిలిప్పీన్స్", "presse-citron": "ప్రెస్ సిట్రాన్", "september": "సెప్టెంబర్",
              "today": "టుడే", "ultra-wide": "అల్ట్రా వైడ్", "victus": "విక్టస్", "videos": "వీడియోస్", "angles": "యాంగిల్స్",
              "auto": "ఆటో", "best": "బెస్ట్", "buyer": "బయ్యర్", "cards": "కార్డ్స్", "chips": "చిప్స్", "degrees": "డిగ్రీస్",
              "direct": "డైరెక్ట్", "early": "ఎర్లీ", "euro": "యూరో", "exciting": "ఎక్సైటింగ్", "final": "ఫైనల్", "fps": "ఎఫ్ పీ ఎస్",
              "games": "గేమ్స్", "heavy": "హెవీ", "lens": "లెన్స్", "night": "నైట్", "numbers": "నంబర్స్", "offers": "ఆఫర్స్",
              "option": "ఆప్షన్", "part": "పార్ట్", "ranking": "ర్యాంకింగ్", "ready": "రెడీ", "rival": "రైవల్", "rupees": "రూపీస్",
              "samples": "శాంపిల్స్", "shadows": "షాడోస్", "size": "సైజ్", "sky": "స్కై", "taxes": "టాక్సెస్",
              "technology": "టెక్నాలజీ", "tests": "టెస్ట్స్", "very": "వెరీ", "vlogs": "వ్లాగ్స్", "wallpapers": "వాల్‌పేపర్స్"})
TERMS.update({"x10": "ఎక్స్ టెన్", "xl": "ఎక్స్ ఎల్"})

# 2026-11-19 (long news: Apple Maps India, Gemini Tasks, One UI 9.5 beta, Honor Watch 6 Pro, GTA 6)
TERMS.update({"appointments": "అపాయింట్‌మెంట్స్", "around": "అరౌండ్", "bengali": "బెంగాలీ", "biggest": "బిగ్గెస్ట్",
              "ceramic": "సెరామిక్", "delhi": "ఢిల్లీ", "download": "డౌన్‌లోడ్", "email": "ఈమెయిల్", "first": "ఫస్ట్",
              "hyderabad": "హైదరాబాద్", "indian": "ఇండియన్", "kannada": "కన్నడ", "malayalam": "మలయాళం",
              "marathi": "మరాఠీ", "medications": "మెడికేషన్స్", "members": "మెంబర్స్", "mindful": "మైండ్‌ఫుల్",
              "mumbai": "ముంబై", "one": "వన్", "payments": "పేమెంట్స్", "petrol": "పెట్రోల్",
              "photography": "ఫోటోగ్రఫీ", "playstation": "ప్లేస్టేషన్", "railways": "రైల్వేస్", "roads": "రోడ్స్",
              "road": "రోడ్", "rockstar": "రాక్‌స్టార్", "standard": "స్టాండర్డ్", "tamil": "తమిళ్", "task": "టాస్క్",
              "tasks": "టాస్క్స్", "ultimate": "అల్టిమేట్", "walking": "వాకింగ్", "xbox": "ఎక్స్ బాక్స్",
              "agent": "ఏజెంట్", "always-on": "ఆల్వేస్ ఆన్", "analyse": "అనలైజ్", "bezel": "బెజెల్", "bills": "బిల్స్",
              "boards": "బోర్డ్స్", "bugs": "బగ్స్", "buildings": "బిల్డింగ్స్", "card": "కార్డ్", "cardiac": "కార్డియాక్",
              "console": "కన్సోల్", "controls": "కంట్రోల్స్", "custom": "కస్టమ్", "daily": "డైలీ", "delete": "డిలీట్",
              "detail": "డీటెయిల్", "dust": "డస్ట్", "edition": "ఎడిషన్", "example": "ఎగ్జాంపుల్",
              "examples": "ఎగ్జాంపుల్స్", "fans": "ఫ్యాన్స్", "fingerprint": "ఫింగర్‌ప్రింట్", "floating": "ఫ్లోటింగ్",
              "forward": "ఫార్వర్డ్", "frame": "ఫ్రేమ్", "hide": "హైడ్", "join": "జాయిన్", "journaling": "జర్నలింగ్",
              "journeys": "జర్నీస్", "labels": "లేబుల్స్", "landmarks": "ల్యాండ్‌మార్క్స్", "lane": "లేన్",
              "limit": "లిమిట్", "local": "లోకల్", "long": "లాంగ్", "mistakes": "మిస్టేక్స్", "online": "ఆన్‌లైన్",
              "parks": "పార్క్స్", "permission": "పర్మిషన్", "presets": "ప్రీసెట్స్", "pressure": "ప్రెషర్",
              "program": "ప్రోగ్రామ్", "pump": "పంప్", "reset": "రీసెట్", "right": "రైట్", "route": "రూట్",
              "routes": "రూట్స్", "run": "రన్", "sandbox": "శాండ్‌బాక్స్", "shortcut": "షార్ట్‌కట్",
              "spending": "స్పెండింగ్", "stop": "స్టాప్", "stops": "స్టాప్స్", "streets": "స్ట్రీట్స్",
              "tandem": "టాండమ్", "target": "టార్గెట్", "transport": "ట్రాన్స్‌పోర్ట్", "ip69": "ఐ పీ సిక్స్టీ నైన్",
              "ip68": "ఐ పీ సిక్స్టీ ఎయిట్", "gta": "జీ టీ ఏ", "ps5": "పీ ఎస్ ఫైవ్"})
TERMS.update({"3d": "త్రీ డీ", "us": "యూ ఎస్", "uk": "యూ కే", "ar": "ఏ ఆర్", "pc": "పీ సీ"})
TERMS.update({"2a": "టూ ఏ", "3a": "త్రీ ఏ", "4a": "ఫోర్ ఏ", "4b": "ఫోర్ బీ", "9to5google": "నైన్ టు ఫైవ్ గూగుల్",
              "away": "అవే", "cashify": "క్యాషిఫై", "collections": "కలెక్షన్స్", "collector": "కలెక్టర్",
              "essential": "ఎసెన్షియల్", "explainer": "ఎక్స్‌ప్లెయినర్", "explainers": "ఎక్స్‌ప్లెయినర్స్",
              "gallery": "గ్యాలరీ", "geist": "గైస్ట్", "glyph": "గ్లిఫ్", "gooey": "గూయీ", "h": "హెచ్",
              "micrographics": "మైక్రోగ్రాఫిక్స్", "mobile": "మొబైల్", "play": "ప్లే", "recents": "రీసెంట్స్",
              "secure": "సెక్యూర్", "theme": "థీమ్", "timer": "టైమర్", "adjustable": "అడ్జస్టబుల్",
              "batch": "బ్యాచ్", "batches": "బ్యాచెస్", "breaks": "బ్రేక్స్", "clockfaces": "క్లాక్‌ఫేసెస్",
              "coding": "కోడింగ్", "disconnect": "డిస్కనెక్ట్", "effects": "ఎఫెక్ట్స్", "emoji": "ఎమోజీ",
              "file": "ఫైల్", "files": "ఫైల్స్", "filters": "ఫిల్టర్స్", "font": "ఫాంట్", "fun": "ఫన్",
              "groups": "గ్రూప్స్", "homescreen": "హోమ్‌స్క్రీన్", "improve": "ఇంప్రూవ్", "improved": "ఇంప్రూవ్డ్",
              "indicator": "ఇండికేటర్", "information": "ఇన్ఫర్మేషన్", "interesting": "ఇంట్రెస్టింగ్",
              "layouts": "లేఅవుట్స్", "longest": "లాంగెస్ట్", "major": "మేజర్", "mid": "మిడ్", "move": "మూవ్",
              "panels": "ప్యానెల్స్", "phased": "ఫేజ్డ్", "question": "క్వెశ్చన్", "recording": "రికార్డింగ్",
              "redesign": "రీడిజైన్", "schedule": "షెడ్యూల్", "screenshots": "స్క్రీన్‌షాట్స్",
              "sensitive": "సెన్సిటివ్", "stickers": "స్టిక్కర్స్", "swipe": "స్వైప్", "tint": "టింట్",
              "transcribe": "ట్రాన్స్‌క్రైబ్", "transparent": "ట్రాన్స్‌పరెంట్", "upgrades": "అప్‌గ్రేడ్స్",
              "waitlist": "వెయిట్‌లిస్ట్", "wallpaper": "వాల్‌పేపర్", "web": "వెబ్"})
TERMS.update({"qr": "క్యూ ఆర్", "hdr": "హెచ్ డీ ఆర్", "cmf": "సీ ఎం ఎఫ్"})
TERMS.update({"9n": "నైన్ ఎన్", "axis": "యాక్సిస్", "bank": "బ్యాంక్", "be": "బీ", "c": "సీ", "cart": "కార్ట్",
              "creator": "క్రియేటర్", "croma": "క్రోమా", "deal": "డీల్", "deals": "డీల్స్", "fold8": "ఫోల్డ్ ఎయిట్",
              "friday": "ఫ్రైడే", "hi": "హై", "it's": "ఇట్స్", "july": "జూలై", "omnibook": "ఓమ్నీబుక్", "pre": "ప్రీ",
              "proart": "ప్రోఆర్ట్", "res": "రెస్", "social": "సోషల్", "tagline": "ట్యాగ్‌లైన్",
              "wabetainfo": "డబ్ల్యూ ఏ బీటా ఇన్ఫో", "wh-ch530": "ఫైవ్ థర్టీ",
              "wh-ch730n": "సెవెన్ థర్టీ ఎన్", "watch9": "వాచ్ నైన్", "whatsapp": "వాట్సాప్",
              "yoga": "యోగా", "z": "జెడ్", "audio": "ఆడియో", "bookings": "బుకింగ్స్", "cancelling": "క్యాన్సిలింగ్",
              "cashback": "క్యాష్‌బ్యాక్", "developers": "డెవలపర్స్", "discounts": "డిస్కౌంట్స్",
              "e-commerce": "ఈ కామర్స్", "editors": "ఎడిటర్స్", "headphones": "హెడ్‌ఫోన్స్", "instant": "ఇన్‌స్టంట్",
              "laptops": "ల్యాప్‌టాప్స్", "media": "మీడియా", "multipoint": "మల్టీపాయింట్", "noted": "నోటెడ్",
              "present": "ప్రెజెంట్", "roundup": "రౌండప్", "savings": "సేవింగ్స్", "shops": "షాప్స్", "tip": "టిప్",
              "weekly": "వీక్లీ"})
TERMS.update({"nvidia": "ఎన్‌విడియా", "ldac": "ఎల్ డాక్"})
TERMS.update({"rtx": "ఆర్ టీ ఎక్స్", "n1x": "ఎన్ వన్ ఎక్స్", "idc": "ఐ డీ సీ", "xps": "ఎక్స్ పీ ఎస్",
              "icici": "ఐ సీ ఐ సీ ఐ", "p14": "పీ ఫోర్టీన్", "cpu": "సీ పీ యూ"})
TERMS.update({"ambient": "యాంబియెంట్", "australia": "ఆస్ట్రేలియా", "canada": "కెనడా", "dual": "డ్యూయల్",
              "dual-language": "డ్యూయల్ లాంగ్వేజ్", "electricity": "ఎలక్ట్రిసిటీ", "grocery": "గ్రాసరీ",
              "hydrogen": "హైడ్రోజన్", "japan": "జపాన్", "pillars": "పిల్లర్స్", "school": "స్కూల్",
              "wild": "వైల్డ్", "advanced": "అడ్వాన్స్‌డ్", "after": "ఆఫ్టర్", "appointment": "అపాయింట్‌మెంట్",
              "arrows": "యారోస్", "band": "బ్యాండ్", "before": "బిఫోర్", "bill": "బిల్", "chatbot": "చాట్‌బాట్",
              "checkout": "చెకౌట్", "classes": "క్లాసెస్", "complaint": "కంప్లైంట్", "confirmation": "కన్ఫర్మేషన్",
              "curved": "కర్వ్డ్", "detailed": "డీటెయిల్డ్", "earcup": "ఇయర్‌కప్", "euros": "యూరోస్", "fail": "ఫెయిల్",
              "friends": "ఫ్రెండ్స్", "guesses": "గెసెస్", "journey": "జర్నీ", "levels": "లెవెల్స్",
              "message": "మెసేజ్", "microsite": "మైక్రోసైట్", "mics": "మైక్స్", "mid-range": "మిడ్ రేంజ్",
              "navigation": "నావిగేషన్", "sales": "సేల్స్", "selfies": "సెల్ఫీస్", "selling": "సెల్లింగ్",
              "signboards": "సైన్‌బోర్డ్స్", "special": "స్పెషల్", "stores": "స్టోర్స్",
              "street-level": "స్ట్రీట్ లెవెల్", "travel": "ట్రావెల్", "viewfinder": "వ్యూఫైండర్", "yuan": "యువాన్"})
TERMS.update({"18e": "ఎయిటీన్ ఈ", "etnews": "ఈటీ న్యూస్", "february": "ఫిబ్రవరి", "loading": "లోడింగ్",
              "march": "మార్చ్", "marya": "మార్యా", "mate": "మేట్", "next": "నెక్స్ట్", "nipun": "నిపుణ్",
              "attach": "అటాచ్", "head": "హెడ్", "plans": "ప్లాన్స్", "purple": "పర్పుల్",
              "reporter": "రిపోర్టర్", "reverse": "రివర్స్", "seconds": "సెకండ్స్", "weather": "వెదర్",
              "year": "ఇయర్"})
TERMS.update({"x8": "ఎక్స్ ఎయిట్", "gt2": "జీ టీ టూ"})

# 2026-11-24 (long news: Edge 70 Neo India, Mate X8, Magic9 Pro Max, ColorOS 17, Nothing Ear note)
TERMS.update({"13s": "థర్టీన్ ఎస్", "7i": "సెవెన్ ఐ", "harmonyos": "హార్మనీ ఓ ఎస్", "hollywood": "హాలీవుడ్",
              "k13x": "కే థర్టీన్ ఎక్స్", "kirin": "కిరిన్", "lilac": "లైలాక్", "magic9": "మ్యాజిక్ నైన్",
              "milky": "మిల్కీ", "mountain": "మౌంటెన్", "pantone": "ప్యాంటోన్", "reno14": "రెనో ఫోర్టీన్",
              "sage": "సేజ్", "corner": "కార్నర్", "cover": "కవర్", "crease": "క్రీస్", "highlight": "హైలైట్",
              "incoming": "ఇన్‌కమింగ్", "layer": "లేయర్", "magnetic": "మాగ్నెటిక్", "meetings": "మీటింగ్స్",
              "mm": "ఎం ఎం", "patch": "ప్యాచ్", "phase-wise": "ఫేజ్ వైజ్", "powerful": "పవర్‌ఫుల్",
              "priority": "ప్రయారిటీ", "quad-curved": "క్వాడ్ కర్వ్డ్", "ringgit": "రింగిట్",
              "security": "సెక్యూరిటీ", "sixty": "సిక్స్టీ", "slim": "స్లిమ్", "splashes": "స్ప్లాషెస్",
              "superb": "సూపర్బ్", "teleconverter": "టెలికన్వర్టర్", "variant": "వేరియంట్"})
TERMS.update({"lytia": "లిటియా", "arri": "ఆరి", "x7": "ఎక్స్ సెవెన్", "n3": "ఎన్ త్రీ", "k14": "కే ఫోర్టీన్",
              "f33": "ఎఫ్ థర్టీ త్రీ", "f31": "ఎఫ్ థర్టీ వన్", "f29": "ఎఫ్ ట్వెంటీ నైన్", "g200": "జీ టూ హండ్రెడ్",
              "ninety-fifty": "నైన్టీ ఫిఫ్టీ"})

# 2026-11-25 (long verdict: Motorola Edge 70 Neo vs Edge 70 Pro, POCO X8 Power)
TERMS.update({"adreno": "అడ్రినో", "april": "ఏప్రిల్", "comment": "కామెంట్", "corning": "కార్నింగ్", "cost": "కాస్ట్",
              "eraser": "ఇరేజర్", "heat": "హీట్", "hello": "హలో", "instagram": "ఇన్‌స్టాగ్రామ్", "kids": "కిడ్స్",
              "magic": "మ్యాజిక్", "military": "మిలిటరీ", "netflix": "నెట్‌ఫ్లిక్స్", "no": "నో",
              "reimagine": "రీఇమాజిన్", "reliance": "రిలయన్స్", "scroll": "స్క్రోల్", "silk": "సిల్క్",
              "unblur": "అన్‌బ్లర్", "youtube": "యూట్యూబ్", "acetate": "అసిటేట్", "autofocus": "ఆటోఫోకస్",
              "balance": "బ్యాలెన్స్", "bit": "బిట్", "body": "బాడీ", "butter": "బటర్", "bypass": "బైపాస్",
              "chamber": "ఛాంబర్", "claims": "క్లెయిమ్స్", "combo": "కాంబో", "comparison": "కంపారిజన్",
              "cooling": "కూలింగ్", "curated": "క్యూరేటెడ్", "durability": "డ్యూరబిలిటీ", "effective": "ఎఫెక్టివ్",
              "explain": "ఎక్స్‌ప్లెయిన్", "fastest": "ఫాస్టెస్ట్", "feel": "ఫీల్", "finish": "ఫినిష్",
              "gigahertz": "గిగాహెర్ట్జ్", "grade": "గ్రేడ్", "leather": "లెదర్", "life": "లైఫ్",
              "microsd": "మైక్రో ఎస్ డీ", "millimetre": "మిల్లీమీటర్", "millimetres": "మిల్లీమీటర్స్",
              "nanometre": "నానోమీటర్", "olive": "ఆలివ్", "one-line": "వన్ లైన్", "overpriced": "ఓవర్‌ప్రైస్డ్",
              "playback": "ప్లేబ్యాక్", "reputable": "రెప్యుటబుల్", "rest": "రెస్ట్", "safe": "సేఫ్",
              "same": "సేమ్", "shade": "షేడ్", "skin": "స్కిన్", "slot": "స్లాట్", "slow": "స్లో", "spec": "స్పెక్",
              "square": "స్క్వేర్", "stereo": "స్టీరియో", "takeaway": "టేక్‌అవే", "tones": "టోన్స్", "tools": "టూల్స్",
              "trade-off": "ట్రేడ్ ఆఫ్", "validated": "వ్యాలిడేటెడ్", "vapor": "వేపర్", "vote": "వోట్",
              "websites": "వెబ్‌సైట్స్"})
TERMS.update({"always": "ఆల్వేస్", "apex": "ఏపెక్స్", "capulet": "కాప్యులెట్", "coal": "కోల్", "cricket": "క్రికెట్",
              "ember": "ఎంబర్", "eternal": "ఎటర్నల్", "genius": "జీనియస్", "junction": "జంక్షన్",
              "kukatpally": "కూకట్‌పల్లి", "lake": "లేక్", "mall": "మాల్", "namaskaram": "నమస్కారం", "orange": "ఆరెంజ్",
              "pre-book": "ప్రీ బుక్", "pre-booking": "ప్రీ బుకింగ్", "shore": "షోర్", "smoke": "స్మోక్",
              "titanium": "టైటానియం", "y": "వై", "at": "ఎట్", "birds": "బర్డ్స్", "calling": "కాలింగ్",
              "e-store": "ఈ స్టోర్", "engraving": "ఎన్‌గ్రేవింగ్", "exchange": "ఎక్స్‌ఛేంజ్", "extenders": "ఎక్స్‌టెండర్స్",
              "motion": "మోషన్", "opening": "ఓపెనింగ్", "passion": "ప్యాషన్", "playlist": "ప్లేలిస్ట్",
              "sessions": "సెషన్స్", "strap": "స్ట్రాప్"})
TERMS.update({"apo": "ఏ పీ ఓ", "l910": "ఎల్ నైన్ టెన్", "9600": "నైంటీ సిక్స్ హండ్రెడ్", "9600m": "నైంటీ సిక్స్ హండ్రెడ్ ఎమ్",
              "upi": "యూ పీ ఐ"})
TERMS.update({"abhishek": "అభిషేక్", "yadav": "యాదవ్", "airport": "ఎయిర్‌పోర్ట్", "animation": "యానిమేషన్", "axiata": "ఆక్సియాటా",
              "builders": "బిల్డర్స్", "communications": "కమ్యూనికేషన్స్", "flow": "ఫ్లో", "living": "లివింగ్", "gan": "గ్యాన్",
              "go": "గో", "indus": "ఇండస్", "land": "ల్యాండ్", "rise": "రైజ్", "sarvam": "సర్వం", "unisoc": "యూనిసాక్",
              "verizon": "వెరైజన్", "partner": "పార్ట్‌నర్", "petaflop": "పెటాఫ్లాప్", "platform": "ప్లాట్‌ఫామ్",
              "roaming": "రోమింగ్", "unified": "యూనిఫైడ్", "omnibook": "ఆమ్నీబుక్"})
TERMS.update({"fp4": "ఎఫ్ పీ ఫోర్", "ir": "ఐ ఆర్", "hdmi": "హెచ్ డీ ఎమ్ ఐ", "9863a": "నైంటీ ఎయిట్ సిక్స్‌టీ త్రీ ఏ",
              "hmd": "హెచ్ ఎమ్ డీ", "sim": "సిమ్", "ota": "ఓ టీ ఏ", "shocking": "షాకింగ్"})
# 2026-11-30 kv T1 (Windows clipboard history)
TERMS.update({"v": "వీ", "copies": "కాపీస్", "copy": "కాపీ", "hidden": "హిడెన్", "paste": "పేస్ట్", "pin": "పిన్"})
# 2026-11-30 kv T4 (earbuds under Rs 2,500)
TERMS.update({"3r": "త్రీ ఆర్", "buds": "బడ్స్", "ion": "అయాన్", "nirvana": "నిర్వాణా", "db": "డీ బీ",
              "hybrid": "హైబ్రిడ్", "latency": "లేటెన్సీ", "low": "లో", "t310": "టీ త్రీ టెన్"})
# 2026-12-01 kv long (buying guide: phones under Rs 20,000)
TERMS.update({"3.5mm": "త్రీ పాయింట్ ఫైవ్ ఎం ఎం", "f70e": "ఎఫ్ సెవెంటీ ఈ", "all-rounder": "ఆల్ రౌండర్", "choice": "ఛాయిస్",
              "different": "డిఫరెంట్", "g67": "జీ సిక్స్టీ సెవెన్", "headphone": "హెడ్‌ఫోన్", "important": "ఇంపార్టెంట్",
              "jack": "జాక్", "me": "మీ", "notify": "నోటిఫై", "of": "ఆఫ్", "opinion": "ఒపీనియన్", "out": "అవుట్",
              "pinned": "పిన్డ్", "rules": "రూల్స్", "scrolling": "స్క్రోలింగ్", "seller": "సెల్లర్", "shake": "షేక్",
              "stock": "స్టాక్", "trusted": "ట్రస్టెడ్"})
TERMS.update({"m17": "ఎం సెవెంటీన్", "z10r": "జెడ్ టెన్ ఆర్", "z11": "జెడ్ ఎలెవెన్", "hd+": "హెచ్ డీ ప్లస్", "hd": "హెచ్ డీ",
              "ip65": "ఐ పీ సిక్స్టీ ఫైవ్", "ip54": "ఐ పీ ఫిఫ్టీ ఫోర్"})
TERMS.update({"knox": "నాక్స్", "vault": "వాల్ట్", "splash": "స్ప్లాష్"})
TERMS.update({"dreame": "డ్రీమీ", "ecovacs": "ఎకోవాక్స్", "eureka": "యురేకా", "forbes": "ఫోర్బ్స్", "laser": "లేజర్",
              "lidar": "లైడార్", "mapping": "మ్యాపింగ్", "smartclean": "స్మార్ట్ క్లీన్", "carpet": "కార్పెట్", "mop": "మాప్",
              "robot": "రోబో", "runtime": "రన్ టైమ్", "suction": "సక్షన్", "vacuum": "వాక్యూమ్"})
TERMS.update({"ilife": "ఐలైఫ్", "v20": "వీ ట్వెంటీ", "deebot": "డీబాట్", "y1": "వై వన్", "d10": "డీ టెన్"})
# 2026-12-02 kv long (vivo X500 Pro full verdict)
TERMS.update({"grip": "గ్రిప్", "imaging": "ఇమేజింగ్", "accessory": "యాక్సెసరీ", "adapter": "అడాప్టర్", "aperture": "అపర్చర్",
              "checks": "చెక్స్", "class": "క్లాస్", "compromise": "కాంప్రమైజ్", "dimming": "డిమ్మింగ్", "expect": "ఎక్స్‌పెక్ట్",
              "fibre": "ఫైబర్", "focal": "ఫోకల్", "length": "లెంగ్త్", "match": "మ్యాచ్", "paper": "పేపర్", "party": "పార్టీ",
              "ppi": "పీ పీ ఐ", "setup": "సెటప్", "sources": "సోర్సెస్", "stands": "స్టాండ్స్", "tempered": "టెంపర్డ్",
              "thickness": "థిక్‌నెస్", "third": "థర్డ్", "tight": "టైట్", "ultrasonic": "అల్ట్రాసోనిక్"})
TERMS.update({"x300": "ఎక్స్ త్రీ హండ్రెడ్", "lyt": "ఎల్ వై టీ", "dac": "డీ ఏ సీ", "v3": "వీ త్రీ", "vs1": "వీ ఎస్ వన్"})
TERMS.update({"airdrop": "ఎయిర్‌డ్రాప్", "aluminum": "అల్యూమినమ్", "aluminium": "అల్యూమినియం", "armor": "ఆర్మర్",
              "assist": "అసిస్ట్", "engine": "ఇంజిన్", "magsafe": "మ్యాగ్‌సేఫ్", "neural": "న్యూరల్",
              "nightography": "నైటోగ్రఫీ", "qi2": "క్యూ ఐ టూ", "shield": "షీల్డ్", "boxes": "బాక్సులు",
              "buttons": "బటన్స్", "comparisons": "కంపారిజన్స్", "confuse": "కన్ఫ్యూజ్", "excellent": "ఎక్సలెంట్",
              "function": "ఫంక్షన్", "functions": "ఫంక్షన్స్", "last": "లాస్ట్", "outdoor": "అవుట్‌డోర్",
              "percent": "పర్సెంట్", "pets": "పెట్స్", "points": "పాయింట్స్", "round": "రౌండ్", "shots": "షాట్స్"})

# 2026-12-07 kv long (update list: ColorOS 17 December, OPPO / OnePlus / realme)
TERMS.update({"4s": "ఫోర్ ఎస్", "adaptive": "అడాప్టివ్", "architecture": "ఆర్కిటెక్చర్", "banking": "బ్యాంకింగ్",
              "christmas": "క్రిస్మస్", "enhanced": "ఎన్‌హాన్స్‌డ్", "exact": "ఎగ్జాక్ట్", "genshin": "గెన్‌షిన్",
              "impact": "ఇంపాక్ట్", "lists": "లిస్ట్స్", "matte": "మ్యాట్", "n": "ఎన్", "narzo": "నార్జో",
              "october": "అక్టోబర్", "p": "పీ", "pilot": "పైలట్", "scheduling": "షెడ్యూలింగ్",
              "synthetic": "సింథెటిక్", "team": "టీమ్", "answer": "ఆన్సర్", "automatic": "ఆటోమేటిక్",
              "context": "కాంటెక్స్ట్", "detect": "డిటెక్ట్", "disclaimer": "డిస్‌క్లెయిమర్", "editions": "ఎడిషన్స్",
              "feedback": "ఫీడ్‌బ్యాక్", "gift": "గిఫ్ట్", "launches": "లాంచెస్", "month": "మంత్", "panic": "ప్యానిక్",
              "popular": "పాపులర్", "post": "పోస్ట్", "prompt": "ప్రాంప్ట్", "quarter": "క్వార్టర్", "range": "రేంజ్",
              "reply": "రిప్లై", "scams": "స్కామ్స్", "track": "ట్రాక్", "4x": "ఫోర్ ఎక్స్", "13x": "థర్టీన్ ఎక్స్",
              "16x": "సిక్స్‌టీన్ ఎక్స్", "14x": "ఫోర్టీన్ ఎక్స్", "3x": "త్రీ ఎక్స్", "80x": "ఎయిటీ ఎక్స్",
              "100x": "హండ్రెడ్ ఎక్స్", "16t": "సిక్స్‌టీన్ టీ", "6t": "సిక్స్ టీ", "4r": "ఫోర్ ఆర్", "12r": "ట్వెల్వ్ ఆర్",
              "13r": "థర్టీన్ ఆర్", "k": "కే", "fs": "ఎఫ్ ఎస్", "se": "ఎస్ ఈ", "ce": "సీ ఈ"})

# 2026-12-09 kv long (Full Verdict: Motorola Signature 27 India)
TERMS.update({"arcticmesh": "ఆర్కిటిక్ మెష్", "bass": "బేస్", "beebom": "బీబామ్", "canva": "కాన్వా", "copilot": "కోపైలట్",
              "create": "క్రియేట్", "dxomark": "డీ ఎక్స్ ఓ మార్క్", "grapheneos": "గ్రాఫీన్ ఓ ఎస్", "hi-res": "హై రెస్",
              "hot": "హాట్", "hotstar": "హాట్‌స్టార్", "l": "ఎల్", "ladakh": "లడఖ్", "movement": "మూవ్‌మెంట్",
              "perplexity": "పర్‌ప్లెక్సిటీ", "qira": "కీరా", "resale": "రీసేల్", "silicon": "సిలికాన్", "tactical": "టాక్టికల్",
              "tech": "టెక్", "terms": "టర్మ్స్", "turbopower": "టర్బో పవర్", "weave": "వీవ్", "accessories": "యాక్సెసరీస్",
              "aerospace": "ఏరోస్పేస్", "assured": "అష్యూర్డ్", "brightest": "బ్రైటెస్ట్", "brushed": "బ్రష్డ్",
              "buyback": "బైబ్యాక్", "carbon": "కార్బన్", "categories": "కేటగిరీస్", "centimetres": "సెంటీమీటర్స్",
              "claim": "క్లెయిమ్", "coaxial": "కోయాక్సియల్", "contents": "కంటెంట్స్", "diamond": "డైమండ్",
              "efficiency": "ఎఫిషియెన్సీ", "enthusiasts": "ఎంథూసియాస్ట్స్", "fingerprints": "ఫింగర్‌ప్రింట్స్",
              "finishes": "ఫినిషెస్", "freeze": "ఫ్రీజ్", "gel": "జెల్", "highlights": "హైలైట్స్",
              "improvements": "ఇంప్రూవ్‌మెంట్స్", "jets": "జెట్స్", "lenses": "లెన్సెస్", "lifespan": "లైఫ్‌స్పాన్",
              "marks": "మార్క్స్", "metres": "మీటర్స్", "mixed": "మిక్స్‌డ్", "net": "నెట్", "package": "ప్యాకేజ్",
              "proof": "ప్రూఫ్", "rare": "రేర్", "ratings": "రేటింగ్స్", "resistant": "రెసిస్టెంట్", "segment": "సెగ్మెంట్",
              "shot": "షాట్", "smartwatches": "స్మార్ట్‌వాచెస్", "territory": "టెరిటరీ", "textile": "టెక్స్‌టైల్",
              "texture": "టెక్స్చర్", "tie": "టై", "variable": "వేరియబుల్", "versus": "వర్సెస్", "voices": "వాయిసెస్",
              "waterproof": "వాటర్‌ప్రూఫ్"})

# 2026-12-13 kv long (Weekly Roundup Dec 7-13)
TERMS.update({"america": "అమెరికా", "andhra": "ఆంధ్ర", "canyon": "కాన్యన్", "gamer": "గేమర్", "indonesia": "ఇండోనేషియా",
              "mist": "మిస్ట్", "pune": "పూణే", "rupay": "రూపే", "t": "టీ", "trade": "ట్రేడ్", "universal": "యూనివర్సల్",
              "unlimited": "అన్‌లిమిటెడ్", "assisted": "అసిస్టెడ్", "availability": "అవైలబిలిటీ", "battle": "బ్యాటిల్",
              "capacity": "కెపాసిటీ", "credit": "క్రెడిట్", "fan": "ఫ్యాన్", "fifty": "ఫిఫ్టీ", "interview": "ఇంటర్వ్యూ",
              "invites": "ఇన్వైట్స్", "listening": "లిసనింగ్", "pickup": "పికప్", "pounds": "పౌండ్స్",
              "principles": "ప్రిన్సిపుల్స్", "products": "ప్రోడక్ట్స్", "recordings": "రికార్డింగ్స్", "resellers": "రీసెల్లర్స్",
              "session": "సెషన్", "stories": "స్టోరీస్", "story": "స్టోరీ", "transcript": "ట్రాన్స్‌క్రిప్ట్", "viewers": "వ్యూయర్స్",
              "visit": "విజిట్", "weekend": "వీకెండ్", "wheelchair": "వీల్‌చెయిర్"})

# 2026-12-14 kv long (update list: realme ColorOS 17 India)
TERMS.update({"70s": "సెవెంటీ ఎస్", "80s": "ఎయిటీ ఎస్", "candidate": "క్యాండిడేట్", "dream": "డ్రీమ్",
              "laminar": "లామినార్", "osee": "ఓ సీ", "p3x": "పీ త్రీ ఎక్స్", "p4s": "పీ ఫోర్ ఎస్", "p4x": "పీ ఫోర్ ఎక్స్",
              "bars": "బార్స్", "channels": "ఛానెల్స్", "collection": "కలెక్షన్", "composition": "కంపోజిషన్",
              "development": "డెవలప్‌మెంట్", "dots": "డాట్స్", "elastic": "ఎలాస్టిక్", "path": "పాత్", "places": "ప్లేసెస్",
              "tone": "టోన్", "tool": "టూల్", "translucent": "ట్రాన్స్‌లూసెంట్", "7t": "సెవెన్ టీ",
              "p4": "పీ ఫోర్", "p4r": "పీ ఫోర్ ఆర్", "p3": "పీ త్రీ", "c83": "సీ ఎయిటీ త్రీ", "70t": "సెవెంటీ టీ",
              "q1": "క్యూ వన్"})
