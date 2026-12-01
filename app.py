
import discord
import os

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Bot online como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content == '!ping':
        await message.channel.send('Pong! Bot online ✅')

    if message.content == '!oi':
        await message.channel.send('Oi! Tudo bem?')

client.run(os.getenv('DISCORD_TOKEN'))
