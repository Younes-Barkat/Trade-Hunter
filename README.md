# Trade Hunter Bot

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Telegram](https://img.shields.io/badge/Telegram-Bot-blue.svg)
![Gemini](https://img.shields.io/badge/Gemini-AI-orange.svg)

**A Telegram bot that turns messy crypto trading signals into clean, readable formats.**

---

## why i Built This

Honestly? I just got tired of reading messy trade setups in Telegram groups. You know the ones—random formatting, missing info, emojis everywhere, inconsistent structure. It was driving me crazy trying to figure out entries, targets, and stop losses.

So, I built this bot to make my life easier by doing the annoying work. Just forward it any signal, no matter how chaotic, and it extracts everything into a neat format.

## what it Does

- takes any crypto trading signal message (even if not well formed)
- extracts: coin/symbol, trade type, leverage, entry price, targets, stop loss
- he delivers a clean and organized format
- Applies Google's Gemini artificial intelligence technology to comprehend the signal

Simple as that.

## Quick Start

### You'll Need

- Python 3.7 or higher
- A Telegram Bot Token (get it from [@BotFather](https://t.me/BotFather))
- A Google Gemini API key (get it from [Google AI Studio](https://aistudio.google.com/))

### Installation

```bash
# Clone the repo
git clone https://github.com/Younes-Barkat/Trade-Hunter.git
cd Trade-Hunter

# Install dependencies
pip install -r requirements.txt

# Create a .env file with your credentials
BOT_USERNAME=your_bot_username
TELEGRAM_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

### Run It

```bash
python TradeHunter.py
```

That's it. The bot will start running and you can message it on telegram.

## How to Use

1. Start a chat with your bot on Telegram
2. send `/start` to see the welcome message
3. Forward or paste any crypto signal
4. Get back a nicely formatted version

### Example

**What you send:**

```
HURRY Up guys sell $BTC he is falling down!!!
entry around 100k or less
tp1: 98990 tp2: 98000 tp3 97543
sl 5-10%
lev 20x
```

**What you get back:**

```
Coin: BTC/USDT
Type: SHORT
Leverage: 20x

Entry: 100000

Targets:
Target 1: 98990
Target 2: 98000
Target 3: 97543

Stop Loss: 5-10%
```

## Project Structure

```
trade-hunter-bot/
│
├── TradeHunter.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Dependencies

- `python-telegram-bot` - For Telegram bot functionality
- `google-generativeai` - Google's Gemini AI
- `python-dotenv` - Environment variable management

## Notes

- this bot uses Gemini 2.5 Flash Lite (it's fast and cheap)
- if it can nott find a signal in your message, he will tell you
- works with LONG and SHORT signals
- Handles missing information gracefully.

## Issues?

if something breaks or you have ideas, open an issue. i will take a look when i can.

## License

MIT License - do whatever you want with it.

## Author

**Younes Barkat**

- GitHub: [@Younes-Barkat](https://github.com/Younes-Barkat)
- Links: [linktr.ee/Younes_Barkat](https://linktr.ee/Younes_Barkat)

---

Made because reading messy signals was getting old 🤷‍♂️
