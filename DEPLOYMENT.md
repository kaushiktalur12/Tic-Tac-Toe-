# Deployment & Configuration Guide

## Development Server

The Flask development server is included by default in `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### Configuration Options

Edit `app.py` to customize:

```python
app.run(
    debug=True,           # Enable/disable debug mode
    host='0.0.0.0',       # Listen on all interfaces (0.0.0.0) or specific IP
    port=5000,            # Change port if needed
    threaded=True         # Enable threading
)
```

## Production Deployment

For production, use a WSGI server like Gunicorn:

### 1. Install Gunicorn
```bash
pip install gunicorn
```

### 2. Run with Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Options:
- `-w 4`: Use 4 worker processes
- `-b 0.0.0.0:5000`: Bind to all interfaces on port 5000
- `app:app`: The Flask app instance

### 3. With Nginx (Reverse Proxy)

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:
```bash
docker build -t tictactoe-ai .
docker run -p 5000:5000 tictactoe-ai
```

## Environment Variables

Create `.env` file for configuration:

```env
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
HOST=0.0.0.0
```

Use in app:
```python
import os
from dotenv import load_dotenv

load_dotenv()

PORT = os.getenv('PORT', 5000)
HOST = os.getenv('HOST', '0.0.0.0')
DEBUG = os.getenv('FLASK_DEBUG', True)

app.run(debug=DEBUG, host=HOST, port=PORT)
```

## Performance Optimization

### 1. Caching (Redis)
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/game/<game_id>')
@cache.cached(timeout=300)
def get_game_state(game_id):
    # Cached response
```

### 2. Async Operations
```python
from flask_celery import Celery

celery = Celery(app)

@celery.task
def calculate_ai_move(game_state):
    # Long-running AI calculation
```

### 3. Database (SQLAlchemy)
```python
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

class GameSession(db.Model):
    id = db.Column(db.String, primary_key=True)
    board = db.Column(db.String)
    timestamp = db.Column(db.DateTime)
```

## API Rate Limiting

```bash
pip install Flask-Limiter
```

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/move/<game_id>', methods=['POST'])
@limiter.limit("10/minute")
def make_move(game_id):
    # Limited to 10 moves per minute per IP
```

## Monitoring & Logging

```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    handler = RotatingFileHandler('logs/app.log', maxBytes=10000, backupCount=10)
    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)

@app.after_request
def log_request(response):
    app.logger.info(f"{request.remote_addr} {request.method} {request.path} {response.status_code}")
    return response
```

## Security Considerations

### 1. CORS Protection
```python
from flask_cors import CORS

CORS(app, resources={r"/api/*": {"origins": ["yourdomain.com"]}})
```

### 2. Input Validation
```python
from flask import request, abort

@app.route('/api/move/<game_id>', methods=['POST'])
def make_move(game_id):
    if not isinstance(request.json.get('position'), int):
        abort(400)
    if not 0 <= request.json['position'] <= 8:
        abort(400)
```

### 3. Rate Limiting
Already covered above - prevents brute force attacks

### 4. HTTPS
Deploy with SSL certificates (Let's Encrypt):
```bash
pip install certbot
certbot certonly --standalone -d yourdomain.com
```

## Load Testing

Test with Apache Bench:
```bash
ab -n 1000 -c 10 http://localhost:5000/
```

Or with wrk:
```bash
wrk -t12 -c400 -d30s http://localhost:5000/
```

## Health Checks

Add endpoint for load balancers:
```python
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200
```

## Database Schema (if using SQLAlchemy)

```python
class GameSession(db.Model):
    __tablename__ = 'game_sessions'
    
    id = db.Column(db.String(50), primary_key=True)
    board = db.Column(db.JSON)
    ai_first = db.Column(db.Boolean)
    winner = db.Column(db.String(10))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - run: pip install -r requirements.txt
      - run: python -m pytest test_tictactoe.py
```

## Troubleshooting Deployment

### Issue: Port Already in Use
```bash
# Find process using port
lsof -i :5000
# Kill it
kill -9 <PID>
```

### Issue: Module Not Found
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Slow Response
- Check AI search depth
- Add caching layer
- Use async operations
- Scale with multiple workers

## Scaling Considerations

1. **Horizontal Scaling**
   - Use load balancer (nginx, HAProxy)
   - Multiple app instances
   - Shared session storage (Redis)

2. **Vertical Scaling**
   - Increase worker processes
   - Increase server resources
   - Optimize AI algorithm

3. **Database Scaling**
   - Use read replicas
   - Implement connection pooling
   - Archive old games

## Monitoring Metrics

Track these metrics:
- Response time
- Error rate
- AI move calculation time
- Active games
- Cache hit rate
- Worker utilization

See `app.py` for current configuration and `requirements.txt` for dependencies.
