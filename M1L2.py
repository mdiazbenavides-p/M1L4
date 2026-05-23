import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def flip_coin(ctx):
    flip = random.randint(0, 1)
    if flip == 0:
        await ctx.send("HEADS")
    else:
        await ctx.send("TAILS")

bot.run("MTUwNTI1MDI3NzAzOTY2OTM0MA.GawauA.2aQjtXnRy4aeyzYRW-7wqkQsE7XftZFwJLzfpg")
