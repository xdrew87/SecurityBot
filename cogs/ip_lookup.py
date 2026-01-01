import discord
from discord.ext import commands
import requests
import json
from datetime import datetime

class IPLookup(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="iplookup", aliases=["ip"])
    async def ip_lookup(self, ctx, ip: str):
        """Look up IP address information"""
        try:
            # Create embed
            embed = discord.Embed(
                title=f"IP Lookup: {ip}",
                color=discord.Color.blue(),
                timestamp=datetime.utcnow()
            )
            
            # Use ip-api.com (free, no key required)
            response = requests.get(f"http://ip-api.com/json/{ip}", timeout=10)
            data = response.json()
            
            if data['status'] == 'success':
                embed.add_field(name="Country", value=data.get('country', 'N/A'), inline=True)
                embed.add_field(name="City", value=data.get('city', 'N/A'), inline=True)
                embed.add_field(name="ISP", value=data.get('isp', 'N/A'), inline=True)
                embed.add_field(name="Organization", value=data.get('org', 'N/A'), inline=True)
                embed.add_field(name="Region", value=data.get('regionName', 'N/A'), inline=True)
                embed.add_field(name="Latitude", value=data.get('lat', 'N/A'), inline=True)
                embed.add_field(name="Longitude", value=data.get('lon', 'N/A'), inline=True)
                embed.add_field(name="Timezone", value=data.get('timezone', 'N/A'), inline=True)
                embed.set_footer(text="Data from ip-api.com")
            else:
                embed.description = "Invalid IP address or unable to lookup"
                embed.color = discord.Color.red()
            
            await ctx.send(embed=embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"Failed to lookup IP: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)

async def setup(bot):
    await bot.add_cog(IPLookup(bot))
