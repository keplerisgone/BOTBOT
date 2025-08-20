import discord
from discord.ext import commands
from dotenv import load_dotenv
import asyncio

import os
import datetime

# 봇 설정
intents = discord.Intents.default()
intents.messages = True
intents.guilds = True
intents.message_content = True  # 메시지 내용을 처리하려면 필요
bot = commands.Bot(command_prefix="!", intents=intents)
cog_list = ["lol", "log", "alert", "server_request"]

os.makedirs("var/chats", exist_ok=True)
os.makedirs("var/logs", exist_ok=True)

# 디스코드 봇 토큰
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

# Load
@bot.event
async def on_ready():
	print(f"봇이 로그인했습니다: {bot.user}")
	print("등록된 명령어:")
	for command in bot.commands:
		print(f"- {command.name}")

# Unload Extensions(Cogs)
@bot.command(name="unload")
async def unload_extension(ctx, extension=None):
	if extension is not None:
		await unload_function(extension)
		await ctx.send(f"**{extension}** 기능을 종료했습니다!")
	else:
		await unload_function(None)
		await ctx.send("모든 기능을 종료했습니다!")
  
async def unload_function(extension=None):
	if extension is not None:
		try:
			await bot.unload_extension(f"cogs.{extension}")
		except (commands.ExtensionNotFound, commands.ExtensionNotLoaded):
			pass
	else:
		for filename in os.listdir("cogs"):
			if filename.endswith(".py"):
				try:
					await bot.unload_extension(f"cogs.{filename[:-3]}")
				except (commands.ExtensionNotFound, commands.ExtensionNotLoaded):
					pass

# Reload Cogs
@bot.command(name="reload")
async def reload_extension(ctx, extension=None):
    if extension is not None:
        await unload_function(extension)
        try:
            await bot.load_extension(f"cogs.{extension}")
        except commands.ExtensionNotFound:
            await ctx.send(f":x: '{extension}'을(를) 파일을 찾을 수 없습니다!")
        except (commands.NoEntryPointError, commands.ExtensionFailed):
            await ctx.send(f":x: '{extension}'을(를) 불러오는 도중 에러가 발생했습니다!")
        else:
            await ctx.send(f":white_check_mark: '{extension}'을(를) 다시 불러왔습니다!")
    else:
        for filename in os.listdir("cogs"):
            if filename.endswith(".py"):
                await unload_function(filename[:-3])
                try:
                    await bot.load_extension(f"cogs.{filename[:-3]}")
                except commands.ExtensionNotFound:
                    await ctx.send(f":x: '{filename[:-3]}'을(를) 파일을 찾을 수 없습니다!")
                except (commands.NoEntryPointError, commands.ExtensionFailed):
                    await ctx.send(f":x: '{filename[:-3]}'을(를) 불러오는 도중 에러가 발생했습니다!")
        await ctx.send(":white_check_mark: reload 작업을 완료하였습니다!")


async def load_extensions():
	for item in cog_list:
		try:
			await bot.load_extension(f"cogs.{item}")  # 비동기 로드
			print(f"cogs.{item} 로드 완료")
		except Exception as e:
			print(f"Cog 로드 실패: {e}")

if __name__ == "__main__":
	async def main():
		async with bot:
			await load_extensions()  # Cog 로드
			await bot.start(DISCORD_TOKEN)

asyncio.run(main())

# # 봇 실행
# if __name__ == "__main__":
#     bot.load_extension("cogs.log")
#     bot.run(DISCORD_TOKEN)
