# URL Shortener 🔗

A simple Django-based URL shortener application.

## Features
- Shorten long URLs
- Redirect to original URLs
- Simple UI

## Tech Stack
- Python 3
- Django
- SQLite (default)

## How to Run Locally
```bash
# Clone the repo
git clone https://github.com/kirthikaaMK/714022202027.git

cd 714022202027

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # on Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver
