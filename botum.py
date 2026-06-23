import discord
from discord.ext import commands

TOKEN = ""

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")

@bot.command()
async def katil(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send("Ses kanalına katıldım.")
    else:
        await ctx.send("Önce bir ses kanalına gir.")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

bot.run("")

import whisper

model = whisper.load_model("base")

result = model.transcribe("kayit.wav", language="tr")

print(result["merhaba"])