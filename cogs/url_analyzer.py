import discord
from discord.ext import commands
import requests
import validators
from datetime import datetime
from urllib.parse import urlparse

class URLAnalyzer(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="urlanalyze", aliases=["url", "urlcheck"])
    async def url_analyze(self, ctx, url: str):
        """Analyze URL for security threats"""
        try:
            # Validate URL
            if not validators.url(url):
                if not url.startswith(("http://", "https://")):
                    url = "https://" + url
                if not validators.url(url):
                    await ctx.send("❌ Invalid URL format")
                    return
            
            embed = discord.Embed(
                title=f"URL Analysis: {url}",
                color=discord.Color.blue(),
                timestamp=datetime.utcnow()
            )
            
            # Parse URL
            parsed = urlparse(url)
            embed.add_field(name="Domain", value=parsed.netloc, inline=True)
            embed.add_field(name="Protocol", value=parsed.scheme, inline=True)
            embed.add_field(name="Path", value=parsed.path or "/", inline=False)
            
            # Check with Google Safe Browsing (if API key available)
            threat_found = False
            embed.add_field(name="Malware Check", value="⚠️ Requires API key", inline=True)
            embed.add_field(name="Phishing Check", value="⚠️ Requires API key", inline=True)
            
            # Check SSL
            try:
                response = requests.head(url, timeout=5, allow_redirects=True)
                ssl_status = "✅ HTTPS" if url.startswith("https") else "⚠️ HTTP"
                embed.add_field(name="SSL/TLS", value=ssl_status, inline=True)
                embed.add_field(name="Status Code", value=str(response.status_code), inline=True)
            except Exception as e:
                embed.add_field(name="Connectivity", value=f"⚠️ {str(e)[:30]}", inline=True)
            
            # Check for suspicious patterns
            suspicious_patterns = self.check_suspicious_patterns(url)
            if suspicious_patterns:
                embed.add_field(
                    name="⚠️ Suspicious Patterns Detected",
                    value="\n".join(f"• {pattern}" for pattern in suspicious_patterns),
                    inline=False
                )
            
            # Recommendations
            recommendations = [
                "Never enter credentials in HTTP (non-HTTPS) sites",
                "Check URL carefully before clicking",
                "Use URL shortener decoder to expand shortened URLs",
                "Verify sender and authenticity"
            ]
            embed.add_field(
                name="Safety Recommendations",
                value="\n".join(f"• {rec}" for rec in recommendations),
                inline=False
            )
            
            embed.set_footer(text="URL analysis complete - Exercise caution with unknown URLs")
            await ctx.send(embed=embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"Failed to analyze URL: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)
    
    def check_suspicious_patterns(self, url):
        """Check for common phishing/malware patterns"""
        suspicious = []
        
        # Check for common phishing patterns
        phishing_keywords = ["login", "verify", "confirm", "update", "secure", "account", "suspended"]
        if any(keyword in url.lower() for keyword in phishing_keywords):
            suspicious.append("Contains phishing-related keywords")
        
        # Check for IP address instead of domain
        parsed = urlparse(url)
        if parsed.netloc.replace(".", "").isdigit():
            suspicious.append("Uses IP address instead of domain name")
        
        # Check for encoded characters
        if "%2" in url or "%3" in url:
            suspicious.append("Contains URL-encoded characters (potential obfuscation)")
        
        # Check for unusual TLD
        suspicious_tlds = [".tk", ".ml", ".ga", ".cf"]
        if any(url.lower().endswith(tld) for tld in suspicious_tlds):
            suspicious.append("Uses suspicious top-level domain")
        
        # Check for subdomain mismatch
        if url.count("@") > 0:
            suspicious.append("Contains @ character (potential phishing)")
        
        return suspicious

async def setup(bot):
    await bot.add_cog(URLAnalyzer(bot))
