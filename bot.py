import asyncio
from telethon import TelegramClient, events

api_id = 34281401
api_hash = "d5984e8cdd27e07ecd3888c21d3521a8"

client = TelegramClient("session", api_id, api_hash)

@client.on(events.NewMessage(pattern=r"\.ping"))
async def ping(event):
    await event.reply("🔥 البوت شغال")

@client.on(events.NewMessage(pattern=r"^1 (\d+) (.+)"))
async def repeat(event):
    count = int(event.pattern_match.group(1))
    text = event.pattern_match.group(2)

    if count > 20:
        return await event.reply("❗ الحد 20 مرة")

    await event.reply("\n".join([text] * count))

async def main():
    await client.start()
    print("Bot running...")
    await client.run_until_disconnected()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
loop.run_until_complete(main())
