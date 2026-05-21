# KimmiGPT 🤖

A sarcastic, deadpan, and funny Discord bot powered by Google Gemini. Mention it in any server and brace yourself — KimmiGPT will roast you in whatever language you speak, including Hinglish.

---

## Features

- **Mention-triggered responses** — KimmiGPT only speaks when spoken to (via @mention)
- **Powered by Google Gemini** — uses `gemini-2.0-flash-lite` for fast, witty responses
- **Bilingual sass** — replies in English or Hinglish depending on how you talk to it
- **Zero chill** — sarcasm is the default setting

---

## Project Structure

```
├── main.py           # Bot logic
├── requirements.txt  # Python dependencies
├── .env              # API keys (not committed to git)
└── .gitignore        # Keeps secrets secret
```

---

## Prerequisites

- Python 3.9+
- A [Discord bot token](https://discord.com/developers/applications)
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

---

## Setup

**1. Clone the repository**

```bash
git clone https://github.com/your-username/kimmigpt.git
cd kimmigpt
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure environment variables**

Create a `.env` file in the root directory:

```env
DISCORD_TOKEN=your_discord_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```

> ⚠️ Never commit your `.env` file. It's already listed in `.gitignore`.

**4. Run the bot**

```bash
python main.py
```

You should see `Logged on as <BotName>` in your terminal when the bot is online.

---

## Usage

Invite KimmiGPT to your Discord server, then just @mention it with any message:

```
@KimmiGPT what is the meaning of life?
@KimmiGPT tum koun ho?
```

It will reply in kind — English gets English sass, Hinglish gets Hinglish sass.

---

## Dependencies

| Package | Purpose |
|---|---|
| `discord.py` | Discord bot framework |
| `google-genai` | Google Gemini API client |
| `python-dotenv` | Load secrets from `.env` |

---

## Contributing

Pull requests are welcome. If you want to make KimmiGPT funnier (if that's even possible), go ahead.

---

## License

MIT — do whatever you want, just don't blame us for the sass.
