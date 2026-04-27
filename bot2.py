from telethon import TelegramClient, events

api_id = 34281401
api_hash = "d5984e8cdd27e07ecd3888c21d3521a8"

client = TelegramClient("session", api_id, api_hash)

@client.on(events.NewMessage(pattern=r"\.ping"))
async def ping(event):
    await event.reply("🔥 البوت شغال")

print("Bot running...")
client.start()
client.run_until_disconnected()
