from typing import Any

COCONUT_GENERAL_INFO = {
    "title": "About the Coconut Palm (Cocos nucifera)",
    "points": [
        "Coconut palms thrive in warm, humid tropical climates with well-drained sandy or loamy soil and full sunlight.",
        "A healthy mature palm produces 12–14 new fronds per year; each frond stays active for roughly 2.5–3 years.",
        "Balanced nutrition (NPK + Magnesium + Boron) and good drainage around the root zone are the strongest defenses against leaf diseases.",
        "Regularly inspect the crown, spindle leaf, and lower fronds for spots, yellowing, webbing, or stem oozing so issues are caught early.",
    ],
}

DISEASE_GUIDE: dict[str, dict[str, Any]] = {
    "Healthy": {
        "about": (
            "Your coconut leaf looks healthy with vibrant foliage and no signs of fungal lesions, "
            "pest feeding, or wilt symptoms. Healthy fronds maximize photosynthesis and nut yield."
        ),
        "medicine": "No chemical treatment or medicine is required.",
        "instructions": [
            "Continue regular watering during dry spells (40–50 liters every 4–5 days for mature palms).",
            "Apply recommended organic manure (25–50 kg compost/FYM) and balanced NPK + Magnesium sulfate annually around the basin.",
            "Keep the palm basin weed-free and ensure rainwater does not stagnate near the trunk.",
            "Inspect the crown every 2–3 weeks to catch early pest or fungal activity.",
        ],
    },
    "Gray Leaf Spot": {
        "about": (
            "Gray Leaf Spot (caused by the fungus Pestalotiopsis palmarum) appears as small yellow-brown spots "
            "that enlarge into oval gray-white lesions with dark brown margins on older leaves."
        ),
        "medicine": (
            "Copper oxychloride (0.3% / 3 g per liter of water) or Mancozeb (0.25% / 2.5 g per liter), "
            "paired with Potassium (Muriate of Potash) soil supplementation."
        ),
        "instructions": [
            "Prune and safely burn or remove severely infected lower leaves to reduce fungal spore spread.",
            "Mix 3 g of Copper oxychloride (or 2.5 g Mancozeb) per 1 liter of clean water.",
            "Spray thoroughly over both upper and lower surfaces of the affected and surrounding fronds.",
            "Repeat the spray after 15 days if humid/rainy weather continues.",
            "Apply recommended Potash fertilizer to the root basin, as potassium deficiency worsens Gray Leaf Spot.",
        ],
    },
    "Leaf Rot": {
        "about": (
            "Leaf Rot is a fungal complex (commonly Colletotrichum, Exserohilum, and Fusarium) that attacks "
            "the tender unopened spindle leaf, causing blackening, rotting, and shredded leaflets."
        ),
        "medicine": (
            "Hexaconazole 5% EC (2 ml per liter of water) or Mancozeb (3 g per liter), "
            "or a biocontrol paste/spray of Pseudomonas fluorescens."
        ),
        "instructions": [
            "Carefully cut away only the badly rotted portions of the spindle and adjacent young leaves.",
            "Prepare the fungicidal solution (2 ml Hexaconazole or 3 g Mancozeb per 1 liter of water).",
            "Pour or spray about 300–500 ml of the solution directly into the central crown/spindle leaf axil.",
            "Apply twice at a 15-day interval, especially before and after heavy monsoon rains.",
            "Avoid overhead splashing and improve drainage around the palm base.",
        ],
    },
    "Bud Rot": {
        "about": (
            "Bud Rot (caused by Phytophthora palmivora) is a serious disease of the central growing bud. "
            "The central spindle turns pale/yellow, wilts, and emits a foul odor when pulled."
        ),
        "medicine": (
            "Bordeaux paste (10%) or Copper oxychloride paste for wound dressing, "
            "plus Metalaxyl-Mancozeb (2 g per liter) or Potassium phosphonate drench."
        ),
        "instructions": [
            "Act immediately: remove the rotting central spindle tissue cleanly down to healthy white tissue.",
            "Clean the crown cavity and apply Bordeaux paste (or Copper oxychloride paste) generously onto the cut surface.",
            "Cover the treated crown loosely with a polythene sheet or rain cap during heavy rain to keep the paste from washing off.",
            "Spray adjacent healthy palms prophylactically with 1% Bordeaux mixture or Copper oxychloride (3 g/L).",
            "If the growing point is completely destroyed and dead, remove the palm to protect neighboring trees.",
        ],
    },
    "Bud Root Dropping": {
        "about": (
            "Bud & Root Dropping reflects severe stress in the crown and root system—often linked to "
            "waterlogging, root rot fungi, or nutrient/boron imbalance—causing premature frond and nut drop."
        ),
        "medicine": (
            "Trichoderma viride enriched organic manure (for root zone) + Carbendazim/Copper oxychloride drench (2–3 g/L) "
            "and Borax (50 g per palm) if boron deficiency is present."
        ),
        "instructions": [
            "Open a shallow circular basin (1.5 m radius) around the trunk and remove any stagnant water.",
            "Drench the root zone with Copper oxychloride (3 g/L) or Trichoderma-enriched compost (5 kg compost + 50 g Trichoderma).",
            "Ensure a 15-day gap between chemical fungicide drenching and applying beneficial Trichoderma.",
            "Supplement the soil with 50 g Borax and balanced NPK once new root growth stabilizes.",
            "Monitor the central spindle weekly for recovery.",
        ],
    },
    "Stem Bleeding": {
        "about": (
            "Stem Bleeding (caused by the fungus Thielaviopsis paradoxa) produces dark reddish-brown gummy liquid "
            "oozing from cracks in the lower trunk, which dries into black crusts and weakens internal tissue."
        ),
        "medicine": (
            "Tridemorph / Calixin (5%) or Hexaconazole / Carbendazim paste for bark painting, "
            "plus Coal tar or Bordeaux paste sealant and Trichoderma neem cake in the soil."
        ),
        "instructions": [
            "Use a clean chisel to carefully scrape out all discolored, bleeding bark tissue until healthy white-yellow tissue appears.",
            "Collect and burn the scraped infected bark away from the garden.",
            "Paint the cleaned wound with Hexaconazole/Carbendazim solution (5 g/L) or 5% Calixin.",
            "After 1–2 days, seal the treated surface with coal tar or Bordeaux paste to block rain and borers.",
            "Apply 5 kg of neem cake enriched with Trichoderma harzianum into the root basin.",
        ],
    },
    "Coconut Caterpillar Infestation (caterpillars)": {
        "about": (
            "Black-headed caterpillar (Opisina arenosella) larvae feed inside silken galleries on the underside "
            "of leaflets, leaving scorched, dried patches across lower and middle fronds."
        ),
        "medicine": (
            "Biological control using parasitoids (Goniozus nephantidis / Bracon brevicornis), "
            "or Neem oil / Azadirachtin 1% (3–5 ml per liter) for severe localized outbreaks."
        ),
        "instructions": [
            "Cut and burn the most heavily infested lower leaflets containing live caterpillars and pupae.",
            "For eco-friendly control, release Goniozus nephantidis parasitoids (10–20 wasps per palm) onto the trunk.",
            "If spraying is needed on young/accessible palms, mix 5 ml Azadirachtin (Neem oil) per liter of water.",
            "Spray onto the underside of leaflets where the silken galleries are located.",
            "Avoid broad-spectrum chemical sprays after releasing beneficial parasitoids.",
        ],
    },
    "Coconut Caterpillar Infestation (leaflet damage)": {
        "about": (
            "This shows characteristic leaflet skeletonization and drying caused by Opisina arenosella caterpillars "
            "feeding on the green chlorophyll layer from the underside."
        ),
        "medicine": (
            "Parasitoid release (Goniozus nephantidis) and Neem-based biopesticide (Azadirachtin 3–5 ml/L), "
            "followed by foliar/soil nutrition to help the palm recover."
        ),
        "instructions": [
            "Trim and destroy severely dried lower leaflets to lower the pest population.",
            "Check the underside of greener middle fronds for active webbing and caterpillars.",
            "Apply Neem oil / Azadirachtin spray to the underside of affected accessible fronds.",
            "Release recommended biological parasitoids at 15-day intervals if multiple palms are affected.",
            "Support recovery with adequate irrigation and balanced NPK fertilizer.",
        ],
    },
    "Weligama Coconut Leaf Wilt — yellowing": {
        "about": (
            "Weligama Coconut Leaf Wilt Disease (WCLWD) is a phytoplasma-associated condition spread by "
            "sap-sucking insects. Yellowing typically starts on lower/middle fronds and reduces palm vigor."
        ),
        "medicine": (
            "There is no direct chemical cure for phytoplasma wilt; management focuses on vector control "
            "(Imidacloprid/Neem) and intensive nutrient therapy (NPK + Magnesium + Boron + Zinc)."
        ),
        "instructions": [
            "Improve palm vigor with split doses of NPK fertilizer, 500 g Magnesium sulfate, and 50 g Borax per year.",
            "Apply 25–50 kg of organic compost/green manure in the basin to boost root health.",
            "Control sap-sucking plant hoppers/lace bugs on young palms using Neem oil spray.",
            "Remove severely unproductive, heavily wilted palms in endemic areas to reduce disease spread.",
            "Consult your local coconut research/agriculture extension officer if multiple palms show symptoms.",
        ],
    },
    "Weligama Coconut Leaf Wilt — flaccidity": {
        "about": (
            "Flaccidity (abnormal downward bending and ribbing of leaflets) is a hallmark symptom of "
            "Weligama Coconut Leaf Wilt, indicating disrupted water and nutrient transport."
        ),
        "medicine": (
            "Supportive nutrient & bio-management: Magnesium sulfate (500 g/palm), Potassium, Boron, "
            "organic matter, and secondary fungal protection (Mancozeb 2.5 g/L if leaf rot co-occurs)."
        ),
        "instructions": [
            "Provide steady soil moisture through drip or basin irrigation—avoid drought stress.",
            "Apply balanced NPK + Magnesium sulfate + Boron in two split doses (pre- and post-monsoon).",
            "Watch the central spindle closely: palms with flaccidity are prone to secondary Leaf Rot.",
            "If blackening appears on the spindle, treat immediately with Hexaconazole (2 ml/L) or Mancozeb.",
            "Maintain good field sanitation and control insect vectors.",
        ],
    },
    "Weligama Coconut Leaf Wilt — drying of leaflets": {
        "about": (
            "Necrosis and drying of leaflet tips and margins occurs in advanced Weligama Coconut Leaf Wilt, "
            "often accompanied by secondary fungal leaf blight."
        ),
        "medicine": (
            "Mancozeb (2.5 g/L) or Copper oxychloride (3 g/L) to control secondary fungal drying, "
            "plus Potassium + Magnesium soil nutrition."
        ),
        "instructions": [
            "Prune completely dried outer fronds to improve airflow and reduce secondary fungal load.",
            "Spray remaining green fronds with Mancozeb (2.5 g/L) if spreading brown-gray lesions are present.",
            "Enrich the root basin with organic compost, Potash, and Magnesium sulfate.",
            "Ensure consistent watering and mulching around the base with coconut husks.",
            "If yield has collapsed permanently, consult local agricultural authorities about safe replanting.",
        ],
    },
}


def get_diagnosis_advice(label: str) -> dict[str, Any]:
    """Return structured advice for a predicted coconut leaf class."""
    if label in DISEASE_GUIDE:
        return DISEASE_GUIDE[label]
    return {
        "about": f"The model detected '{label}' on the uploaded coconut leaf.",
        "medicine": "Consult a local agricultural extension officer for targeted treatment.",
        "instructions": [
            "Isolate or prune severely damaged fronds if fungal or pest spread is visible.",
            "Ensure proper drainage and balanced NPK + micronutrient nutrition.",
            "Take a closer photo in natural daylight if you want to re-verify.",
        ],
    }


TOPICS: list[dict[str, Any]] = [
    {
        "keywords": ["water", "watering", "irrigate", "irrigation", "dry", "drought", "how much water", "liters"],
        "reply": (
            "**Watering Guide for Coconut Palms:**\n"
            "• **Mature palms:** Give 40–50 liters of water every 4–5 days in summer (or 15–20 liters/day via drip irrigation).\n"
            "• **Young palms (1–3 years):** Water 15–20 liters every 3 days.\n"
            "• **Monsoon / rainy season:** Stop irrigation and ensure proper drainage—standing water around the roots causes Bud & Root Dropping.\n"
            "• **Pro tip:** Mulch the basin with dry coconut husks or leaves to retain soil moisture."
        ),
    },
    {
        "keywords": ["fertilizer", "fertiliser", "npk", "manure", "compost", "nutrient", "boron", "magnesium", "potash", "urea"],
        "reply": (
            "**Recommended Fertilizer Schedule (per Mature Palm / Year):**\n"
            "• **Organic manure / Compost:** 25–50 kg applied in a circular basin (1.5 m radius) before monsoon.\n"
            "• **NPK:** ~500 g Nitrogen (Urea), ~320 g Phosphorus, and ~1200 g Potassium (Muriate of Potash), split into 2 doses (pre- and post-monsoon).\n"
            "• **Micronutrients:** 500 g Magnesium sulfate (prevents yellowing) + 50 g Borax (prevents deformed leaves/nut drop).\n"
            "• Always water lightly after applying fertilizer so roots absorb it evenly."
        ),
    },
    {
        "keywords": ["yellow", "yellowing", "pale", "discolor", "nutrients deficiency"],
        "reply": (
            "**Why Coconut Leaves Turn Yellow (and How to Fix It):**\n"
            "• **Magnesium / Nitrogen deficiency:** Older lower fronds turn uniformly yellow. Apply 500 g Magnesium sulfate + organic compost.\n"
            "• **Waterlogging:** Roots suffocate in stagnant water. Dig a drainage trench away from the trunk.\n"
            "• **Weligama Coconut Leaf Wilt:** Yellowing with downward leaf bending (flaccidity). Support with NPK + Magnesium + Boron and check the central spindle for rot.\n"
            "• *Tip:* Upload a photo of the yellow leaf using **+** so I can check it with the vision model!"
        ),
    },
    {
        "keywords": ["beetle", "rhinoceros", "weevil", "pest", "bug", "insect", "worm", "eat", "hole"],
        "reply": (
            "**Common Coconut Pests & Organic Control:**\n"
            "• **Black-headed Caterpillar:** Feeds under leaflets leaving dried patches → Release *Goniozus* parasitoids or spray Neem oil (Azadirachtin 3–5 ml/L).\n"
            "• **Rhinoceros Beetle:** Chews V-shaped notches in new fronds → Hook out beetles from crown holes and place neem cake + sand (1:1) in leaf axils.\n"
            "• **Red Palm Weevil:** Dangerous trunk borer → Avoid fresh trunk wounds and seal any cuts with coal tar or Bordeaux paste."
        ),
    },
    {
        "keywords": ["yield", "fruit", "coconut", "harvest", "nut", "flower", "falling", "button", "drop"],
        "reply": (
            "**Boosting Coconut Yield & Stopping Premature Nut Drop:**\n"
            "• Maintain consistent watering during dry months—moisture stress is the #1 cause of button/young nut shedding.\n"
            "• Apply **Borax (50 g/palm)** and **Potash** to strengthen flower stalks and nut retention.\n"
            "• Check for **Bud Root Dropping** or fungal rot if nuts are falling with dark lesions; upload a leaf photo if you notice crown symptoms."
        ),
    },
    {
        "keywords": ["plant", "planting", "grow", "soil", "sunlight", "spacing", "seedling"],
        "reply": (
            "**Growing & Planting Coconut Palms:**\n"
            "• **Soil:** Deep, well-drained sandy loam or alluvial soil (pH 5.5–7.5).\n"
            "• **Sunlight:** Full sun (at least 6–8 hours daily); avoid heavy shade.\n"
            "• **Spacing:** Plant tall varieties 7.5 m × 7.5 m apart (dwarf varieties 6.5 m × 6.5 m).\n"
            "• **Pit prep:** Dig a 1 m × 1 m × 1 m pit filled with topsoil, compost, and coconut husks at the base."
        ),
    },
    {
        "keywords": ["spot", "spots", "brown", "gray", "grey", "lesion", "dot"],
        "reply": (
            "**Spots on Coconut Leaves:**\n"
            "• Small yellow-brown spots turning into oval **gray-white patches with dark margins** usually indicate **Gray Leaf Spot** (*Pestalotiopsis palmarum*).\n"
            "• **Medicine:** Spray **Copper oxychloride (3 g/L)** or **Mancozeb (2.5 g/L)** on both sides of the leaves, and add Potash fertilizer to the soil.\n"
            "• Upload a photo of the spotted leaf with **+** for a full diagnosis!"
        ),
    },
    {
        "keywords": ["rot", "rotting", "black", "smell", "spindle", "crown", "ooze", "bleed", "trunk"],
        "reply": (
            "**Rotting or Trunk Bleeding Symptoms:**\n"
            "• **Blackened, shredded central spindle:** Likely **Leaf Rot** → Pour/spray Hexaconazole (2 ml/L) or Mancozeb (3 g/L) into the crown.\n"
            "• **Pale/wilted central bud with foul smell:** Likely **Bud Rot** → Clean infected tissue immediately and apply **10% Bordeaux paste**.\n"
            "• **Reddish-brown gummy liquid on trunk:** **Stem Bleeding** → Scrape infected bark, paint with Hexaconazole/Carbendazim (5 g/L), and seal with coal tar."
        ),
    },
]


def _try_gemini_api(user_message: str, last_label: str | None = None) -> str | None:
    """Optionally call Gemini API if GEMINI_API_KEY is configured in the environment."""
    import json
    import os
    import urllib.request

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    context = (
        f"You are Cocos, a helpful, concise AI assistant specializing in coconut palms, leaf diseases, and plant care. "
        f"Current diagnosed leaf context: {last_label or 'None yet'}. "
        f"Give clear, practical answers with bullet points where helpful."
    )
    payload = json.dumps(
        {
            "contents": [
                {"role": "user", "parts": [{"text": f"{context}\n\nUser question: {user_message}"}]}
            ]
        }
    ).encode("utf-8")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return None


def build_chat_reply(user_message: str, last_label: str | None = None) -> str:
    """Generate a smart, natural AI-style reply for any user question."""
    import re

    # If user configured GEMINI_API_KEY, use live Gemini first
    live_reply = _try_gemini_api(user_message, last_label=last_label)
    if live_reply:
        return live_reply

    text = user_message.strip().lower()

    # Small talk & conversational awareness
    if any(phrase in text for phrase in ["how are you", "how r u", "how are u", "how's it going", "how do you do"]):
        return (
            "I'm doing great, thanks for asking! 🌴\n\n"
            "Ready whenever you are—upload a coconut leaf photo with the **+** button, or ask me anything about coconut tree care, watering, fertilizers, or diseases."
        )

    if any(phrase in text for phrase in ["what are you doing", "what r u doing", "wyd", "what's up", "whats up"]):
        return (
            "Just here ready to help you check your coconut palm leaves! 🌿\n\n"
            "You can attach one or more leaf photos for instant diagnosis, or ask me about watering, soil, or leaf diseases."
        )

    if any(phrase in text for phrase in ["who are you", "what is your name", "what are you"]):
        return (
            "I'm **Cocos**, your AI Coconut Palm Assistant. I analyze coconut leaf photos for diseases, recommend medicines, and answer any questions about growing healthy coconut trees."
        )

    if re.search(r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b", text):
        return (
            "Hello! I'm **Cocos**, your Coconut Palm Assistant. 🌴\n\n"
            "Upload one or more coconut leaf photos using the **+** button, or ask me anything about coconut tree care, diseases, and medicines!"
        )

    if any(word in text for word in ["thank", "thx", "ty", "appreciate", "helpful"]):
        return (
            "You're very welcome! 😊 Let me know if you'd like to check another coconut leaf photo or need more help caring for your palm tree."
        )

    if text in {"ok", "okay", "cool", "nice", "great", "good", "got it", "alright", "fine", "yes", "no"}:
        return "Got it! Feel free to upload a leaf photo or ask any question about your coconut tree whenever you're ready."

    if any(word in text for word in ["bye", "goodbye", "see you"]):
        return "Goodbye! Wishing your coconut palms healthy growth. 🌴"

    # Follow-up about the most recently diagnosed leaf
    if last_label and last_label in DISEASE_GUIDE:
        info = DISEASE_GUIDE[last_label]
        if any(word in text for word in ["medicine", "spray", "fungicide", "treat", "chemical", "cure", "dose", "apply", "instruction", "how"]):
            steps = "\n".join(f"• {step}" for step in info["instructions"])
            return (
                f"**Treatment for {last_label}:**\n"
                f"**Recommended Medicine:** {info['medicine']}\n\n"
                f"**How to Apply (Step-by-Step):**\n{steps}"
            )
        if any(word in text for word in ["what", "about", "why", "cause", "symptom", "explain"]):
            return f"**About {last_label}:**\n{info['about']}"

    # Match specific disease names mentioned directly in text
    for label, info in DISEASE_GUIDE.items():
        if label != "Healthy" and (
            label.lower() in text
            or any(k in text and k in label.lower() for k in ["bud rot", "leaf rot", "gray leaf", "stem bleeding", "caterpillar", "wilt", "bud root"])
        ):
            steps = "\n".join(f"• {step}" for step in info["instructions"])
            return (
                f"**{label}**\n"
                f"{info['about']}\n\n"
                f"**Recommended Medicine:**\n{info['medicine']}\n\n"
                f"**How to Apply (Step-by-Step):**\n{steps}"
            )

    # Best-matching agronomic topic by keyword score
    best_topic = None
    best_score = 0
    for topic in TOPICS:
        score = sum(1 for kw in topic["keywords"] if kw in text)
        if score > best_score:
            best_score = score
            best_topic = topic

    if best_topic and best_score > 0:
        return best_topic["reply"]

    if any(word in text for word in ["coconut tree", "about coconut", "palm", "cocos"]):
        bullets = "\n".join(f"• {pt}" for pt in COCONUT_GENERAL_INFO["points"])
        return f"**{COCONUT_GENERAL_INFO['title']}**\n\n{bullets}\n\nYou can also upload a leaf photo anytime and I will check it for diseases and suggest medicine."

    if any(word in text for word in ["medicine", "spray", "fungicide", "treat", "cure", "disease", "sick", "damage"]):
        return (
            "To give you the exact medicine and step-by-step instructions, please **upload a photo of the affected coconut leaf** using the **+** button.\n\n"
            "Or tell me what symptoms you see (for example: *yellowing*, *gray spots*, *black spindle rot*, *trunk bleeding*, or *caterpillars*) and I'll tell you the treatment right away."
        )

    # Helpful fallback that directly references what they asked
    return (
        f"Here's what I can help with regarding *\"{user_message.strip()}\"*: \n\n"
        "• **Leaf Diagnosis:** Attach one or more coconut leaf photos (**+**) and I'll identify the disease, recommend medicine, and give application steps.\n"
        "• **Palm Care Topics:** Ask me about **watering**, **fertilizer (NPK)**, **yellow leaves**, **pests/beetles**, **spots**, **bud/leaf rot**, or **increasing coconut yield**."
    )
