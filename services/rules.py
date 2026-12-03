"""Conservative starter guidance. Local municipal rules can differ."""
KEYWORDS = {
    "wet": ["food", "vegetable", "fruit", "peel", "leftover", "tea leaves", "eggshell"],
    "dry": ["paper", "cardboard", "plastic bottle", "metal can", "glass bottle", "chips packet"],
    "sanitary": ["diaper", "sanitary pad", "bandage", "used tissue"],
    "special-care": ["battery", "bulb", "paint", "chemical", "medicine", "electronic", "e-waste"]
}

def answer_question(q):
    if any(w in q for w in ["battery", "e-waste", "electronic", "bulb"]):
        return ("Batteries, bulbs and electronic waste need special handling. Keep them separate from "
                "wet and ordinary dry waste, avoid breaking or opening them, and use an authorised "
                "e-waste or battery collection channel. Check your local municipal instructions.")
    if any(w in q for w in ["pad", "diaper", "bandage"]):
        return ("This is generally sanitary waste. Wrap it securely and keep it separate from wet and "
                "recyclable dry waste. Follow your local collector's instructions.")
    if any(w in q for w in ["food", "peel", "leftover", "tea leaves", "eggshell"]):
        return ("Uncontaminated food scraps and vegetable or fruit peels generally belong in wet waste. "
                "Keep plastic, glass and other dry items out of that container.")
    if any(w in q for w in ["paper", "cardboard", "bottle", "can", "plastic", "glass", "packet"]):
        return ("This may belong in dry waste, but the material and local collection rules matter. "
                "Keep it clean and dry where practical. Multilayer packaging and contaminated items "
                "may need a separate route; check local guidance.")
    return ("I can't determine the correct stream from that description alone. Tell me what the item "
            "is made of, whether it is contaminated, and what it was used for. Local collection rules vary.")
