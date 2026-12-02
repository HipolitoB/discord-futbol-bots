# Discord Argentine Fútbol Meme Bot Suite

Four-persona Argentine fútbol Discord meme bot (`Robot 9/12`, `Bot Gerson`, `Bot Maradona`, and `Bot Messi`) driven by declarative rules in `triggers.json` with snowflake/URL noise stripping, accent folding, and per-channel cooldowns.

## Quick Start
```powershell
pip install -r requirements.txt
# Set DISCORD_BOT_TOKEN in .env (never commit secrets)
python bot.py
```

## Run Offline Unit Tests
```powershell
python -m unittest discover -s tests -v
```
