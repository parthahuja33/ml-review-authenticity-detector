# Deployment Guide

This guide covers various deployment options for the Fake Review Detection API.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Local Deployment](#local-deployment)
- [Docker Deployment](#docker-deployment)
- [Heroku Deployment](#heroku-deployment)
- [AWS Deployment](#aws-deployment)
- [Production Checklist](#production-checklist)
- [Monitoring & Maintenance](#monitoring--maintenance)

---

## Prerequisites

### System Requirements

- **CPU:** 2+ cores recommended
- **RAM:** 2GB minimum, 4GB recommended
- **Storage:** 1GB minimum (for application and model files)
- **OS:** Linux (Ubuntu 20.04+), macOS, Windows 10+

### Software Requirements

- Python 3.10, 3.11, or 3.12
- pip (Python package manager)
- Git
- Virtual environment tool
- Docker (optional, for containerized deployment)

---

## Local Deployment

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection.git
cd Sentimental-Analysis-Fake-Review-Detection
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# For Python 3.14 (if needed)
pip install --only-binary :all: -r requirements.txt
```

### 4. Download NLTK Data

```bash
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
```

### 5. Configure Environment

```bash
# Copy example environment file
cp env.example .env

# Edit .env file
# - Set SECRET_KEY (generate with: openssl rand -hex 32)
# - Set ADMIN_USERNAME and ADMIN_PASSWORD
# - Set DEBUG=False for production
```

### 6. Train ML Model

```bash
python scripts/train_model.py
```

This will:
- Load the training dataset
- Train multiple models
- Select the best model
- Save to `model/` directory

### 7. Start the Application

```bash
# Development mode (with auto-reload)
python start.py

# Or using uvicorn directly
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Production mode (using gunicorn)
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### 8. Verify Installation

```bash
# Check health endpoint
curl http://localhost:8000/health

# Expected response
{"status":"healthy","version":"2.0.0"}

# Access API documentation
# Open browser: http://localhost:8000/docs
```

---

## Docker Deployment

### Single Container

```bash
# Build image
docker build -t fake-review-api:latest .

# Run container
docker run -d \
  --name fake-review-api \
  -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  -e ADMIN_USERNAME=admin \
  -e ADMIN_PASSWORD=secure-password \
  -e DEBUG=False \
  -v $(pwd)/sqlLite.db:/app/sqlLite.db \
  -v $(pwd)/model:/app/model \
  fake-review-api:latest

# View logs
docker logs -f fake-review-api

# Stop container
docker stop fake-review-api

# Remove container
docker rm fake-review-api
```

### Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild images
docker-compose build --no-cache

# Scale application
docker-compose up -d --scale api=3
```

### Docker Environment Variables

Create a `.env` file:

```bash
SECRET_KEY=your-generated-secret-key
ADMIN_USERNAME=admin
ADMIN_PASSWORD=secure-admin-password
DEBUG=False
DATABASE_URL=sqlite:///./sqlLite.db
```

---

## Heroku Deployment

### 1. Prerequisites

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login to Heroku
heroku login
```

### 2. Create Heroku App

```bash
# Create app
heroku create your-app-name

# Or use automatic name
heroku create
```

### 3. Configure Environment Variables

```bash
# Set environment variables
heroku config:set SECRET_KEY=$(openssl rand -hex 32)
heroku config:set ADMIN_USERNAME=admin
heroku config:set ADMIN_PASSWORD=secure-password
heroku config:set DEBUG=False

# View configuration
heroku config
```

### 4. Prepare Application

Ensure you have these files:
- `Procfile` (already included)
- `requirements.txt` (already included)

```bash
# Procfile content
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### 5. Deploy

```bash
# Add files to git (if not already)
git add .
git commit -m "Prepare for Heroku deployment"

# Deploy to Heroku
git push heroku main

# Or if using different branch
git push heroku develop:main
```

### 6. Train Model on Heroku

```bash
# Run one-off dyno to train model
heroku run python scripts/train_model.py

# Or include in build process by adding to Procfile
release: python scripts/train_model.py
```

### 7. View Logs

```bash
# Tail logs
heroku logs --tail

# Get recent logs
heroku logs --tail --num 200
```

### 8. Scale Dynos

```bash
# Scale web dynos
heroku ps:scale web=2

# Check dyno status
heroku ps
```

### 9. Open Application

```bash
heroku open
```

---

## AWS Deployment

### Option 1: AWS Elastic Beanstalk

#### 1. Install EB CLI

```bash
pip install awsebcli
```

#### 2. Initialize EB Application

```bash
eb init -p python-3.11 fake-review-api --region us-east-1
```

#### 3. Create Environment

```bash
eb create production-env
```

#### 4. Configure Environment Variables

```bash
eb setenv SECRET_KEY=your-secret-key ADMIN_USERNAME=admin ADMIN_PASSWORD=secure-password DEBUG=False
```

#### 5. Deploy

```bash
eb deploy
```

#### 6. Open Application

```bash
eb open
```

### Option 2: AWS EC2

#### 1. Launch EC2 Instance

- AMI: Ubuntu 22.04 LTS
- Instance Type: t3.medium (or larger)
- Storage: 20GB EBS
- Security Group: Allow ports 22 (SSH), 80 (HTTP), 443 (HTTPS)

#### 2. Connect to Instance

```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

#### 3. Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and tools
sudo apt install -y python3.11 python3.11-venv python3-pip nginx

# Install supervisor for process management
sudo apt install -y supervisor
```

#### 4. Deploy Application

```bash
# Clone repository
git clone https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection.git
cd Sentimental-Analysis-Fake-Review-Detection

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"

# Configure environment
cp env.example .env
nano .env  # Edit configuration

# Train model
python scripts/train_model.py
```

#### 5. Configure Supervisor

Create `/etc/supervisor/conf.d/fake-review-api.conf`:

```ini
[program:fake-review-api]
directory=/home/ubuntu/Sentimental-Analysis-Fake-Review-Detection
command=/home/ubuntu/Sentimental-Analysis-Fake-Review-Detection/venv/bin/gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 127.0.0.1:8000
user=ubuntu
autostart=true
autorestart=true
stderr_logfile=/var/log/fake-review-api.err.log
stdout_logfile=/var/log/fake-review-api.out.log
```

```bash
# Update supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start fake-review-api
```

#### 6. Configure Nginx

Create `/etc/nginx/sites-available/fake-review-api`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/fake-review-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 7. Setup SSL (Let's Encrypt)

```bash
# Install certbot
sudo apt install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal is configured automatically
```

### Option 3: AWS ECS (Fargate)

#### 1. Build and Push Docker Image

```bash
# Authenticate to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin your-account-id.dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t fake-review-api:latest .

# Tag image
docker tag fake-review-api:latest your-account-id.dkr.ecr.us-east-1.amazonaws.com/fake-review-api:latest

# Push to ECR
docker push your-account-id.dkr.ecr.us-east-1.amazonaws.com/fake-review-api:latest
```

#### 2. Create ECS Task Definition

Create `task-definition.json`:

```json
{
  "family": "fake-review-api",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "fake-review-api",
      "image": "your-account-id.dkr.ecr.us-east-1.amazonaws.com/fake-review-api:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "SECRET_KEY",
          "value": "your-secret-key"
        },
        {
          "name": "DEBUG",
          "value": "False"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/fake-review-api",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

#### 3. Deploy to ECS

```bash
# Register task definition
aws ecs register-task-definition --cli-input-json file://task-definition.json

# Create ECS service with load balancer
aws ecs create-service \
  --cluster your-cluster \
  --service-name fake-review-api \
  --task-definition fake-review-api \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
  --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:...,containerName=fake-review-api,containerPort=8000"
```

---

## Production Checklist

### Security

- [ ] Set strong `SECRET_KEY` (use `openssl rand -hex 32`)
- [ ] Change default admin credentials
- [ ] Set `DEBUG=False`
- [ ] Use HTTPS only
- [ ] Configure CORS properly (restrict origins)
- [ ] Enable rate limiting
- [ ] Setup firewall rules
- [ ] Regular security updates
- [ ] Use environment variables for secrets
- [ ] Enable security headers

### Performance

- [ ] Use production ASGI server (gunicorn + uvicorn workers)
- [ ] Configure appropriate number of workers (2-4 × CPU cores)
- [ ] Enable HTTP/2 if possible
- [ ] Setup CDN for static files
- [ ] Configure database connection pooling
- [ ] Enable response compression
- [ ] Setup caching (Redis)
- [ ] Optimize model loading

### Reliability

- [ ] Setup health checks
- [ ] Configure logging
- [ ] Setup error tracking (Sentry)
- [ ] Enable automatic restarts
- [ ] Configure backups (database, model files)
- [ ] Setup monitoring and alerting
- [ ] Document disaster recovery plan
- [ ] Test failover procedures

### Database

- [ ] Migrate to PostgreSQL for production
- [ ] Setup regular backups
- [ ] Configure backup retention policy
- [ ] Test restore procedures
- [ ] Setup replication (primary-replica)
- [ ] Monitor database performance
- [ ] Implement connection pooling

### Monitoring

- [ ] Setup application monitoring (Datadog, New Relic)
- [ ] Configure log aggregation (ELK, CloudWatch)
- [ ] Setup uptime monitoring
- [ ] Configure alerting (email, Slack, PagerDuty)
- [ ] Track key metrics (response time, error rate)
- [ ] Monitor ML model performance
- [ ] Setup dashboards

---

## Monitoring & Maintenance

### Health Checks

```bash
# Check application health
curl https://your-domain.com/health

# Expected response
{"status":"healthy","version":"2.0.0"}
```

### Logs

```bash
# View application logs (supervisor)
sudo tail -f /var/log/fake-review-api.out.log

# View error logs
sudo tail -f /var/log/fake-review-api.err.log

# View nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Backup Database

```bash
# Backup SQLite database
cp sqlLite.db sqlLite.db.backup_$(date +%Y%m%d_%H%M%S)

# For PostgreSQL
pg_dump -U username dbname > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Update Application

```bash
# Pull latest changes
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Update dependencies
pip install -r requirements.txt --upgrade

# Restart application (supervisor)
sudo supervisorctl restart fake-review-api

# Or Docker
docker-compose down && docker-compose up -d --build
```

### Monitor Performance

```bash
# Check CPU/Memory usage
htop

# Check disk usage
df -h

# Check application processes
ps aux | grep uvicorn

# Check network connections
netstat -tulpn | grep 8000
```

---

## Troubleshooting

### Application Won't Start

```bash
# Check logs
sudo supervisorctl tail fake-review-api stderr

# Common issues:
# 1. Port already in use
sudo lsof -i :8000

# 2. Missing dependencies
pip install -r requirements.txt

# 3. Model not found
python scripts/train_model.py
```

### High Memory Usage

```bash
# Reduce number of workers
# Edit supervisor config: --workers 2

# Monitor memory
watch -n 1 free -m
```

### Database Locked

```bash
# Check if another process is using the database
lsof | grep sqlLite.db

# Consider migrating to PostgreSQL
```

---

## Support

For deployment issues:
- Check logs first
- Review [troubleshooting guide](TROUBLESHOOTING.md)
- Open GitHub issue
- Contact maintainers

---

**Next Steps:**
- Setup monitoring
- Configure backups
- Implement CI/CD
- Load testing

