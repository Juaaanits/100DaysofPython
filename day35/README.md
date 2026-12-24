# Day 35: Rain Alert

**Level:** Intermediate+ · **Status:** ✅ Done

Checks the OpenWeatherMap 12-hour forecast for Quezon City and sends a Telegram message if rain is expected.

## 📸 Demo

> Add a screenshot or GIF of this project to [`screenshots/`](screenshots/), then delete the `<!-- -->` around the image below.

<!-- ![Day 35 demo](screenshots/demo.png) -->

## 🧠 What I learned

- Calling REST APIs with `requests`
- API keys and environment variables
- Parsing JSON responses
- Telegram Bot API

## ▶️ How to run

```bash
pip install requests
```

From inside this folder (`day35/`):

```bash
export API_KEY="your-openweathermap-key"
export BOT_TOKEN="your-telegram-bot-token"
export BOT_CHATID="your-chat-id"
python main.py
```

## 📁 Files

- `main.py`

## 📝 Notes

_Anything tricky, bugs I fixed, or ideas for improvement._
