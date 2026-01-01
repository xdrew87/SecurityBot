import discord
from discord.ext import commands
import os
import logging
from dotenv import load_dotenv
import config
from utils.logger import setup_logging

# Setup logging
logger = setup_logging()

# Load environment variables
load_dotenv()

class SecurityBot(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

# Initialize bot
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    logger.info(f"Bot logged in as {bot.user}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="for security threats | .help"
        )
    )
    print(f"✅ {bot.user} is ready!")

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    logger.error(f"Error in command {ctx.command}: {str(error)}")
    
    if isinstance(error, commands.MissingRequiredArgument):
        embed = discord.Embed(
            title="Missing Arguments",
            description=f"Command requires additional arguments. Use `.help {ctx.command}` for more info.",
            color=discord.Color.red()
        )
        await ctx.send(embed=embed)
    
    elif isinstance(error, commands.MissingPermissions):
        embed = discord.Embed(
            title="Permission Denied",
            description="You don't have permission to use this command.",
            color=discord.Color.red()
        )
        await ctx.send(embed=embed)
    
    elif isinstance(error, commands.CommandNotFound):
        embed = discord.Embed(
            title="Command Not Found",
            description=f"Command not recognized. Use `.help` to see available commands.",
            color=discord.Color.red()
        )
        await ctx.send(embed=embed)
    
    else:
        embed = discord.Embed(
            title="Error",
            description=f"An error occurred: {str(error)[:200]}",
            color=discord.Color.red()
        )
        await ctx.send(embed=embed)

async def load_cogs():
    """Load all cogs from the cogs directory"""
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py") and not filename.startswith("_"):
            cog_name = filename[:-3]
            try:
                await bot.load_extension(f"cogs.{cog_name}")
                logger.info(f"Loaded cog: {cog_name}")
                print(f"✅ Loaded cog: {cog_name}")
            except Exception as e:
                logger.error(f"Failed to load cog {cog_name}: {str(e)}")
                print(f"❌ Failed to load cog {cog_name}: {str(e)}")

@bot.event
async def setup_hook():
    """Called when the bot is starting up"""
    await load_cogs()

def main():
    """Start the bot"""
    token = config.DISCORD_TOKEN
    
    if not token:
        print("❌ ERROR: DISCORD_TOKEN not found in .env file")
        logger.error("DISCORD_TOKEN not found in .env file")
        return
    
    logger.info("Starting SecurityBot...")
    print("🚀 Starting SecurityBot...")
    
    try:
        bot.run(token)
    except Exception as e:
        logger.error(f"Failed to start bot: {str(e)}")
        print(f"❌ Failed to start bot: {str(e)}")

if __name__ == "__main__":
    main()
