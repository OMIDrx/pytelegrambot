# Telegram Utility Bot

A multi-functional Telegram bot built with **Python** and **pyTelegramBotAPI**. The bot provides useful utilities such as currency conversion, interactive menus, news shortcuts, and media sharing through Telegram.

## Features

- Currency exchange rate converter
- Interactive reply keyboards
- Inline keyboard menus
- Send photos and videos
- News shortcuts
- Contact and About sections
- Simple conversational workflow

## Technologies

- Python
- pyTelegramBotAPI
- Requests
- ExchangeRate API

## Project Structure

```
telegram-utility-bot/
├── bot.py
├── convert_currency.py
├── base.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/telegram-utility-bot.git
```

Move into the project directory:

```bash
cd telegram-utility-bot
```

Install dependencies:

```bash
pip install pyTelegramBotAPI requests
```

## Configuration

Create a `base.py` file and add your Telegram Bot Token:

```python
TOKEN = "YOUR_BOT_TOKEN"
```

You can obtain a bot token from **@BotFather** on Telegram.

## Running the Bot

```bash
python bot.py
```

## Available Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message |
| `/help` | Help information |
| `/contact` | Contact information |
| `/news` | Open news websites |
| `/menu` | Display interactive menu |
| `/convert` | Convert currencies |
| `/media` | Send sample photos or videos |

## Currency Converter

The bot uses the ExchangeRate API to retrieve real-time exchange rates.

Example:

```
/convert

USD
EUR
```

Output:

```
Exchange Rate: 0.92
```

## Future Improvements

- Support amount conversion
- Display currency names
- Error handling for invalid currencies
- Exchange rate history
- Database integration
- Admin panel
- Logging system

## Contributing

Contributions, suggestions, and improvements are welcome. Feel free to open an issue or submit a pull request.

---

If you found this project useful, consider giving it a ⭐ on GitHub.
