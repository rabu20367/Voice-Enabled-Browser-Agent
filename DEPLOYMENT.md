# Deployment Guide

## 🚀 Production Deployment

This guide covers deploying the Voice-Enabled Browser Agent to production environments.

## 📋 Prerequisites

### System Requirements
- Python 3.8 or higher
- 2GB RAM minimum (4GB recommended)
- 1GB disk space
- Network access for API calls

### API Keys Required
- Deepgram API Key
- Browserbase API Key
- OpenAI API Key

## 🔧 Environment Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd Voice-Enabled-Browser-Agent
```

### 2. Install Dependencies
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Copy configuration template
cp config.env.example .env

# Edit configuration
nano .env
```

### 4. Environment Variables
```env
# API Keys
DEEPGRAM_API_KEY=your_deepgram_api_key
BROWSERBASE_API_KEY=your_browserbase_api_key
BROWSERBASE_PROJECT_ID=your_browserbase_project_id
OPENAI_API_KEY=your_openai_api_key

# Application Settings
DEBUG=false
LOG_LEVEL=info
HOST=0.0.0.0
PORT=8000
```

## 🐳 Docker Deployment

### 1. Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "main.py"]
```

### 2. Build and Run
```bash
# Build image
docker build -t voice-browser-agent .

# Run container
docker run -d \
  --name voice-agent \
  -p 8000:8000 \
  --env-file .env \
  voice-browser-agent
```

## ☁️ Cloud Deployment

### AWS Deployment
```bash
# Install AWS CLI
pip install awscli

# Configure AWS
aws configure

# Deploy to EC2
# 1. Launch EC2 instance
# 2. Install Docker
# 3. Deploy application
```

### Google Cloud Platform
```bash
# Install gcloud CLI
curl https://sdk.cloud.google.com | bash

# Deploy to App Engine
gcloud app deploy
```

### Azure Deployment
```bash
# Install Azure CLI
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash

# Deploy to Azure
az webapp up --name voice-browser-agent
```

## 🔒 Security Configuration

### 1. HTTPS Setup
```bash
# Install SSL certificate
sudo certbot --nginx -d yourdomain.com

# Update configuration
HOST=0.0.0.0
PORT=443
```

### 2. Firewall Configuration
```bash
# Allow only necessary ports
sudo ufw allow 22    # SSH
sudo ufw allow 80    # HTTP
sudo ufw allow 443   # HTTPS
sudo ufw enable
```

### 3. Environment Security
```bash
# Set proper permissions
chmod 600 .env
chown app:app .env

# Disable debug mode
DEBUG=false
LOG_LEVEL=warning
```

## 📊 Monitoring Setup

### 1. Log Monitoring
```bash
# Install log monitoring
pip install supervisor

# Configure supervisor
sudo nano /etc/supervisor/conf.d/voice-agent.conf
```

### 2. Performance Monitoring
```bash
# Install monitoring tools
pip install psutil

# Monitor resources
htop
```

### 3. Health Checks
```bash
# Create health check script
curl http://localhost:8000/health
```

## 🔄 Process Management

### 1. Systemd Service
```bash
# Create service file
sudo nano /etc/systemd/system/voice-agent.service
```

```ini
[Unit]
Description=Voice Browser Agent
After=network.target

[Service]
Type=simple
User=app
WorkingDirectory=/path/to/voice-agent
Environment=PATH=/path/to/voice-agent/venv/bin
ExecStart=/path/to/voice-agent/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 2. Start Service
```bash
# Enable and start service
sudo systemctl enable voice-agent
sudo systemctl start voice-agent

# Check status
sudo systemctl status voice-agent
```

## 📈 Scaling

### 1. Load Balancing
```nginx
# Nginx configuration
upstream voice_agent {
    server 127.0.0.1:8000;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
}

server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        proxy_pass http://voice_agent;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 2. Horizontal Scaling
```bash
# Run multiple instances
python main.py --port 8000 &
python main.py --port 8001 &
python main.py --port 8002 &
```

## 🔍 Troubleshooting

### 1. Common Issues
```bash
# Check logs
tail -f logs/voice_agent.log

# Check process
ps aux | grep python

# Check ports
netstat -tlnp | grep 8000
```

### 2. Performance Issues
```bash
# Monitor resources
htop
iostat
netstat -i

# Check API limits
curl -H "Authorization: Bearer $DEEPGRAM_API_KEY" \
  https://api.deepgram.com/v1/projects
```

### 3. Debug Mode
```bash
# Enable debug logging
DEBUG=true
LOG_LEVEL=debug

# Run with debug
python main.py --debug
```

## 📋 Maintenance

### 1. Regular Updates
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Update application
git pull origin main
```

### 2. Backup
```bash
# Backup sessions
tar -czf sessions_backup.tar.gz sessions/

# Backup configuration
cp .env .env.backup
```

### 3. Monitoring
```bash
# Check service status
sudo systemctl status voice-agent

# Check logs
sudo journalctl -u voice-agent -f
```

## 🎯 Production Checklist

- [ ] Environment variables configured
- [ ] API keys set and tested
- [ ] HTTPS enabled
- [ ] Firewall configured
- [ ] Monitoring setup
- [ ] Process management configured
- [ ] Backup strategy implemented
- [ ] Log rotation configured
- [ ] Performance monitoring active
- [ ] Security measures in place

## 📞 Support

For deployment issues, contact:
- **Author**: Hasibur Rashid
- **Email**: atm.hasibur.rashid20367@gmail.com

---

**Ready for Production Deployment!** 🚀
