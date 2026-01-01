import discord
from discord.ext import commands
import socket
import asyncio
from datetime import datetime

class PortScanner(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="portscan", aliases=["scan"])
    @commands.has_permissions(administrator=True)
    async def port_scan(self, ctx, target: str, start_port: int = 1, end_port: int = 1024):
        """Scan target for open ports (admin only)"""
        try:
            # Validate input
            if start_port < 1 or end_port > 65535:
                await ctx.send("⚠️ Port range must be between 1 and 65535")
                return
            
            if end_port - start_port > 1000:
                await ctx.send("⚠️ Scan range limited to 1000 ports maximum")
                end_port = start_port + 1000
            
            # Resolve hostname if needed
            try:
                target_ip = socket.gethostbyname(target)
            except socket.gaierror:
                await ctx.send(f"❌ Could not resolve hostname: {target}")
                return
            
            embed = discord.Embed(
                title=f"Port Scan: {target} ({target_ip})",
                description=f"Scanning ports {start_port}-{end_port}...",
                color=discord.Color.blue()
            )
            status_msg = await ctx.send(embed=embed)
            
            open_ports = []
            
            # Scan ports
            for port in range(start_port, end_port + 1):
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(0.5)
                    result = sock.connect_ex((target_ip, port))
                    
                    if result == 0:
                        service = self.get_service_name(port)
                        open_ports.append((port, service))
                    
                    sock.close()
                except:
                    pass
                
                # Update status every 100 ports
                if (port - start_port) % 100 == 0:
                    embed.description = f"Scanning ports {start_port}-{end_port}...\nProgress: {port - start_port}/{end_port - start_port}"
                    try:
                        await status_msg.edit(embed=embed)
                    except:
                        pass
            
            # Results embed
            result_embed = discord.Embed(
                title=f"Port Scan Results: {target}",
                color=discord.Color.green() if open_ports else discord.Color.orange(),
                timestamp=datetime.utcnow()
            )
            
            if open_ports:
                ports_text = "\n".join([f"**{port}** - {service}" for port, service in open_ports])
                result_embed.add_field(
                    name=f"Open Ports Found: {len(open_ports)}",
                    value=ports_text[:1024],
                    inline=False
                )
            else:
                result_embed.description = "No open ports found in the specified range"
            
            result_embed.add_field(name="Target", value=target_ip, inline=True)
            result_embed.add_field(name="Port Range", value=f"{start_port}-{end_port}", inline=True)
            result_embed.set_footer(text="Port scan completed")
            
            await ctx.send(embed=result_embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"Port scan failed: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)
    
    def get_service_name(self, port):
        """Get common service name for port"""
        common_ports = {
            20: "FTP-DATA",
            21: "FTP",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            143: "IMAP",
            443: "HTTPS",
            445: "SMB",
            3306: "MySQL",
            3389: "RDP",
            5432: "PostgreSQL",
            5900: "VNC",
            8080: "HTTP-Alt",
            8443: "HTTPS-Alt"
        }
        return common_ports.get(port, "Unknown")

async def setup(bot):
    await bot.add_cog(PortScanner(bot))
