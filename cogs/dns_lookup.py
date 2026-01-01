import discord
from discord.ext import commands
import dns.resolver
from datetime import datetime

class DNSLookup(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="dnslookup", aliases=["dns"])
    async def dns_lookup(self, ctx, domain: str):
        """Perform DNS enumeration"""
        try:
            domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
            
            embed = discord.Embed(
                title=f"DNS Lookup: {domain}",
                color=discord.Color.blue(),
                timestamp=datetime.utcnow()
            )
            
            record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME']
            
            for record_type in record_types:
                try:
                    answers = dns.resolver.resolve(domain, record_type)
                    records = []
                    
                    for rdata in answers:
                        records.append(str(rdata))
                    
                    if records:
                        embed.add_field(
                            name=f"{record_type} Records",
                            value="\n".join(records[:5]),  # Limit to 5 records
                            inline=False
                        )
                except:
                    pass
            
            embed.set_footer(text="DNS enumeration completed")
            await ctx.send(embed=embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"DNS lookup failed: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)

async def setup(bot):
    await bot.add_cog(DNSLookup(bot))
