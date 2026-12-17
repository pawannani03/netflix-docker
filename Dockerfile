
FROM python:3.12-slim

WORKDIR /app

# Copy requirements
COPY req.txt .

# Install dependencies
RUN pip install --no-cache-dir -r req.txt

# Copy application code
COPY app.py .

# Copy frontend
COPY templates/ ./templates/
COPY static/ ./static/

# Create non-root user
RUN useradd --create-home appuser && \
    chown -R appuser:appuser /app

USER appuser

# Application port
EXPOSE 5000

# Start Flask using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
