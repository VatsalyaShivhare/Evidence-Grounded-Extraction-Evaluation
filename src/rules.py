PHRASES = {
    "symptom": [
        "dull headache behind my eyes",
        "mild joint soreness in my knees",
        "Felt heartburn after that",
        "a slight nausea",
        "stomach felt bloated",
        "I got super sleepy",
        "my neck was stiff",
        "sharp pain when I turned left",
        "puffy face",
        "mild sinus pressure",
        "stomach cramps",
        "Felt energized after eating",
        "body heavy लग रही है"
    ],
    "food": [
        "masala chai with 2 tsp sugar",
        "Lunch was rice + dal + achar",
        "Dinner: paneer bhurji + 2 rotis",
        "ate biryani (small bowl) + raita",
        "Had only toast and butter",
        "salad with chickpeas and feta",
        "Breakfast was idli + sambar",
        "Late-night snacking: chocolate + chips",
        "Lunch was quinoa bowl with roasted veggies and hummus"
    ],
    "emotion": [
        "a bit edgy, snapping at people for no reason",
        "Feeling anxious in chest",
        "Mood was actually good—felt calm and grateful",
        "irritated + impatient",
        "Emotion was upbeat, almost playful",
        "Felt guilty after"
    ],
    "mind": [
        "mind felt scattered—kept forgetting what I opened the laptop for",
        "3am ko uthi, phir 30 min tak aankh hi nahi lagi",
        "Brain felt clear, focused while reading",
        "ruminating about work; couldn't stop replaying a conversation",
        "racing thoughts at night",
        "Concentration was poor—kept rereading the same email",
        "Mind felt slow for the first hour, then improved",
        "Thoughts were looping—kept thinking 'I messed up today'"
    ]
}

def detect_candidates(text):
    candidates = []
    for domain, phrases in PHRASES.items():
        for p in phrases:
            if p in text:
                candidates.append((domain, p))
    return candidates
