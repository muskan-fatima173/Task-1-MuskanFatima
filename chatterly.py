"""
Chatterly - Rule-Based AI Chatbot

"""

import tkinter as tk
from tkinter import font as tkfont
import threading
import time
import random
import re
from datetime import datetime


INTENTS = {
   
    "hello":     ["Hey{name}! Great to see you! 😊", "Hello{name}! What's on your mind today?", "Hi there{name}! Ready to chat?"],
    "hi":        ["Hey{name}! 👋", "Hi! How's it going{name}?"],
    "hey":       ["Hey{name}! What can I help you with?", "Hey hey{name}! 🎉"],
    "greetings": ["Greetings{name}! 🌟 How may I assist?"],
    "good morning": ["Good morning{name}! ☀️ Hope your day's off to a great start!"],
    "good evening": ["Good evening{name}! 🌙 Hope your day was productive!"],
    "good night":   ["Good night{name}! 🌙 Sweet dreams! See you soon."],
    "good afternoon":["Good afternoon{name}! ☀️ Hope the day's treating you well!"],

   
    "who are you":   ["I'm Chatterly 🤖 — a rule-based AI chatbot built by a DecodeLabs intern. I'm powered by logic, not luck!"],
    "what are you":  ["I'm a deterministic AI assistant. No hallucinations here — just pure rule-based reasoning! 🧠"],
    "your name":     ["My name is Chatterly! 💬 Nice to meet you{name}."],
    "chatterly":     ["Yes, that's me! Chatterly at your service{name}. 🤖"],
    "introduce yourself": ["I'm Chatterly, your intelligent rule-based companion! "],

   
    "how are you":   ["I'm running at 100% efficiency{name}! All systems go 🚀", "Perfectly operational{name}! Thanks for asking 😊", "I'm doing great{name}! Ready to help."],
    "how r u":       ["Top-notch{name}! Every rule firing perfectly ⚡"],
    "you good":      ["Always{name}! 😄 Logic never lets me down."],

  
    "what is ai":         ["AI (Artificial Intelligence) is the simulation of human intelligence by machines. It includes rule-based systems like me, as well as machine learning and deep learning. 🤖"],
    "what is machine learning": ["Machine Learning is a subset of AI where systems learn from data rather than explicit rules. Unlike me — I run on pure logic! 🧠"],
    "what is deep learning":    ["Deep Learning uses neural networks with many layers to find patterns in large datasets. It's the engine behind things like ChatGPT and image recognition. 🔬"],
    "what is python":    ["Python is a versatile, beginner-friendly programming language widely used in AI, data science, and web development. I was built with it! 🐍"],
    "what is a chatbot": ["A chatbot is a program designed to simulate conversation. I'm a rule-based chatbot — I match your input to predefined responses using logic, not guesswork! 💬"],
    "what is nlp":       ["NLP (Natural Language Processing) is the field of AI that deals with understanding human language. It powers things like translation, sentiment analysis, and… chatbots like me! 📝"],
    "rule based":        ["Rule-based systems use explicit if-else logic to make decisions. They're 100% predictable, traceable, and have zero hallucination risk. That's what makes them powerful for compliance-critical systems! ✅"],
    "difference between ai and ml": ["AI is the broad field of making machines 'intelligent'. ML is a subset of AI where machines learn from data. All ML is AI, but not all AI is ML — I'm AI without ML! 🔍"],

  
    "decodelabs":    ["DecodeLabs is the organization powering this internship! 🚀 They're training the next generation of AI engineers through hands-on projects."],
    "internship":    ["This AI internship at DecodeLabs is designed to build real-world skills — starting with foundational projects like me! 💼"],
    "project 1":     ["Project 1 is the Rule-Based AI Chatbot — that's me, Chatterly! It's the foundation phase, focused on control flow, logic, and decision-making. ✅"],
    "project":       ["DecodeLabs internship projects build your portfolio step by step. Project 1 (me!) is just the beginning. 🗺️"],

    "time":     ["__TIME__"],
    "date":     ["__DATE__"],
    "today":    ["__DATE__"],
    "year":     ["__YEAR__"],

    "i am sad":    ["I'm sorry to hear that{name}. 💙 Remember — even the toughest days are temporary. You've got this!"],
    "i feel sad":  ["It's okay to feel that way{name}. Take a breath. Things will get better 🌈"],
    "i am happy":  ["That's amazing{name}! 🎉 Keep that energy going!"],
    "i feel happy":["Love to hear it{name}! 😄 Spread that positivity!"],
    "i am tired":  ["Rest is productive too{name}! 😴 Take a break and come back stronger."],
    "i am bored":  ["Boredom is just creativity waiting to happen{name}! 💡 Want to talk about something interesting?"],
    "i am stressed":["Take a deep breath{name} 🌬️. Break the problem into smaller steps — that's literally what programming teaches us!"],
    "i am excited": ["Channeling that energy{name}! 🚀 What are you excited about?"],

    "help":      ["Here's what I can chat about:\n• AI & tech concepts 🤖\n• DecodeLabs & internship info 💼\n• Food recommendations by region 🍽️\n• Short story telling 📖\n• Just casual conversation! 😊\n\nType 'menu' to pick a topic, or just talk to me!"],
    "topics":    ["I know about:\n📌 AI, ML, Deep Learning, NLP\n📌 Python & programming\n📌 DecodeLabs internship\n📌 Food recommendations\n📌 Short stories\n📌 How I feel & casual chat\n\nType 'menu' anytime to switch topics!"],
    "what can you do": ["I can answer questions about AI, explain tech concepts, chat casually, tell you the time/date, and discuss the DecodeLabs internship! Try asking me anything 😊"],

    "you are great":   ["Thank you{name}! 😊 You're pretty great too!"],
    "you are smart":   ["I'm powered by pure logic{name} — which is a kind of smart! 🧠"],
    "you are amazing": ["Aw, thank you{name}! That means a lot to a rule-based bot 🤖💕"],
    "good job":        ["Thank you{name}! Crafted with care and clean code 💻"],
    "impressive":      ["Thank you{name}! My creator worked hard on this 🙏"],

    "tell me a joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
        "Why was the AI bad at relationships? Too many if-else conditions! 😅",
        "What do you call a chatbot with no rules? A hallucination machine! 🤣",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads. 😂"
    ],
    "joke":  ["Here's one: Why do programmers hate nature? Too many bugs! 🐛😄"],
    "funny": ["Want a joke? Ask me to 'tell me a joke'! 😄"],

    "fun fact":     [
        "Fun fact: The first chatbot, ELIZA, was created in 1966 at MIT! 🤖",
        "Fun fact: Python was named after Monty Python, not the snake! 🐍",
        "Fun fact: Rule-based AI systems are used in banking fraud detection! 💳",
        "Fun fact: The term 'Artificial Intelligence' was coined in 1956 at the Dartmouth Conference! 🎓"
    ],
    "fact": ["Ask me for a 'fun fact'! I've got some good ones 🎓"],

    "bye":       ["Goodbye{name}! It was great chatting 👋 Come back anytime!", "See you later{name}! 🌟 Take care!"],
    "goodbye":   ["Goodbye{name}! Stay curious and keep coding! 💻👋"],
    "see you":   ["See you{name}! 👋 Remember — every great AI starts with a rule-based foundation!"],
    "later":     ["Catch you later{name}! 🚀"],
    "take care": ["You too{name}! 💙 Take care!"],

    "exit":  ["Shutting down Chatterly... Goodbye{name}! 💫"],
    "quit":  ["Powering off... Goodbye{name}! 💫"],
    "close": ["Closing session... Goodbye{name}! 💫"],
}

KEYWORD_MAP = {
    "sad":        "i am sad",
    "happy":      "i am happy",
    "tired":      "i am tired",
    "bored":      "i am bored",
    "stressed":   "i am stressed",
    "excited":    "i am excited",
    "joke":       "tell me a joke",
    "laugh":      "tell me a joke",
    "python":     "what is python",
    "nlp":        "what is nlp",
    "machine learning": "what is machine learning",
    "deep learning":    "what is deep learning",
    "neural":     "what is deep learning",
    "chatbot":    "what is a chatbot",
    "artificial intelligence": "what is ai",
    "decodelabs": "decodelabs",
    "internship": "internship",
    "project":    "project",
    "fact":       "fun fact",
    "rule":       "rule based",
}


FOOD_BY_REGION = {
    "italian":        ["🍝 Spaghetti Carbonara — creamy, rich, and quick to make!",
                        "🍕 Margherita Pizza — fresh basil, mozzarella, San Marzano tomatoes.",
                        "🍦 Tiramisu — espresso-soaked sponge with mascarpone cream."],
    "chinese":        ["🥟 Soup Dumplings (Xiaolongbao) — savory broth in every bite.",
                        "🍜 Kung Pao Chicken — spicy, peanutty, and packed with flavor.",
                        "🍚 Yangzhou Fried Rice — a classic comfort dish."],
    "indian":         ["🍛 Butter Chicken — creamy tomato curry, perfect with naan.",
                        "🥘 Biryani — fragrant spiced rice with tender meat.",
                        "🫓 Chole Bhature — spicy chickpeas with fluffy fried bread."],
    "pakistani":      ["🍢 Seekh Kebabs — smoky, spiced, and grilled to perfection.",
                        "🍛 Chicken Karahi — tomato-based curry cooked in a wok.",
                        "🍚 Biryani — layers of basmati rice and marinated meat.",
                        "🍮 Kheer — sweet rice pudding to finish the meal."],
    "mexican":        ["🌮 Street Tacos — simple, fresh, and bursting with flavor.",
                        "🥑 Guacamole & Chips — creamy avocado with a citrus kick.",
                        "🌯 Burrito Bowl — rice, beans, salsa, all in one bowl."],
    "japanese":       ["🍣 Sushi Platter — fresh, delicate, and beautifully presented.",
                        "🍜 Tonkotsu Ramen — rich pork-bone broth with chewy noodles.",
                        "🍱 Bento Box — a balanced mix of rice, protein, and veggies."],
    "thai":           ["🍲 Tom Yum Soup — hot, sour, and incredibly fragrant.",
                        "🍛 Pad Thai — stir-fried noodles with tamarind and peanuts.",
                        "🥭 Mango Sticky Rice — sweet coconut dessert."],
    "french":         ["🥖 Croissant — buttery, flaky, and perfect with coffee.",
                        "🍲 Coq au Vin — chicken braised in red wine.",
                        "🍮 Crème Brûlée — caramelized sugar over silky custard."],
    "american":       ["🍔 Classic Cheeseburger — juicy patty, melted cheese, all the fixings.",
                        "🍗 BBQ Ribs — smoky, sticky, fall-off-the-bone goodness.",
                        "🥧 Apple Pie — warm, cinnamon-spiced, and nostalgic."],
    "korean":         ["🍖 Korean BBQ — grill-it-yourself meats with bold marinades.",
                        "🍲 Kimchi Jjigae — spicy fermented cabbage stew.",
                        "🍗 Korean Fried Chicken — crispy, glazed, and addictive."],
    "mediterranean":  ["🥙 Falafel Wrap — crispy chickpea patties with tahini.",
                        "🥗 Greek Salad — feta, olives, cucumber, and olive oil.",
                        "🍢 Grilled Kebabs — smoky meats with fresh herbs."],
    "middle eastern": ["🍢 Shawarma — marinated meat shaved off the spit.",
                        "🍚 Mandi — slow-cooked rice and meat with smoky spices.",
                        "🍮 Baklava — flaky pastry layered with honey and nuts."],
}

STORIES = {
    "adventure":  ("🗺️ The Last Map\n\n"
                   "Mira found the map tucked inside her grandfather's old coat — edges burnt, "
                   "ink faded, but the path unmistakable. It led past the river, through the "
                   "Whistling Pines, to a mountain no one in town would name aloud. She packed "
                   "a lantern, a compass, and three days of food. By the time she reached the "
                   "peak, the sun was setting gold over a valley no map had ever shown. She "
                   "smiled — some places, you only find by going."),
    "mystery":    ("🔍 The Locked Room\n\n"
                   "The study door was locked from the inside, the windows painted shut decades "
                   "ago. Yet Mr. Hale's chess set had been moved — one pawn, two squares forward. "
                   "Detective Reyes circled the room twice before she noticed the chimney flue, "
                   "slightly ajar, dust disturbed in a thin, deliberate line. 'Not a locked room,' "
                   "she said quietly. 'Just a room nobody thought to look up in.'"),
    "fantasy":    ("🐉 The Dragon's Apprentice\n\n"
                   "Kael was the only blacksmith brave enough to forge blades for the mountain "
                   "dragon — not to slay it, but to trim its overgrown claws. In exchange, the "
                   "dragon taught him to read the old fire-script burned into the cave walls. "
                   "Years later, when raiders came for the village, Kael didn't reach for a "
                   "sword. He simply read the script aloud, and the mountain itself answered."),
    "horror":     ("🕯️ The Visitor\n\n"
                   "Every night at 3 a.m., the floorboard in the hallway creaked — always the "
                   "third one, always once. Lena told herself it was the house settling, until "
                   "the night she counted footsteps that matched her own gait exactly, pacing "
                   "from her door to the stairs. She never checked the hallway again. She just "
                   "made sure, every night, to be the one already standing there first."),
    "love":       ("💌 Letters to No One\n\n"
                   "Every Sunday, Amir wrote a letter and left it on the same park bench, "
                   "addressed to no one. For months, someone wrote back, tucked under the same "
                   "stone. They never met — until the day it rained, and a stranger ran to "
                   "cover the bench with her umbrella, a pen still in her hand. 'I think,' she "
                   "said, 'these are mine to answer.'"),
    "scifi":      ("🚀 Signal Drift\n\n"
                   "The probe had been silent for forty years before it sent one final signal — "
                   "not data, but a question, formatted exactly like the ones humanity once sent "
                   "out into the dark. Mission Control sat in stunned silence. Somewhere past the "
                   "edge of the solar system, something had learned their language only to ask, "
                   "simply: 'Are you still listening?'"),
    "friendship": ("🤝 The Long Way Home\n\n"
                   "Two kids who'd never spoken before got left behind on a school trip — wrong "
                   "bus, wrong stop, miles from home. They argued about which way to walk, then "
                   "argued about everything else, then somewhere around mile three, stopped "
                   "arguing and started laughing instead. They got home late, in trouble, and "
                   "inseparable ever since."),
}


def get_food_recommendation(region_input: str) -> str:
    """Return cuisine recommendations matched by region keyword."""
    clean = region_input.lower().strip()
    for region, items in FOOD_BY_REGION.items():
        if region in clean:
            header = f"Here's what I'd recommend for {region.title()} cuisine: 🍽️\n"
            return header + "\n".join(items)
    supported = ", ".join(r.title() for r in FOOD_BY_REGION)
    return ("Hmm, I don't have recommendations for that region yet! 🌍\n"
            f"Try one of these: {supported}")


def get_story(theme_input: str) -> str:
    """Return a short story matched by theme keyword, or a random one."""
    clean = theme_input.lower().strip()
    if not clean or "surprise" in clean or "random" in clean:
        theme = random.choice(list(STORIES.keys()))
        return f"🎲 Surprise theme: {theme.title()}!\n\n{STORIES[theme]}"
    for theme, story in STORIES.items():
        if theme in clean:
            return story
    theme = random.choice(list(STORIES.keys()))
    return (f"I don't have that exact theme yet, so here's a {theme} story instead:\n\n"
            f"{STORIES[theme]}")


TYPING_FRAMES = ["●○○", "●●○", "●●●", "○●●", "○○●", "○○○"]


def _resolve_tokens(response: str, name_str: str) -> str:
    """Replace dynamic tokens with live values."""
    now = datetime.now()
    response = response.replace("__TIME__", f"The current time is {now.strftime('%I:%M %p')} 🕐")
    response = response.replace("__DATE__", f"Today is {now.strftime('%A, %B %d, %Y')} 📅")
    response = response.replace("__YEAR__", f"The current year is {now.year} 📆")
    response = response.replace("{name}", name_str)
    return response


def get_response(user_input: str, username: str) -> str:
    clean = user_input.lower().strip()
    name_str = f", {username}" if username else ""

    for exit_cmd in ["exit", "quit", "close", "/exit", "/quit"]:
        if clean == exit_cmd or clean.startswith(exit_cmd + " "):
            return "__EXIT__"

    if clean in INTENTS:
        response = random.choice(INTENTS[clean])
        return _resolve_tokens(response, name_str)

    for keyword, intent_key in KEYWORD_MAP.items():
        if keyword in clean and intent_key in INTENTS:
            response = random.choice(INTENTS[intent_key])
            return _resolve_tokens(response, name_str)

    for intent_key, responses in INTENTS.items():
        if len(intent_key) > 4 and intent_key in clean:
            response = random.choice(responses)
            return _resolve_tokens(response, name_str)

    fallbacks = [
        f"Hmm, I don't have a rule for that yet{name_str}! Try asking about AI, Python, or just say 'help' 🤔",
        f"I'm still learning{name_str}! That's outside my current knowledge base. Type 'help' to see what I know 📚",
        f"My rule engine doesn't match that input{name_str}. Could you rephrase? Or type 'topics' 🔍",
        f"Interesting input{name_str}! But I haven't been programmed for that yet. Try 'what can you do' 🤖",
    ]
    return random.choice(fallbacks)



class ChatterlyApp:
  
    BG_DARK   = "#0D1117"
    BG_PANEL  = "#161B22"
    BG_INPUT  = "#1C2128"
    BG_BOT    = "#1A2332"
    BG_USER   = "#1F3A5F"
    ACCENT    = "#58A6FF"
    ACCENT2   = "#3FB950"
    TEXT_PRI  = "#E6EDF3"
    TEXT_SEC  = "#8B949E"
    TEXT_BOT  = "#C9D1D9"
    BORDER    = "#30363D"
    WARN      = "#F0883E"
    FONT_MONO = "Consolas"
    FONT_UI   = "Segoe UI"

    def __init__(self, root):
        self.root = root
        self.username = ""
        self.awaiting_name = False
        self.session_started = False
        self.typing_anim_id = None
        self.typing_frame_idx = 0
        self.current_topic = None
        self._topic_btn_frame = None

        self._setup_window()
        self._build_ui()
        self._start_session()

    def _setup_window(self):
        self.root.title("Chatterly — Rule-Based AI Chatbot | DecodeLabs")
        self.root.geometry("900x680")
        self.root.minsize(700, 500)
        self.root.configure(bg=self.BG_DARK)
        try:
            self.root.iconbitmap(default="")
        except:
            pass

    def _build_ui(self):
    
        topbar = tk.Frame(self.root, bg=self.BG_PANEL, height=60)
        topbar.pack(fill=tk.X, side=tk.TOP)
        topbar.pack_propagate(False)

        avatar_canvas = tk.Canvas(topbar, width=40, height=40, bg=self.BG_PANEL,
                                   highlightthickness=0)
        avatar_canvas.pack(side=tk.LEFT, padx=(16, 8), pady=10)
        avatar_canvas.create_oval(2, 2, 38, 38, fill=self.ACCENT, outline="")
        avatar_canvas.create_text(20, 20, text="🤖", font=(self.FONT_UI, 16))

        title_frame = tk.Frame(topbar, bg=self.BG_PANEL)
        title_frame.pack(side=tk.LEFT, pady=8)
        tk.Label(title_frame, text="Chatterly", fg=self.TEXT_PRI, bg=self.BG_PANEL,
                 font=(self.FONT_UI, 14, "bold")).pack(anchor="w")
        self.status_label = tk.Label(title_frame, text="● Online  |  Rule-Based AI Engine",
                                      fg=self.ACCENT2, bg=self.BG_PANEL,
                                      font=(self.FONT_UI, 9))
        self.status_label.pack(anchor="w")

        badge = tk.Label(topbar, text="⚡ DecodeLabs Internship · Project 1",
                         fg=self.TEXT_SEC, bg=self.BG_PANEL,
                         font=(self.FONT_UI, 9))
        badge.pack(side=tk.RIGHT, padx=16)

        tk.Frame(self.root, bg=self.BORDER, height=1).pack(fill=tk.X)

        chat_outer = tk.Frame(self.root, bg=self.BG_DARK)
        chat_outer.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

        self.chat_canvas = tk.Canvas(chat_outer, bg=self.BG_DARK,
                                      highlightthickness=0, bd=0)
        scrollbar = tk.Scrollbar(chat_outer, orient=tk.VERTICAL,
                                  command=self.chat_canvas.yview,
                                  bg=self.BG_PANEL, troughcolor=self.BG_DARK,
                                  width=8)
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.messages_frame = tk.Frame(self.chat_canvas, bg=self.BG_DARK)
        self.canvas_window = self.chat_canvas.create_window(
            (0, 0), window=self.messages_frame, anchor="nw")

        self.messages_frame.bind("<Configure>", self._on_frame_resize)
        self.chat_canvas.bind("<Configure>", self._on_canvas_resize)
        self.chat_canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self._typing_row = None

        tk.Frame(self.root, bg=self.BORDER, height=1).pack(fill=tk.X)
        input_area = tk.Frame(self.root, bg=self.BG_PANEL, height=70)
        input_area.pack(fill=tk.X, side=tk.BOTTOM)
        input_area.pack_propagate(False)

        self.hint_label = tk.Label(input_area, text="Type your message...",
                                    fg=self.TEXT_SEC, bg=self.BG_PANEL,
                                    font=(self.FONT_UI, 8))
        self.hint_label.pack(anchor="w", padx=16, pady=(6, 0))

       
        input_row = tk.Frame(input_area, bg=self.BG_PANEL)
        input_row.pack(fill=tk.X, padx=12, pady=(2, 10))

        input_bg = tk.Frame(input_row, bg=self.BG_INPUT, highlightbackground=self.BORDER,
                             highlightthickness=1)
        input_bg.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.input_var = tk.StringVar()
        self.entry = tk.Entry(input_bg, textvariable=self.input_var,
                              font=(self.FONT_UI, 12), bg=self.BG_INPUT,
                              fg=self.TEXT_PRI, insertbackground=self.ACCENT,
                              relief=tk.FLAT, bd=8)
        self.entry.pack(fill=tk.X, expand=True)
        self.entry.bind("<Return>", self._on_send)
        self.entry.bind("<KeyRelease>", self._on_key)

        send_btn = tk.Button(input_row, text="Send ➤",
                              font=(self.FONT_UI, 11, "bold"),
                              bg=self.ACCENT, fg="#0D1117",
                              activebackground="#79B8FF", activeforeground="#0D1117",
                              relief=tk.FLAT, padx=18, pady=6,
                              cursor="hand2", command=self._on_send)
        send_btn.pack(side=tk.LEFT, padx=(8, 0))



    def _on_frame_resize(self, event):
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))

    def _on_canvas_resize(self, event):
        self.chat_canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.chat_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _scroll_bottom(self):
        self.root.update_idletasks()
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))
        self.chat_canvas.yview_moveto(1.0)

    def _add_message(self, text: str, sender: str = "bot", delay: float = 0):
        """Append a message bubble to the chat frame."""
        is_bot = (sender == "bot")
        is_system = (sender == "system")

        outer = tk.Frame(self.messages_frame, bg=self.BG_DARK)
        outer.pack(fill=tk.X, padx=12, pady=4)

        if is_system:
        
            tk.Label(outer, text=text, fg=self.TEXT_SEC, bg=self.BG_DARK,
                     font=(self.FONT_UI, 9, "italic"),
                     wraplength=600, justify=tk.CENTER).pack(pady=2)
            self._scroll_bottom()
            return

        row = tk.Frame(outer, bg=self.BG_DARK)
        row.pack(fill=tk.X)

        bubble_color  = self.BG_BOT if is_bot else self.BG_USER
        text_color    = self.TEXT_BOT if is_bot else "#BFD9F7"
        label_text    = "🤖 Chatterly" if is_bot else ("🧑 " + (self.username or "You"))
        label_color   = self.ACCENT if is_bot else self.WARN
        anchor_side   = tk.LEFT if is_bot else tk.RIGHT

        wrapper = tk.Frame(row, bg=self.BG_DARK)
        if is_bot:
            wrapper.pack(side=tk.LEFT, anchor="nw")
        else:
            wrapper.pack(side=tk.RIGHT, anchor="ne")

        tk.Label(wrapper, text=label_text, fg=label_color, bg=self.BG_DARK,
                 font=(self.FONT_UI, 8, "bold")).pack(anchor="w" if is_bot else "e",
                                                       padx=4, pady=(0, 2))

       
        bubble = tk.Frame(wrapper, bg=bubble_color, padx=14, pady=10)
        bubble.pack(anchor="w" if is_bot else "e")

        win_w = self.root.winfo_width() or 900
        wrap = min(int(win_w * 0.55), 520)
        tk.Label(bubble, text=text, fg=text_color, bg=bubble_color,
                 font=(self.FONT_UI, 11), wraplength=wrap,
                 justify=tk.LEFT, anchor="w").pack(anchor="w")

        ts = datetime.now().strftime("%I:%M %p")
        tk.Label(wrapper, text=ts, fg=self.TEXT_SEC, bg=self.BG_DARK,
                 font=(self.FONT_UI, 7)).pack(anchor="e" if not is_bot else "w",
                                               padx=4)

        self._scroll_bottom()

    def _show_typing(self):
        """Show animated typing indicator."""
        self._typing_row = tk.Frame(self.messages_frame, bg=self.BG_DARK)
        self._typing_row.pack(fill=tk.X, padx=12, pady=2, anchor="w")
        self._typing_label = tk.Label(self._typing_row, text="🤖 Chatterly is typing  ●○○",
                                       fg=self.TEXT_SEC, bg=self.BG_DARK,
                                       font=(self.FONT_UI, 9, "italic"))
        self._typing_label.pack(side=tk.LEFT)
        self._animate_typing()
        self._scroll_bottom()

    def _animate_typing(self):
        if hasattr(self, "_typing_label") and self._typing_label.winfo_exists():
            frame = TYPING_FRAMES[self.typing_frame_idx % len(TYPING_FRAMES)]
            self._typing_label.config(text=f"🤖 Chatterly is typing  {frame}")
            self.typing_frame_idx += 1
            self.typing_anim_id = self.root.after(200, self._animate_typing)

    def _hide_typing(self):
        if self.typing_anim_id:
            self.root.after_cancel(self.typing_anim_id)
            self.typing_anim_id = None
        if hasattr(self, "_typing_row") and self._typing_row.winfo_exists():
            self._typing_row.destroy()

    def _on_key(self, event):
        text = self.input_var.get().strip()
        if text:
            self.hint_label.config(text=f"  {len(text)} character{'s' if len(text) != 1 else ''}")
        else:
            self.hint_label.config(text="Type your message...")

    def _on_send(self, event=None):
        raw = self.input_var.get()
        clean = raw.strip()
        if not clean:
            return
        self.input_var.set("")
        self.hint_label.config(text="Type your message...")
        self._handle_input(clean)

    def _start_session(self):
        self.root.update()
        self._add_message("──────  New Session Started  ──────", sender="system")

        greet_lines = [
            "Hello there! 👋 I'm Chatterly — your rule-based AI assistant, crafted right here at DecodeLabs.",
            "I run on pure logic: no machine learning, no neural nets, no hallucinations. Just clean, deterministic rules. 🧠",
            "Before we dive in — what's your name? (You can skip this by typing anything else!)"
        ]

        def stream_greet(idx=0):
            if idx < len(greet_lines):
                self._bot_speak(greet_lines[idx], then=lambda: stream_greet(idx + 1), delay=0.8 + idx * 0.3)
            else:
                self.awaiting_name = True
                self.session_started = True

        stream_greet()

    def _bot_speak(self, text: str, then=None, delay=0.6):
        """Show typing indicator, then reveal message after delay."""
        def _task():
            time.sleep(delay)
            self.root.after(0, self._hide_typing)
            self.root.after(0, lambda: self._add_message(text, sender="bot"))
            if then:
                self.root.after(0, then)

        self._show_typing()
        threading.Thread(target=_task, daemon=True).start()

    def _handle_input(self, raw: str):
        
        self._add_message(raw, sender="user")

        if self.awaiting_name:
            clean = raw.strip()
            if len(clean) <= 30 and not any(c in clean for c in ["?", "!", "="]):
              
                self.username = clean.title()
                self.awaiting_name = False
                self._bot_speak(
                    f"Wonderful to meet you, {self.username}! 🌟",
                    then=self._show_topic_menu, delay=0.5
                )
            else:
              
                self.awaiting_name = False
                self._bot_speak(
                    "No worries! I'll just call you 'friend' 😊",
                    then=self._show_topic_menu, delay=0.5
                )
            return

        self._process_message(raw)

    def _process_message(self, raw: str):
        clean = raw.strip().lower()

        if clean in ("menu", "topics", "back", "main menu", "change topic"):
            self._show_topic_menu()
            return

        for exit_cmd in ["exit", "quit", "close", "/exit", "/quit"]:
            if clean == exit_cmd or clean.startswith(exit_cmd + " "):
                farewell = f"Goodbye{', ' + self.username if self.username else ''}! 👋 Thanks for chatting with Chatterly. Session ending in 3 seconds..."
                self._bot_speak(farewell, delay=0.4)
                self.root.after(4000, self.root.destroy)
                return

        if self.current_topic == "food":
            response = get_food_recommendation(raw)
            response += "\n\nWant another region? Just type it, or type 'menu' to switch topics. 🍽️"
            delay = min(0.4 + len(response) * 0.003, 1.5)
            self._bot_speak(response, delay=delay)
            return

        if self.current_topic == "story":
            response = get_story(raw)
            response += "\n\n📖 Want another story? Give me a theme (adventure, mystery, fantasy, horror, love, sci-fi, friendship) or type 'menu'."
            delay = min(0.4 + len(response) * 0.003, 1.5)
            self._bot_speak(response, delay=delay)
            return

        response = get_response(raw, self.username)

        if response == "__EXIT__":
            farewell = f"Goodbye{', ' + self.username if self.username else ''}! 👋 Thanks for chatting with Chatterly. Session ending in 3 seconds..."
            self._bot_speak(farewell, delay=0.4)
            self.root.after(4000, self.root.destroy)
            return

        delay = min(0.4 + len(response) * 0.003, 1.5)
        self._bot_speak(response, delay=delay)

    def _show_topic_menu(self):
        self.current_topic = None
        self._bot_speak("What would you like to talk about? 👇", then=self._render_topic_buttons, delay=0.6)

    def _render_topic_buttons(self):
        """Display a row of clickable topic-selection buttons in the chat."""
        outer = tk.Frame(self.messages_frame, bg=self.BG_DARK)
        outer.pack(fill=tk.X, padx=12, pady=(2, 8))

        self._topic_btn_frame = tk.Frame(outer, bg=self.BG_DARK)
        self._topic_btn_frame.pack(anchor="w")

        options = [
            ("🤖  Tech & AI", "tech"),
            ("🍽️  Food Recommendations", "food"),
            ("📖  Story Telling", "story"),
            ("💼  Internship Info", "internship"),
            ("💬  General Chat", "general"),
        ]
        for label, key in options:
            btn = tk.Button(self._topic_btn_frame, text=label,
                             font=(self.FONT_UI, 10, "bold"),
                             bg=self.BG_INPUT, fg=self.TEXT_PRI,
                             activebackground=self.ACCENT, activeforeground="#0D1117",
                             relief=tk.FLAT, padx=14, pady=8, cursor="hand2",
                             anchor="w", justify=tk.LEFT,
                             command=lambda k=key, l=label: self._on_topic_selected(k, l))
            btn.pack(side=tk.TOP, fill=tk.X, pady=2)

        self._scroll_bottom()

    def _on_topic_selected(self, key: str, label: str):
      
        if self._topic_btn_frame is not None and self._topic_btn_frame.winfo_exists():
            self._topic_btn_frame.master.destroy()
            self._topic_btn_frame = None

        self._add_message(label.strip(), sender="user")
        self.current_topic = key

        intros = {
            "tech":       "Awesome! 🤖 Ask me anything about AI, Machine Learning, Deep Learning, NLP, Python, or rule-based systems!",
            "food":       "Yum! 🍽️ Tell me a region or cuisine you're craving — Italian, Chinese, Indian, Pakistani, Mexican, Japanese, Thai, French, American, Korean, Mediterranean, or Middle Eastern!",
            "story":      "📖 Let's tell a story! Give me a theme — adventure, mystery, fantasy, horror, love, sci-fi, or friendship — or just say 'surprise me'!",
            "internship": "💼 Ask me anything about the DecodeLabs internship, Project 1, or how this chatbot was built!",
            "general":    "😊 Great, let's just chat! Ask me anything — say 'help' for a reminder of what I can do, or 'menu' to switch topics.",
        }
        self._bot_speak(intros.get(key, "Let's chat!"), delay=0.5)



def main():
    root = tk.Tk()

    try:
        from ctypes import windll, byref, sizeof, c_int
        HWND = windll.user32.GetParent(root.winfo_id())
        DWMWA_USE_IMMERSIVE_DARK_MODE = 20
        windll.dwmapi.DwmSetWindowAttribute(
            HWND, DWMWA_USE_IMMERSIVE_DARK_MODE,
            byref(c_int(1)), sizeof(c_int))
    except:
        pass 
    app = ChatterlyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
