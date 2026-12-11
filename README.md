# discord-futbol-bots

## About

`discord-futbol-bots` is a four-persona Argentine football Discord meme bot suite (`Robot 9/12`, `Gerson`, and companion personas) built in Python with regex/keyword trigger matching.

## Features

- **Multi-Persona Dispatch:** Routes chat triggers to distinct character responses.
- **Offline Trigger Tests:** Validates pattern matching without requiring a live Discord gateway connection.

## How to Use

### Setup & Tests

Set your Discord bot token in a local `.env` file, then run offline tests:

```bash
python -m unittest discover -s tests -v
```
