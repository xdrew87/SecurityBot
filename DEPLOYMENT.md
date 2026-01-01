# SecurityBot Setup & Deployment Guide

## Quick Start

### 1. Create Discord Bot Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application"
3. Go to "Bot" section and click "Add Bot"
4. Copy your bot token to `.env` file
5. Enable these Intents:
   - Message Content Intent
   - Server Members Intent

### 2. Invite Bot to Server

1. Go to OAuth2 → URL Generator
2. Select scopes: `bot`
3. Select permissions:
   - Send Messages
   - Embed Links
   - Read Message History
   - Connect (if using voice)
4. Copy generated URL and open in browser

### 3. Install & Run

```bash
# Clone repository
git clone https://github.com/xdrew87/SecurityBot.git
cd SecurityBot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your Discord token

# Run bot
python bot.py
```

## Features & Commands

All commands use `.` prefix (e.g., `.iplookup 8.8.8.8`)

### IP Lookup
```
.iplookup <ip_address>
.ip <ip_address>
```
- Returns: Country, city, ISP, organization, coordinates, timezone
- Example: `.iplookup 1.1.1.1`

### SSL Certificate Check
```
.sslcheck <domain>
.ssl <domain>
```
- Returns: Issuer, validity dates, serial number, key algorithm
- Example: `.sslcheck google.com`

### Password Strength Analysis
```
.passwordcheck <password>
.passcheck <password>
.pwcheck <password>
```
- Returns: Strength level, entropy, character types, recommendations
- Example: `.passwordcheck MyP@ssw0rd!`

### Port Scanner
```
.portscan <target> [start_port] [end_port]
.scan <target> [start_port] [end_port]
```
- **Requires: Administrator permission**
- Scans for open ports
- Default: ports 1-1024
- Max range: 1000 ports
- Example: `.portscan example.com 1 100`

### URL Analyzer
```
.urlanalyze <url>
.url <url>
.urlcheck <url>
```
- Returns: Domain, protocol, SSL status, suspicious patterns
- Checks for phishing and malware indicators
- Example: `.urlanalyze https://example.com`

### DNS Lookup
```
.dnslookup <domain>
.dns <domain>
```
- Returns: A, AAAA, MX, NS, TXT, CNAME records
- Example: `.dnslookup example.com`

### Help
```
.help [command_name]
```
- Shows all commands or specific command help

## Configuration

Edit `config.py` to customize:

```python
DISCORD_TOKEN = "your_token"          # Discord bot token
VIRUSTOTAL_API_KEY = "your_vt_key"    # VirusTotal API key (optional)
COMMAND_PREFIX = "."                  # Command prefix
PORT_SCAN_TIMEOUT = 30                # Timeout in seconds
PORT_SCAN_MAX_PORTS = 1000            # Maximum ports per scan
```

## Environment Variables (.env)

```
DISCORD_TOKEN=your_bot_token_here
VIRUSTOTAL_API_KEY=your_vt_key_here
ABUSEIPDB_API_KEY=your_abuseipdb_key
```

## Deployment

### Heroku
```bash
heroku create your-bot-name
heroku config:set DISCORD_TOKEN=your_token
git push heroku main
heroku logs --tail
```

### Docker
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["python", "bot.py"]
```

```bash
docker build -t securitybot .
docker run -e DISCORD_TOKEN=your_token securitybot
```

### VPS/Dedicated Server
```bash
# Install Python 3.9+
sudo apt update
sudo apt install python3.9 python3-pip

# Clone and setup
git clone https://github.com/yxdrew87/SecurityBot.git
cd SecurityBot
pip install -r requirements.txt

# Run in background with nohup
nohup python3 bot.py > bot.log 2>&1 &

# Or use systemd service
sudo nano /etc/systemd/system/securitybot.service
```

## Troubleshooting

### Bot won't start
- Check Discord token is correct in `.env`
- Ensure all dependencies installed: `pip install -r requirements.txt`
- Check logs: `tail logs/bot.log`

### Commands not working
- Verify bot has permission in channel
- Check bot role is above user roles
- Ensure message content intent is enabled

### Port scan errors
- Verify bot has required permissions
- Check target is reachable
- Ensure you have authorization to scan target

### SSL/DNS lookup fails
- Check internet connectivity
- Verify domain name is correct
- Check firewall rules

## Security Considerations

⚠️ **Important:**
- Never share your Discord token publicly
- Only scan systems you own or have authorization for
- Unauthorized network scanning is illegal
- Use responsibly and ethically
- Check local laws regarding OSINT activities

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

MIT License - see LICENSE file for details

## Support

For issues and feature requests, please open an issue on GitHub.

## Disclaimer

This tool is provided for authorized security testing and educational purposes only. Unauthorized access to computer systems is illegal. Users are responsible for complying with all applicable laws and regulations.
