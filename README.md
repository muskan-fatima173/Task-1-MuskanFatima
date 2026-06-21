# Chatterly 🤖

A rule-based AI chatbot with a polished, dark-themed desktop GUI built in Python/Tkinter. Chatterly matches user input against a library of predefined intents and responds with logic — no machine learning, no hallucinations, just deterministic pattern matching.

Built as **Project 1** of the DecodeLabs AI internship.

---

## Features

- **Conversational intents** — greetings, small talk, mood check-ins, jokes, fun facts, and farewells
- **AI/tech Q&A** — built-in explanations for AI, ML, Deep Learning, NLP, Python, and rule-based systems
- **Live data tokens** — ask for the time, date, or year and get a real-time answer
- **Food recommendations** — cuisine suggestions across 12 regions (Italian, Chinese, Indian, Pakistani, Mexican, Japanese, Thai, French, American, Korean, Mediterranean, Middle Eastern)
- **Short story telling** — themed micro-stories (adventure, mystery, fantasy, horror, love, sci-fi, friendship) or a random "surprise me" pick
- **Topic menu** — clickable buttons to jump between Tech & AI, Food, Stories, Internship Info, and General Chat
- **Personalization** — asks for your name at the start of the session and uses it in responses
- **Animated chat UI** — typing indicator, delayed message reveal, and auto-scrolling message bubbles
- **Graceful exit** — type `exit`, `quit`, or `close` to end the session

---

## Requirements

- Python 3.7+
- Tkinter (included with most standard Python installations)

No external/third-party packages are required — Chatterly only uses the Python standard library (`tkinter`, `threading`, `time`, `random`, `re`, `datetime`).

> **Note:** On some Linux distributions, Tkinter must be installed separately:
> ```bash
> sudo apt-get install python3-tk
> ```

---

## Getting Started

1. Clone or download this repository.
2. Run the app:
   ```bash
   python chatterly.py
   ```
3. Chatterly will greet you and ask for your name, then present a topic menu to start chatting.

---

## How to Use

- **Free-form chat** — just type naturally; Chatterly matches your message against its intent library.
- **Switch topics** — type `menu`, `topics`, `back`, or `main menu` at any time.
- **Food mode** — type a region/cuisine name (e.g. `Pakistani`, `Italian`) to get recommendations.
- **Story mode** — type a theme (e.g. `mystery`, `sci-fi`) or `surprise me` for a random story.
- **Get help** — type `help` to see what Chatterly can talk about.
- **Exit** — type `exit`, `quit`, or `close` to end the session (the window closes automatically after a short delay).

---

## Project Structure

Chatterly is a single-file application (`chatterly.py`) organized into the following sections:

| Section | Purpose |
|---|---|
| `INTENTS` | Dictionary mapping phrases to one or more candidate responses |
| `KEYWORD_MAP` | Maps loose keywords (e.g. `"sad"`, `"python"`) to a matching intent |
| `FOOD_BY_REGION` | Cuisine recommendations grouped by region |
| `STORIES` | Short stories grouped by theme |
| `get_food_recommendation()` | Matches user input to a region and returns food suggestions |
| `get_story()` | Matches user input to a story theme, or picks one at random |
| `_resolve_tokens()` | Substitutes dynamic tokens (`__TIME__`, `__DATE__`, `__YEAR__`, `{name}`) into a response |
| `get_response()` | Core matching engine: exact match → keyword match → substring match → fallback |
| `ChatterlyApp` | Tkinter GUI class — builds the window, chat bubbles, typing animation, topic buttons, and input handling |
| `main()` | Entry point; launches the Tkinter window (with Windows dark-mode title bar support) |

---

## How the Matching Engine Works

When you send a message, `get_response()` tries to find a match in this order:

1. **Exact match** — the cleaned input exactly matches an intent key in `INTENTS`.
2. **Keyword match** — a keyword from `KEYWORD_MAP` appears anywhere in the input.
3. **Substring match** — any intent key longer than 4 characters appears within the input.
4. **Fallback** — if nothing matches, a random "I don't understand" message is returned.

Responses can include `{name}` (replaced with your provided name, if any) and special tokens like `__TIME__`, `__DATE__`, and `__YEAR__`, which are resolved live using `datetime.now()`.

---

## Customization

Chatterly is easy to extend:

- **Add a new intent** — add a key/response list to `INTENTS`. Add keyword aliases to `KEYWORD_MAP` if needed.
- **Add a new cuisine** — add a region key and a list of dishes to `FOOD_BY_REGION`.
- **Add a new story theme** — add a theme key and story text to `STORIES`.
- **Adjust the look** — colors, fonts, and window size are all defined as class attributes at the top of `ChatterlyApp` (`BG_DARK`, `ACCENT`, `FONT_UI`, etc.).

---

## Notes

- This is a **rule-based** system: it does not learn, train, or use any ML/AI model. All behavior is explicit and traceable.
- The GUI uses threading to simulate a "typing..." delay without freezing the interface.
- Dark-mode title bar support is Windows-only and silently skipped on other platforms.

---

## License

This project was created for educational purposes as part of the DecodeLabs AI internship program.
