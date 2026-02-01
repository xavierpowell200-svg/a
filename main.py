import os
import re
import requests
import discord
from discord.ext import commands
from discord import app_commands

FORUM_URL = "https://www.roblox.com/communities/35815907/BRAZILIAN-SPYDER#!/forums/feedback-46d12ca9"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class Client(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = Client()

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.tree.command(name="onelink", description="Get one Roblox share link from the forum page")
async def onelink(interaction: discord.Interaction):
    await interaction.response.defer(thinking=True)

    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        r = requests.get(FORUM_URL, headers=headers, timeout=15)
        html = r.text

        # Regex for share links
        matches = re.findall(r"https://roblox\.com/share\?code=[A-Za-z0-9]+", html)

        if not matches:
            await interaction.followup.send("❌ No share links found on the page.")
            return

        link = matches[0]
        await interaction.followup.send(f"✅ Found link:\n{link}")

    except Exception as e:
        await interaction.followup.send(f"❌ Error:\n```{e}```")

client.run(os.getenv("DISCORD_TOKEN"))
