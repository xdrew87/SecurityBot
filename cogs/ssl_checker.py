import discord
from discord.ext import commands
import ssl
import socket
from datetime import datetime
from cryptography import x509
from cryptography.hazmat.backends import default_backend

class SSLChecker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="sslcheck", aliases=["ssl"])
    async def ssl_check(self, ctx, domain: str):
        """Check SSL certificate information for a domain"""
        try:
            # Remove protocol if included
            domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
            
            embed = discord.Embed(
                title=f"SSL Certificate: {domain}",
                color=discord.Color.green(),
                timestamp=datetime.utcnow()
            )
            
            # Get certificate
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert_der = ssock.getpeercert(binary_form=True)
                    cert = x509.load_der_x509_certificate(cert_der, default_backend())
            
            # Extract information
            subject = cert.subject
            issuer = cert.issuer
            
            embed.add_field(name="Subject", value=str(subject).split(">,")[0].replace("<Name(", "")[:1024], inline=False)
            embed.add_field(name="Issuer", value=str(issuer).split(">,")[0].replace("<Name(", "")[:1024], inline=False)
            embed.add_field(name="Valid From", value=cert.not_valid_before.strftime("%Y-%m-%d %H:%M:%S"), inline=True)
            embed.add_field(name="Valid Until", value=cert.not_valid_after.strftime("%Y-%m-%d %H:%M:%S"), inline=True)
            
            # Check expiration
            days_until_expiry = (cert.not_valid_after - datetime.utcnow()).days
            status = "✅ Valid" if days_until_expiry > 0 else "❌ Expired"
            embed.add_field(name="Status", value=f"{status} ({days_until_expiry} days)", inline=True)
            
            # Serial number
            embed.add_field(name="Serial Number", value=str(cert.serial_number), inline=False)
            
            # Public key info
            embed.add_field(name="Public Key Algorithm", value=cert.public_key().__class__.__name__, inline=True)
            embed.add_field(name="Signature Algorithm", value=str(cert.signature_algorithm_oid._name), inline=True)
            
            embed.set_footer(text="SSL/TLS Certificate Information")
            await ctx.send(embed=embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"Failed to retrieve SSL certificate: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)

async def setup(bot):
    await bot.add_cog(SSLChecker(bot))
