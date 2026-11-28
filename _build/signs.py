"""Original SVG renderings of Indian standard road signs (IRC:67 shapes and colours).

Each sign is drawn from simple primitives on a 100x100 canvas. These are Driver.in's own
drawings of public standard signs, not copies of any publication's artwork.
"""
RED, BLUE, INK, WHITE = "#C8202F", "#1F4E9E", "#1E2326", "#FFFFFF"


def _svg(inner, label):
    return ('<svg class="sign-svg" viewBox="0 0 100 100" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">%s</svg>'
            % (label.replace('"', "'"), inner))


# ---------- frames ----------
def prohibit(g, slash=False):
    s = '<circle cx="50" cy="50" r="44" fill="#fff" stroke="%s" stroke-width="9"/>' % RED + g
    if slash:
        s += '<line x1="20" y1="20" x2="80" y2="80" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % RED
    return s


def compulsory(g):
    return '<circle cx="50" cy="50" r="46" fill="%s"/><circle cx="50" cy="50" r="42" fill="none" stroke="#fff" stroke-width="2.5"/>' % BLUE + g


def caution(g):
    return ('<path d="M50 9 L93 85 H7 Z" fill="#fff" stroke="%s" stroke-width="8" stroke-linejoin="round"/>' % RED) + g


def info(g):
    return '<rect x="6" y="6" width="88" height="88" rx="9" fill="%s"/><rect x="11" y="11" width="78" height="78" rx="6" fill="none" stroke="#fff" stroke-width="2"/>' % BLUE + g


# ---------- glyphs (colour c) ----------
def arrow_up(c, t=""):
    return '<path d="M50 20 L70 44 H57 V80 H43 V44 H30 Z" fill="%s"%s/>' % (c, (' transform="%s"' % t) if t else "")


def turn_left(c, t=""):
    tr = (' transform="%s"' % t) if t else ""
    return ('<g%s><path d="M60 82 V52 a14 14 0 0 0 -14 -14 H40" fill="none" stroke="%s" stroke-width="12"/>'
            '<path d="M42 23 V53 L22 38 Z" fill="%s"/></g>' % (tr, c, c))


def uturn(c):
    return ('<path d="M62 80 V44 a13 13 0 0 0 -26 0 V58" fill="none" stroke="%s" stroke-width="10"/>'
            '<path d="M24 55 H48 L36 72 Z" fill="%s"/>' % (c, c))


def car(c, x=0, y=0, s=1):
    return ('<g transform="translate(%s %s) scale(%s)" fill="%s"><path d="M22 58 l7 -13 q2 -4 7 -4 h28 q5 0 7 4 l7 13 v11 h-56z"/>'
            '<circle cx="34" cy="70" r="7" fill="%s"/><circle cx="66" cy="70" r="7" fill="%s"/>'
            '<circle cx="34" cy="70" r="2.5" fill="#fff"/><circle cx="66" cy="70" r="2.5" fill="#fff"/>'
            '<path d="M33 54 l4 -8 h26 l4 8z" fill="#fff" opacity=".85"/></g>' % (x, y, s, c, c, c))


def car_top(c, x):
    return ('<g fill="%s"><rect x="%s" y="28" width="17" height="40" rx="5"/>'
            '<rect x="%s" y="35" width="11" height="8" rx="2" fill="#fff"/><rect x="%s" y="54" width="11" height="6" rx="2" fill="#fff"/></g>'
            % (c, x, x + 3, x + 3))


def horn(c):
    return ('<path d="M26 44 h10 l22 -14 v40 l-22 -14 h-10 z" fill="%s"/>'
            '<path d="M64 40 q6 10 0 20 M70 34 q10 16 0 32" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (c, c))


def person(c, x=0, y=0, s=1):
    return ('<g transform="translate(%s %s) scale(%s)" stroke="%s" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            '<circle cx="52" cy="25" r="6" fill="%s" stroke="none"/><path d="M51 34 L47 54 L39 72 M47 54 L58 72 M50 38 L39 49 M50 38 L61 47"/></g>'
            % (x, y, s, c, c))


def bicycle(c, x=0, y=0, s=1):
    return ('<g transform="translate(%s %s) scale(%s)" stroke="%s" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="31" cy="63" r="11"/><circle cx="69" cy="63" r="11"/>'
            '<path d="M31 63 L44 43 H62 L69 63 M44 43 L51 63 L31 63 M40 37 h9 M58 37 h8 l-4 6"/></g>' % (x, y, s, c))


def truck(c):
    return ('<g fill="%s"><rect x="20" y="36" width="38" height="28" rx="2"/><path d="M60 44 h11 l9 10 v10 h-20z"/>'
            '<circle cx="32" cy="68" r="6.5"/><circle cx="68" cy="68" r="6.5"/></g>'
            '<circle cx="32" cy="68" r="2.4" fill="#fff"/><circle cx="68" cy="68" r="2.4" fill="#fff"/>' % c)


def bus(c):
    return ('<g fill="%s"><rect x="22" y="30" width="56" height="36" rx="6"/><circle cx="34" cy="69" r="6"/><circle cx="66" cy="69" r="6"/></g>'
            '<g fill="#fff"><rect x="27" y="35" width="12" height="11" rx="2"/><rect x="43" y="35" width="12" height="11" rx="2"/><rect x="59" y="35" width="13" height="11" rx="2"/></g>' % c)


def text(t, c, size=30, y=61, w=900):
    return '<text x="50" y="%s" text-anchor="middle" font-family="Overpass,Arial,sans-serif" font-weight="%s" font-size="%s" fill="%s">%s</text>' % (y, w, size, c, t)


def stroke(d, c, w=10):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="butt" stroke-linejoin="round"/>' % (d, c, w)


# cautionary glyphs sit lower (triangle centroid ~ y 58)
CAUTION = {
    "right-curve": stroke("M42 80 V64 Q42 46 62 40", INK, 10),
    "left-curve": stroke("M58 80 V64 Q58 46 38 40", INK, 10),
    "right-hairpin": stroke("M38 80 V52 a12 12 0 0 1 24 0 V70", INK, 8),
    "left-hairpin": stroke("M62 80 V52 a12 12 0 0 0 -24 0 V70", INK, 8),
    "reverse-bend": stroke("M42 80 C42 68 58 68 58 58 C58 48 42 48 42 36", INK, 8),
    "side-road-left": stroke("M56 81 V34 M56 58 H33", INK, 9),
    "side-road-right": stroke("M44 81 V34 M44 58 H67", INK, 9),
    "y-intersection": stroke("M50 81 V60 M50 60 L35 38 M50 60 L65 38", INK, 9),
    "t-intersection": stroke("M28 44 H72 M50 44 V80", INK, 10),
    "cross-road": stroke("M50 32 V81 M30 58 H70", INK, 10),
    "roundabout": ('<circle cx="50" cy="59" r="13" fill="none" stroke="%s" stroke-width="6"/>'
                   '<path d="M37 47 l-6 -9 l11 1z M66 54 l10 -2 l-5 10z M45 75 l-2 9 l9 -5z" fill="%s"/>' % (INK, INK)),
    "school-ahead": person(INK, -5, 18, .66) + person(INK, 17, 25, .56),
    "pedestrian-crossing": person(INK, 0, 14, .78) + '<path d="M26 80 h48" stroke="%s" stroke-width="5" stroke-dasharray="6 4"/>' % INK,
    "cycle-crossing": bicycle(INK, 14, 20, .72),
    "cattle": ('<g transform="translate(0 -5)" fill="%s"><path d="M28 54 h30 a6 6 0 0 1 6 6 v6 h-3 v12 h-5 v-12 h-20 v12 h-5 v-12 h-3z"/>'
               '<path d="M63 50 h9 l5 6 l-4 5 h-9z"/><path d="M66 50 l-3 -6 M72 50 l3 -6" stroke="%s" stroke-width="2.5"/></g>' % (INK, INK)),
    "falling-rocks": ('<path d="M24 80 V40 h14 l7 16 l-7 24z" fill="%s"/><circle cx="56" cy="54" r="5" fill="%s"/>'
                      '<circle cx="63" cy="66" r="4" fill="%s"/><circle cx="55" cy="76" r="5" fill="%s"/>' % (INK, INK, INK, INK)),
    "narrow-road": stroke("M38 81 L44 64 V38 M62 81 L56 64 V38", INK, 6),
    "narrow-bridge": stroke("M34 38 L41 46 V70 L34 80 M66 38 L59 46 V70 L66 80", INK, 6),
    "hump": stroke("M20 74 H36 Q50 48 64 74 H80", INK, 7),
    "dangerous-dip": stroke("M20 56 H36 Q50 84 64 56 H80", INK, 7),
    "slippery-road": car(INK, 22, 16, .56) + stroke("M30 75 q5 -6 10 0 t10 0 M52 75 q5 -6 10 0 t10 0", INK, 3.2),
    "loose-gravel": car(INK, 22, 14, .56) + ''.join('<circle cx="%s" cy="%s" r="2.6" fill="%s"/>' % (x, y, INK) for x, y in [(34, 74), (43, 71), (52, 75), (61, 71), (68, 75), (39, 78), (57, 78)]),
    "men-at-work": ('<g transform="translate(0 -3)"><g stroke="%s" stroke-width="5" stroke-linecap="round" fill="none"><circle cx="42" cy="40" r="5" fill="%s" stroke="none"/>'
                    '<path d="M42 47 L47 61 L41 76 M47 61 L56 76 M44 51 L57 56 L67 72"/></g><path d="M58 80 Q68 66 78 80z" fill="%s"/></g>' % (INK, INK, INK)),
    "steep-ascent": '<path d="M22 79 H78 V50 Z" fill="%s"/>' % INK + text("10%", INK, 13, 52, 800).replace('x="50"', 'x="40"'),
    "steep-descent": '<path d="M22 79 H78 L22 50 Z" fill="%s"/>' % INK + text("10%", INK, 13, 52, 800).replace('x="50"', 'x="60"'),
    "gap-in-median": stroke("M42 36 V52 M42 64 V81 M58 36 V81", INK, 8),
    "guarded-crossing": ('<g stroke="%s" stroke-width="5"><path d="M24 54 H76 M24 66 H76"/><path d="M30 44 V78 M50 44 V78 M70 44 V78" stroke-width="6"/></g>' % INK),
    "unguarded-crossing": ('<g transform="translate(0 -5)"><g fill="%s"><path d="M24 74 V54 h12 v-9 h7 v9 h18 l8 10 v10z"/><rect x="40" y="42" width="6" height="6"/></g>'
                           '<circle cx="34" cy="76" r="5" fill="%s" stroke="#fff" stroke-width="2"/><circle cx="58" cy="76" r="5" fill="%s" stroke="#fff" stroke-width="2"/></g>' % (INK, INK, INK)),
}


def _build():
    S = []

    def add(i, cat, en, hi, note, inner):
        S.append({"id": i, "cat": cat, "en": en, "hi": hi, "note": note, "svg": _svg(inner, en)})

    # ---- mandatory / regulatory ----
    add("stop", "mandatory", "Stop", "रुकिए",
        "Stop completely at the line, look both ways, then go only when the way is clear.",
        '<path d="M31 6 H69 L94 31 V69 L69 94 H31 L6 69 V31 Z" fill="%s" stroke="#fff" stroke-width="3"/>' % RED + text("STOP", WHITE, 24, 59))
    add("give-way", "mandatory", "Give way", "रास्ता दीजिए",
        "Slow down and let traffic on the main road pass before you enter.",
        '<path d="M8 12 H92 L50 90 Z" fill="#fff" stroke="%s" stroke-width="8" stroke-linejoin="round"/>' % RED)
    add("no-entry", "mandatory", "No entry", "प्रवेश निषेध",
        "Vehicles must not enter this road from this side (usually the exit of a one-way road).",
        '<circle cx="50" cy="50" r="46" fill="%s"/><rect x="20" y="42" width="60" height="16" rx="2" fill="#fff"/>' % RED)
    add("straight-prohibited", "mandatory", "Straight prohibited", "सीधे जाना मना है",
        "You may not drive straight ahead. Turn left or right as allowed.", prohibit(arrow_up(INK), True))
    add("left-turn-prohibited", "mandatory", "Left turn prohibited", "बाएँ मुड़ना मना है",
        "Turning left is not allowed at this junction.", prohibit(turn_left(INK), True))
    add("right-turn-prohibited", "mandatory", "Right turn prohibited", "दाएँ मुड़ना मना है",
        "Turning right is not allowed at this junction.", prohibit(turn_left(INK, "translate(100 0) scale(-1 1)"), True))
    add("u-turn-prohibited", "mandatory", "U-turn prohibited", "यू-टर्न मना है",
        "Do not turn back here. Find a junction where U-turns are allowed.", prohibit(uturn(INK), True))
    add("overtaking-prohibited", "mandatory", "Overtaking prohibited", "ओवरटेक करना मना है",
        "Do not pass the vehicle ahead until this restriction ends.", prohibit(car_top(RED, 30) + car_top(INK, 53)))
    add("horn-prohibited", "mandatory", "Horn prohibited", "हॉर्न बजाना मना है",
        "Silence zone, usually near hospitals and schools. Do not sound the horn.", prohibit(horn(INK), True))
    add("no-parking", "mandatory", "No parking", "पार्किंग निषेध",
        "You may stop briefly to pick up or drop, but you must not park here.", prohibit(text("P", INK, 46, 66), True))
    add("no-stopping", "mandatory", "No stopping or standing", "रुकना या खड़े होना मना है",
        "Do not stop at all here, not even briefly.",
        prohibit('<path d="M24 24 L76 76 M76 24 L24 76" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % RED))
    add("pedestrians-prohibited", "mandatory", "Pedestrians prohibited", "पैदल चलना मना है",
        "People on foot are not allowed on this road.", prohibit(person(INK, 0, 2, .95), True))
    add("cycles-prohibited", "mandatory", "Cycles prohibited", "साइकिल चलाना मना है",
        "Bicycles may not use this road.", prohibit(bicycle(INK, 5, 4, .9), True))
    add("trucks-prohibited", "mandatory", "Trucks prohibited", "ट्रक का प्रवेश निषेध",
        "Goods vehicles may not enter.", prohibit(truck(INK), True))
    add("speed-limit", "mandatory", "Maximum speed limit (50 km/h)", "अधिकतम गति सीमा (50 किमी/घं)",
        "Do not exceed the number shown, in km/h.", prohibit(text("50", INK, 34, 62)))
    add("height-limit", "mandatory", "Height limit (3.5 m)", "ऊँचाई सीमा (3.5 मी)",
        "Vehicles taller than the figure shown may not pass.",
        prohibit(text("3.5m", INK, 21, 58) + '<path d="M50 20 l-7 9 h14z M50 80 l-7 -9 h14z" fill="%s"/>' % INK))
    add("width-limit", "mandatory", "Width limit (2 m)", "चौड़ाई सीमा (2 मी)",
        "Vehicles wider than the figure shown may not pass.",
        prohibit(text("2m", INK, 22, 58) + '<path d="M20 50 l9 -7 v14z M80 50 l-9 -7 v14z" fill="%s"/>' % INK))
    add("load-limit", "mandatory", "Load limit (5 t)", "भार सीमा (5 टन)",
        "Vehicles heavier than the laden weight shown may not enter.", prohibit(text("5t", INK, 32, 61)))
    add("restriction-ends", "mandatory", "Restriction ends", "प्रतिबंध समाप्त",
        "The previous restriction (speed, overtaking etc.) no longer applies.",
        '<circle cx="50" cy="50" r="44" fill="#fff" stroke="%s" stroke-width="3"/>' % INK +
        '<path d="M24 70 L70 24 M30 76 L76 30 M27 73 L73 27" stroke="%s" stroke-width="2.6"/>' % INK)
    add("ahead-only", "mandatory", "Compulsory ahead only", "केवल सीधे जाएँ",
        "You must drive straight ahead.", compulsory(arrow_up(WHITE)))
    add("turn-left", "mandatory", "Compulsory turn left", "अनिवार्य बाएँ मुड़ें",
        "You must turn left.", compulsory(turn_left(WHITE)))
    add("turn-right", "mandatory", "Compulsory turn right", "अनिवार्य दाएँ मुड़ें",
        "You must turn right.", compulsory(turn_left(WHITE, "translate(100 0) scale(-1 1)")))
    add("keep-left", "mandatory", "Compulsory keep left", "बाएँ रहें",
        "Pass on the left side of the island or obstruction.", compulsory(arrow_up(WHITE, "rotate(-135 50 50)")))
    add("cycle-track", "mandatory", "Compulsory cycle track", "अनिवार्य साइकिल पथ",
        "Cyclists must use this track.", compulsory(bicycle(WHITE, 4, 2, .92)))
    add("sound-horn", "mandatory", "Compulsory sound horn", "अनिवार्य हॉर्न बजाएँ",
        "Sound the horn here, typically before a blind curve on hill roads.", compulsory(horn(WHITE)))

    # ---- cautionary ----
    C = [
        ("right-curve", "Right hand curve", "दाहिना मोड़", "The road bends right ahead. Slow down before the curve."),
        ("left-curve", "Left hand curve", "बायाँ मोड़", "The road bends left ahead. Slow down before the curve."),
        ("right-hairpin", "Right hairpin bend", "दाहिना हेयरपिन मोड़", "A very sharp U-shaped bend to the right. Use a low gear."),
        ("left-hairpin", "Left hairpin bend", "बायाँ हेयरपिन मोड़", "A very sharp U-shaped bend to the left. Use a low gear."),
        ("reverse-bend", "Right reverse bend", "दाहिना उल्टा मोड़", "Two bends in opposite directions, first to the right."),
        ("side-road-left", "Side road left", "बाईं ओर सड़क", "A side road joins from the left. Watch for vehicles entering."),
        ("side-road-right", "Side road right", "दाईं ओर सड़क", "A side road joins from the right. Watch for vehicles entering."),
        ("y-intersection", "Y-intersection", "Y-चौराहा", "The road splits into two ahead."),
        ("t-intersection", "T-intersection", "T-चौराहा", "The road ends at a junction ahead. You will have to turn."),
        ("cross-road", "Cross road", "चौराहा", "A crossroad ahead. Be ready to give way."),
        ("roundabout", "Roundabout", "गोल चक्कर", "A roundabout ahead. Give way to traffic already on it."),
        ("school-ahead", "School ahead", "आगे स्कूल है", "Children may cross. Slow down and do not sound the horn."),
        ("pedestrian-crossing", "Pedestrian crossing", "पैदल पार पथ", "A zebra crossing ahead. Be ready to stop for people crossing."),
        ("cycle-crossing", "Cycle crossing", "साइकिल पार पथ", "Cyclists cross the road ahead."),
        ("cattle", "Cattle", "पशु", "Animals may be on the road. Slow down."),
        ("falling-rocks", "Falling rocks", "गिरती चट्टानें", "Rocks may fall or lie on the road. Do not stop under the slope."),
        ("narrow-road", "Narrow road ahead", "आगे सड़क संकरी है", "The road gets narrower. Adjust speed and position."),
        ("narrow-bridge", "Narrow bridge", "संकरा पुल", "A narrow bridge ahead. Give way to vehicles already on it."),
        ("hump", "Hump or rough road", "स्पीड ब्रेकर / उबड़-खाबड़ सड़क", "A speed hump or rough surface ahead. Slow down."),
        ("dangerous-dip", "Dangerous dip", "खतरनाक गड्ढा", "A sudden dip in the road ahead."),
        ("slippery-road", "Slippery road", "फिसलन भरी सड़क", "The surface may be slippery. Brake gently and avoid sudden steering."),
        ("loose-gravel", "Loose gravel", "बिखरी बजरी", "Loose stones on the road. Slow down; they reduce grip and may fly up."),
        ("men-at-work", "Men at work", "कार्य प्रगति पर है", "Road works ahead. Slow down and follow the signs."),
        ("steep-ascent", "Steep ascent", "खड़ी चढ़ाई", "A steep climb ahead. Choose a lower gear."),
        ("steep-descent", "Steep descent", "खड़ी ढलान", "A steep downhill ahead. Use a low gear to control speed."),
        ("gap-in-median", "Gap in median", "डिवाइडर में अंतराल", "A break in the divider ahead where vehicles may cross or turn."),
        ("guarded-crossing", "Guarded level crossing", "रक्षित रेलवे फाटक", "A railway crossing with gates ahead. Stop when the gate closes."),
        ("unguarded-crossing", "Unguarded level crossing", "अरक्षित रेलवे फाटक", "A railway crossing without gates. Stop, look both ways, then cross."),
    ]
    for i, en, hi, note in C:
        add(i, "cautionary", en, hi, note, caution(CAUTION[i]))

    # ---- informatory ----
    add("hospital", "informatory", "Hospital", "अस्पताल", "A hospital is nearby. Keep noise down.",
        info('<rect x="30" y="26" width="40" height="48" rx="3" fill="#fff"/>' + text("H", BLUE, 40, 64)))
    add("first-aid", "informatory", "First aid post", "प्राथमिक चिकित्सा", "First aid is available here.",
        info('<rect x="28" y="28" width="44" height="44" fill="#fff"/><path d="M44 34 h12 v10 h10 v12 h-10 v10 h-12 v-10 h-10 v-12 h10z" fill="%s"/>' % RED))
    add("fuel", "informatory", "Petrol pump", "पेट्रोल पंप", "Fuel station ahead.",
        info('<g fill="#fff"><rect x="32" y="28" width="24" height="46" rx="3"/><rect x="28" y="72" width="32" height="6"/></g>'
             '<rect x="36" y="33" width="16" height="11" fill="%s"/><path d="M56 38 h6 l6 8 v20 a4 4 0 0 1 -8 0 v-10 h-4" fill="none" stroke="#fff" stroke-width="4"/>' % BLUE))
    add("parking", "informatory", "Parking", "पार्किंग", "You may park here.", info(text("P", WHITE, 60, 72)))
    add("eating-place", "informatory", "Eating place", "भोजनालय", "Food available ahead.",
        info('<path d="M38 26 v18 a5 5 0 0 0 10 0 v-18 M43 44 v30 M60 26 c-8 6 -8 22 0 26 v22" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>'))
    add("light-refreshment", "informatory", "Light refreshment", "जलपान", "Tea, snacks or drinks available.",
        info('<path d="M30 40 h34 v14 a14 14 0 0 1 -14 14 h-6 a14 14 0 0 1 -14 -14z" fill="#fff"/>'
             '<path d="M64 44 h5 a6 6 0 0 1 0 12 h-5" fill="none" stroke="#fff" stroke-width="4"/><rect x="28" y="72" width="40" height="5" rx="2" fill="#fff"/>'))
    add("resting-place", "informatory", "Resting place", "विश्राम स्थल", "A place to rest is available.",
        info('<path d="M24 50 L50 28 L76 50 Z" fill="#fff"/><rect x="32" y="50" width="36" height="24" fill="#fff"/><rect x="45" y="58" width="10" height="16" fill="%s"/>' % BLUE))
    add("telephone", "informatory", "Public telephone", "सार्वजनिक टेलीफोन", "A telephone is available.",
        info('<path d="M34 28 c-6 4 -8 10 -4 20 c5 12 12 20 24 24 c8 3 13 0 16 -5 l-9 -8 c-2 2 -5 3 -8 1 c-5 -3 -9 -8 -11 -13 c-1 -3 0 -5 2 -7 l-6 -12z" fill="#fff"/>'))
    return S


SIGNS = _build()
BY_ID = {s["id"]: s for s in SIGNS}
CAT_LABEL = {
    "mandatory": ("Mandatory signs", "आज्ञात्मक चिन्ह", "Red circles prohibit, blue discs order you to do something. Breaking them is an offence."),
    "cautionary": ("Cautionary signs", "सावधानी सूचक चिन्ह", "Red triangles warn of a hazard ahead so you can slow down in time."),
    "informatory": ("Informatory signs", "सूचनात्मक चिन्ह", "Blue rectangles tell you about facilities and directions."),
}
