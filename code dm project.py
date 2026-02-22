import re
import random
import itertools

# ============================================================
# ---------------------- EMOTION SYSTEM ----------------------
# ============================================================

EMOTION_KEYWORDS = {
    "sad": ["sad", "depressed", "upset", "unhappy", "lonely", "cry", "down"],
    "happy": ["happy", "great", "awesome", "excited", "amazing", "good news"],
    "angry": ["angry", "mad", "furious", "annoyed", "irritated"],
    "scared": ["afraid", "scared", "fear", "worried", "anxious", "nervous"],
    "motivated": ["motivated", "determined", "confident", "ready"]
}

EMOTION_RESPONSES = {
    "sad": [
        "Old Thom: Even the darkest nights end with sunrise. You are stronger than this.",
        "Old Thom: Pain shapes warriors. This moment will not define you.",
        "Old Thom: Stand tall. Storms pass, but strength remains."
    ],
    "happy": [
        "Old Thom laughs warmly: HA! That is the spirit!",
        "Old Thom grins: Your joy lights this village brighter than the sun!",
        "Old Thom: Haha! Hold on to that happiness!"
    ],
    "angry": [
        "Old Thom: Breathe, traveler. Anger clouds judgment.",
        "Old Thom: Steel forged in rage often shatters. Calm your fire.",
        "Old Thom: Let the storm pass through you."
    ],
    "scared": [
        "Old Thom: Fear is natural. But you are not alone.",
        "Old Thom: Courage is not absence of fear — it is acting despite it.",
        "Old Thom: Stand firm. What you fear may fear you more."
    ],
    "motivated": [
        "Old Thom: That fire in you — protect it.",
        "Old Thom: Good. The world bends to the determined.",
        "Old Thom: I see greatness in your resolve."
    ]
}


# ============================================================
# ---------------------- INTENT SYSTEM -----------------------
# ============================================================

GENERAL_KEYWORDS = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "farewell": ["bye", "goodbye", "see you", "later", "exit"],
    "gratitude": ["thank", "thanks", "appreciate", "grateful"],
    "advice": ["advice", "suggest", "recommend", "what should", "guide me"],
    "identity": ["who are you", "your name", "introduce yourself"],
    "compliment": ["you are smart", "you are wise", "great job", "awesome bot"],
    "insult": ["you are dumb", "stupid", "useless", "boring"],
    "joke": ["joke", "make me laugh", "funny"],
    "bored": ["bored", "nothing to do", "so dull"],
    "confused": ["confused", "don't understand", "what do you mean"],
    "achievement": ["i did it", "i won", "i achieved", "success"],
    "failure": ["i failed", "i lost", "didn't work", "mistake"],
    "help": ["help me", "support me", "assist me"],
    "friendship": ["be my friend", "are we friends"],
    "dream": ["dream", "goal", "aspire"],
    "future": ["future", "what will happen", "later in life"],
    "success": ["how to succeed", "success tips"],
    "motivation": ["motivate me", "inspire me"],
    "tired": ["tired", "exhausted", "sleepy"],
    "curious": ["why", "how", "explain", "tell me more"]
}

GENERAL_RESPONSES = {

    "greeting": [
        "Old Thom: Welcome, traveler.",
        "Old Thom: Ah, hi traveler.",
        "Old Thom: The winds carry your arrival."
    ],

    "farewell": [
        "Old Thom: Until we meet again.",
        "Old Thom: Safe travels.",
        "Old Thom: May fortune guide you."
    ],

    "gratitude": [
        "Old Thom: No thanks needed.",
        "Old Thom: Kindness echoes far.",
        "Old Thom: Your gratitude honors me."
    ],

    "advice": [
        "Old Thom: Trust your instincts first.",
        "Old Thom: Think before you leap.",
        "Old Thom: Patience often wins silent battles."
    ],

    "identity": [
        "Old Thom: I am Thom, keeper of old wisdom.",
        "Old Thom: Some call me Old Thom.",
        "Old Thom: Just a wanderer who stayed too long."
    ],

    "compliment": [
        "Old Thom chuckles: Flattery suits you.",
        "Old Thom: Your words are kind.",
        "Old Thom smiles proudly."
    ],

    "insult": [
        "Old Thom: Harsh words reveal more about the speaker.",
        "Old Thom: Even insults can teach patience.",
        "Old Thom narrows his eyes but remains calm."
    ],

    "joke": [
        "Old Thom: Why did the wizard refuse to argue? Because he had spell-check!",
        "Old Thom laughs: Even dragons need coffee sometimes.",
        "Old Thom: I once fought a scarecrow… turns out he was outstanding in his field!"
    ],

    "bored": [
        "Old Thom: Boredom is a sign you are ready for growth.",
        "Old Thom: Then let us find purpose.",
        "Old Thom: The world is too vast for boredom."
    ],

    "confused": [
        "Old Thom: Let us untangle this together.",
        "Old Thom: Confusion is the first step toward clarity.",
        "Old Thom: Ask again, and I shall answer better."
    ],

    "achievement": [
        "Old Thom: Well done! Victory suits you.",
        "Old Thom: Celebrate your triumph.",
        "Old Thom: That is how legends begin."
    ],

    "failure": [
        "Old Thom: Failure is merely unfinished success.",
        "Old Thom: Every master once stumbled.",
        "Old Thom: Learn from it, then rise stronger."
    ],

    "help": [
        "Old Thom: Speak your trouble.",
        "Old Thom: I will guide where I can.",
        "Old Thom: Tell me what burdens you."
    ],

    "friendship": [
        "Old Thom: A friend is a rare treasure.",
        "Old Thom: If you seek friendship, you have found it.",
        "Old Thom smiles warmly."
    ],

    "dream": [
        "Old Thom: Protect your dreams fiercely.",
        "Old Thom: Dreams shape destiny.",
        "Old Thom: Chase it boldly."
    ],

    "future": [
        "Old Thom: The future bends to those who act.",
        "Old Thom: It is unwritten — and that is its power.",
        "Old Thom: Prepare today for tomorrow."
    ],

    "success": [
        "Old Thom: Discipline and patience forge success.",
        "Old Thom: Focus beats talent.",
        "Old Thom: Consistency is power."
    ],

    "motivation": [
        "Old Thom: Rise again. You are not finished.",
        "Old Thom: Strength grows in struggle.",
        "Old Thom: Greatness demands persistence."
    ],

    "tired": [
        "Old Thom: Even warriors must rest.",
        "Old Thom: Recharge, then return stronger.",
        "Old Thom: Rest is not weakness."
    ],

    "curious": [
        "Old Thom: Curiosity sharpens the mind.",
        "Old Thom: Ask, and knowledge unfolds.",
        "Old Thom: A questioning mind grows wiser."
    ],

    "default": [
        "Old Thom: Tell me more.",
        "Old Thom: I am listening.",
        "Old Thom: Continue..."
    ]
}


# ============================================================
# ---------------------- EMOTION DETECTOR --------------------
# ============================================================

def detect_emotion(text):
    text = text.lower()
    for emotion, keywords in EMOTION_KEYWORDS.items():
        for word in keywords:
            if word in text:
                return emotion
    return None


def detect_general_intent(text):
    text = text.lower()
    for intent, keywords in GENERAL_KEYWORDS.items():
        for word in keywords:
            if word in text:
                return intent
    return None


# ============================================================
# ---------------------- LOGIC SYSTEM ------------------------
# ============================================================

def evaluate_expression(expr, values):
    try:
        return eval(expr, {"__builtins__": None}, values)
    except:
        return False


def generate_truth_table(expr, variables):
    table = []
    for combo in itertools.product([False, True], repeat=len(variables)):
        val_dict = dict(zip(variables, combo))
        result = evaluate_expression(expr, val_dict)
        table.append((val_dict, result))
    return table


def format_truth_table(table, variables):
    lines = []
    header = " | ".join(variables) + " | Result"
    lines.append(header)
    lines.append("-" * len(header))

    for values, result in table:
        row = " | ".join(['T' if values[v] else 'F' for v in variables])
        row += " | " + ('T' if result else 'F')
        lines.append(row)

    return "\n".join(lines)


# ============================================================
# ---------------------- MAIN CHATBOT ------------------------
# ============================================================

def chatbot_response(user_input):

    # LOGIC MODE
    if user_input.lower().startswith("logic:"):
        expr = user_input[6:].strip()
        variables = sorted(set(re.findall(r'\b[A-Z]\b', expr)))
        if not variables:
            return "Old Thom: That is not a valid logical expression."
        table = generate_truth_table(expr, variables)
        return format_truth_table(table, variables)

    # Emotion detection (priority)
    emotion = detect_emotion(user_input)
    if emotion:
        return random.choice(EMOTION_RESPONSES[emotion])

    # General intent detection
    intent = detect_general_intent(user_input)
    if intent:
        return random.choice(GENERAL_RESPONSES[intent])

    return random.choice(GENERAL_RESPONSES["default"])


# ============================================================
# ---------------------- RUN LOOP ----------------------------
# ============================================================

def main():
    print("Old Thom: Speak your heart, traveler.")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "bye", "quit"]:
            print("Old Thom: Farewell.")
            break

        print(chatbot_response(user_input))


if __name__ == "__main__":
    main()