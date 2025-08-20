# cogs/cog_example.py
import discord
from discord.ext import commands

class ExampleCog(commands.Cog):
    """A simple example cog for demonstration purposes."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="ping")
    async def ping(self, ctx: commands.Context):
        """Replies with Pong!"""
        await ctx.send("Pong!")

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{self.__class__.__name__} loaded and ready.")

# Setup function required for Cogs
async def setup(bot: commands.Bot):
    await bot.add_cog(ExampleCog(bot))
