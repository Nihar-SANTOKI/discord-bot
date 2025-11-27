import discord
from discord.ext import commands, tasks
import random
import datetime
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

POSSIBLE_STOP_WORDS = [
    "hello", "thanks", "cool", "nice", "lol", "bruh", "yeah", "nope",
    "agreed", "true", "fair", "interesting", "actually", "literally"
]

GIF_CATEGORIES = {
    "cat": [
        "https://media.tenor.com/BXhLJRvVyXMAAAAM/cat-cats.gif",
        "https://media.tenor.com/ZO8PU66zvJEAAAAM/cat-funny.gif",
    ],
    "flashbang": [
        "https://media.tenor.com/eF-RfVDkkjQAAAAM/flashbang-flash.gif",
    ],
    "terrifying": [
        "https://media.tenor.com/U0R3xwOxdfMAAAAM/scary-creepy.gif",
    ]
}

current_stop_word = None
stop_word_date = None

def get_daily_stop_word():
    global current_stop_word, stop_word_date
    today = datetime.date.today()
    if stop_word_date != today:
        current_stop_word = random.choice(POSSIBLE_STOP_WORDS)
        stop_word_date = today
        print(f"New stop word for {today}: {current_stop_word}")
    return current_stop_word

def get_random_gif_url():
    category = random.choice(list(GIF_CATEGORIES.keys()))
    return random.choice(GIF_CATEGORIES[category])

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    get_daily_stop_word()
    daily_reset.start()

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    stop_word = get_daily_stop_word()
    if stop_word.lower() in message.content.lower():
        gif_url = get_random_gif_url()
        await message.channel.send(gif_url)
        print(f"Stop word '{stop_word}' triggered!")
    
    await bot.process_commands(message)

@tasks.loop(hours=24)
async def daily_reset():
    get_daily_stop_word()

@bot.command(name='stopword')
async def show_stop_word(ctx):
    if ctx.author.guild_permissions.administrator:
        stop_word = get_daily_stop_word()
        await ctx.send(f"Today's stop word is: ||{stop_word}||")

@bot.command(name='test')
async def test_stop(ctx):
    gif_url = get_random_gif_url()
    await ctx.send(f"Test! {gif_url}")

bot.run(os.environ['DISCORD_TOKEN'])
