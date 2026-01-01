import discord
from discord.ext import commands
from datetime import datetime

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="help")
    async def help_command(self, ctx, command_name: str = None):
        """Show help for all commands or a specific command"""
        
        if command_name is None:
            # Show all commands
            embed = discord.Embed(
                title="SecurityBot - Available Commands",
                description="A comprehensive security and OSINT Discord bot",
                color=discord.Color.blue(),
                timestamp=datetime.utcnow()
            )
            
            commands_help = {
                "IP Lookup": "`.iplookup <ip>` - Get geolocation, ISP, and WHOIS data",
                "SSL Certificate": "`.sslcheck <domain>` - Check SSL certificate information",
                "Password Strength": "`.passwordcheck <password>` - Analyze password security",
                "Port Scan": "`.portscan <target> [start] [end]` - Scan for open ports (admin only)",
                "URL Analysis": "`.urlanalyze <url>` - Check URL for phishing and malware indicators",
                "DNS Lookup": "`.dnslookup <domain>` - Perform DNS enumeration",
                "Help": "`.help [command]` - Show this message or command-specific help"
            }
            
            for category, help_text in commands_help.items():
                embed.add_field(name=category, value=help_text, inline=False)
            
            embed.set_footer(text="Use .help <command> for more details on a specific command")
            await ctx.send(embed=embed)
        
        else:
            # Show specific command help
            detailed_help = {
                "iplookup": {
                    "description": "Look up information about an IP address",
                    "usage": ".iplookup 8.8.8.8",
                    "info": "Returns country, city, ISP, coordinates, and timezone information"
                },
                "sslcheck": {
                    "description": "Check SSL/TLS certificate for a domain",
                    "usage": ".sslcheck google.com",
                    "info": "Shows certificate validity, issuer, expiration date, and key info"
                },
                "passwordcheck": {
                    "description": "Analyze password strength and entropy",
                    "usage": ".passwordcheck MyP@ssw0rd!",
                    "info": "Evaluates length, character types, entropy, and provides recommendations"
                },
                "portscan": {
                    "description": "Scan target for open ports",
                    "usage": ".portscan example.com 1 1024",
                    "info": "Requires admin permissions. Limited to 1000 ports per scan."
                },
                "urlanalyze": {
                    "description": "Analyze URL for security threats",
                    "usage": ".urlanalyze https://example.com",
                    "info": "Checks for phishing patterns, malware indicators, and SSL status"
                },
                "dnslookup": {
                    "description": "Perform DNS enumeration",
                    "usage": ".dnslookup example.com",
                    "info": "Returns A, AAAA, MX, NS, TXT, and CNAME records"
                }
            }
            
            cmd = command_name.lower()
            if cmd in detailed_help:
                help_data = detailed_help[cmd]
                embed = discord.Embed(
                    title=f"Help: {cmd}",
                    description=help_data["description"],
                    color=discord.Color.green()
                )
                embed.add_field(name="Usage", value=f"`{help_data['usage']}`", inline=False)
                embed.add_field(name="Details", value=help_data["info"], inline=False)
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ No help found for command: {command_name}")

async def setup(bot):
    await bot.add_cog(Help(bot))
