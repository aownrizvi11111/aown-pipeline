FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_VERSION=0.1.0

WORKDIR /app

# Install dependencies first
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole app folder (includes app.py, templates, static)
COPY app/ /app/

EXPOSE 5000
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]
