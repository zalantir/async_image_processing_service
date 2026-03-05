# Image Blur Processing Service

Distributed image processing service built with Flask, Celery, and Redis.
Small project to test asynchronous task queues and background workers.

## Features

- **Asynchronous Image Processing**
- **Email Notifications**
- **Weekly Newsletter**

## Tech Stack

- **Backend**: Flask 2.3+
- **Task Queue**: Celery 5.3+ with Celery Beat for scheduling
- **Message Broker**: Redis 7+
- **Image Processing**: Pillow 10+
- **Monitoring**: Flower 2.0+

## Project Structure

```
├── app.py                    # Flask application and REST API
├── tasks.py                  # Celery tasks and Beat schedules
├── config.py                 # Configuration management
├── image.py                  # Image processing logic
├── mail.py                   # Email sending utilities
├── requirements.txt          # Python dependencies
├── docker-compose.yml        # Multi-container orchestration
├── Dockerfile                # Container image definition
├── .env.example              # Environment variables template
└── README.md                 # This file
```

## Quick Start (using docker compose)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/image-blur-service.git
   cd image-blur-service
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   nano .env
   ```

3. **Start all services**
   ```bash
   docker compose up -d
   ```

4. **Check status**
   ```bash
   docker compose ps
   ```

Services available at:
- Flask API: http://localhost:5000
- Flower Dashboard: http://localhost:5555

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```env
# Gmail SMTP Configuration
SMTP_USER=your-email@gmail.com
SMTP_HOST=smtp.gmail.com
SMTP_PASSWORD=your-app-specific-password
SMTP_PORT=587

# Redis Connection
REDIS_URL=redis://localhost:6379/0

# Celery Configuration
CELERY_BROKER=redis://localhost:6379/0
CELERY_BACKEND=redis://localhost:6379/0
```

### Scheduled Tasks

Weekly newsletter is scheduled for Monday 09:00 AM (configurable in `tasks.py`):

```python
"weekly_task": {
    "task": "tasks.weekly_task",
    "schedule": crontab(minute=0, hour=9, day_of_week="monday"),
}
```

## API Documentation

### 1. Submit Images for Processing

**Request:**
```bash
curl -X POST http://localhost:5000/blur \
  -F "order_id=ORD-001" \
  -F "receiver=user@example.com" \
  -F "images=@photo1.jpg" \
  -F "images=@photo2.jpg"
```

**Response:**
```json
{
  "group_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### 2. Check Processing Status

**Request:**
```bash
curl http://localhost:5000/status/550e8400-e29b-41d4-a716-446655440000
```

**Response (In Progress):**
```json
{
  "status": "in progress",
  "done": 2,
  "total": 5
}
```

**Response (Completed):**
```json
{
  "files": ["blur_image1.jpg", "blur_image2.png"], 
  "status": "done" 
}
```

### 3. Subscribe to Newsletter

**Request:**
```bash
curl -X POST http://localhost:5000/subscribe \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com"}'
```

**Response:**
```json
{
  "email": "user@example.com",
  "subscribed": true
}
```



### 4. Unsubscribe from Newsletter

**Request:**
```bash
curl -X POST http://localhost:5000/unsubscribe \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com"}'
```

**Response:**
```json
{
  "email": "user@example.com",
  "unsubscribed": true
}
```


## Monitoring

### Flower Dashboard
Flower provides a web interface for monitoring Celery workers,
tasks, queues, and execution history.

Access task monitoring at http://localhost:5555
