"""Single-process Discord webhook runner for the 4 Argentine fútbol meme personas."""

from __future__ import annotations

import os
import time

import discord
from dotenv import load_dotenv

from matcher import load_config, match_message


def main() -> None:
    load_dotenv()
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise RuntimeError("Missing DISCORD_BOT_TOKEN environment variable")

    config = load_config()
    cooldown = int(config.get("cooldown_seconds", 15))
    last_fired: dict[tuple[int, str], float] = {}
    webhooks: dict[int, discord.Webhook] = {}

    intents = discord.Intents.default()
    intents.message_content = True
    client = discord.Client(intents=intents)

    @client.event
    async def on_message(message: discord.Message) -> None:
        if message.author.bot or not isinstance(message.channel, discord.TextChannel):
            return
        match = match_message(message.content, config)
        if not match:
            return

        now = time.monotonic()
        key = (message.channel.id, match.rule_id)
        if now - last_fired.get(key, 0.0) < cooldown:
            return
        last_fired[key] = now

        hook = webhooks.get(message.channel.id)
        if hook is None:
            existing = await message.channel.webhooks()
            hook = existing[0] if existing else await message.channel.create_webhook(name="FutbolMemeSuite")
            webhooks[message.channel.id] = hook
        await hook.send(match.reply, username=match.username)

    client.run(token)


if __name__ == "__main__":
    main()
