import discord
from discord.ext import commands
import math
import string
from datetime import datetime

class PasswordChecker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name="passwordcheck", aliases=["passcheck", "pwcheck"])
    async def password_check(self, ctx, password: str):
        """Analyze password strength and entropy"""
        try:
            strength = self.analyze_password(password)
            
            embed = discord.Embed(
                title="Password Strength Analysis",
                color=self.get_color_by_strength(strength['score']),
                timestamp=datetime.utcnow()
            )
            
            # Strength level
            strength_levels = {
                0: "Very Weak ❌",
                1: "Weak ⚠️",
                2: "Fair ⚠️",
                3: "Good ✅",
                4: "Strong ✅",
                5: "Very Strong 🔒"
            }
            
            embed.add_field(
                name="Strength Level",
                value=strength_levels.get(strength['score'], "Unknown"),
                inline=False
            )
            
            # Length
            embed.add_field(name="Length", value=str(len(password)), inline=True)
            
            # Entropy
            entropy = self.calculate_entropy(password)
            embed.add_field(name="Entropy (bits)", value=f"{entropy:.2f}", inline=True)
            
            # Character types
            embed.add_field(
                name="Uppercase Letters",
                value="Yes ✅" if any(c.isupper() for c in password) else "No ❌",
                inline=True
            )
            embed.add_field(
                name="Lowercase Letters",
                value="Yes ✅" if any(c.islower() for c in password) else "No ❌",
                inline=True
            )
            embed.add_field(
                name="Numbers",
                value="Yes ✅" if any(c.isdigit() for c in password) else "No ❌",
                inline=True
            )
            embed.add_field(
                name="Special Characters",
                value="Yes ✅" if any(c in string.punctuation for c in password) else "No ❌",
                inline=True
            )
            
            # Recommendations
            recommendations = self.get_recommendations(password, strength)
            if recommendations:
                embed.add_field(
                    name="Recommendations",
                    value="\n".join(f"• {rec}" for rec in recommendations),
                    inline=False
                )
            
            embed.set_footer(text="Password strength analysis - use strong, unique passwords")
            await ctx.send(embed=embed)
            
        except Exception as e:
            error_embed = discord.Embed(
                title="Error",
                description=f"Failed to analyze password: {str(e)}",
                color=discord.Color.red()
            )
            await ctx.send(embed=error_embed)
    
    def analyze_password(self, password):
        """Analyze password and return score"""
        score = 0
        
        # Length scoring
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
        
        # Character variety
        if any(c.isupper() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in string.punctuation for c in password):
            score += 1
        
        return {'score': min(score, 5), 'length': len(password)}
    
    def calculate_entropy(self, password):
        """Calculate password entropy in bits"""
        charset_size = 0
        
        if any(c.isupper() for c in password):
            charset_size += 26
        if any(c.islower() for c in password):
            charset_size += 26
        if any(c.isdigit() for c in password):
            charset_size += 10
        if any(c in string.punctuation for c in password):
            charset_size += len(string.punctuation)
        
        if charset_size == 0:
            return 0
        
        entropy = len(password) * math.log2(charset_size)
        return entropy
    
    def get_color_by_strength(self, score):
        """Get color based on strength score"""
        colors = {
            0: discord.Color.red(),
            1: discord.Color.orange(),
            2: discord.Color.yellow(),
            3: discord.Color.blue(),
            4: discord.Color.green(),
            5: discord.Color.dark_green()
        }
        return colors.get(score, discord.Color.grey())
    
    def get_recommendations(self, password, strength):
        """Get recommendations for password improvement"""
        recommendations = []
        
        if len(password) < 12:
            recommendations.append("Use at least 12 characters")
        
        if not any(c.isupper() for c in password):
            recommendations.append("Add uppercase letters")
        
        if not any(c.islower() for c in password):
            recommendations.append("Add lowercase letters")
        
        if not any(c.isdigit() for c in password):
            recommendations.append("Add numbers")
        
        if not any(c in string.punctuation for c in password):
            recommendations.append("Add special characters")
        
        return recommendations

async def setup(bot):
    await bot.add_cog(PasswordChecker(bot))
