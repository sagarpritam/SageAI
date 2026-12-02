# ================================
# SageAI 2.0 — All-in-One Dockerfile
# Single container with backend only (use docker-compose for full stack)
# ================================

FROM python:3.13-slim

WORKDIR /app

# Install system deps
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ ./app/
COPY sagestrike/ ./sagestrike/
COPY sageai_cli/ ./sageai_cli/
COPY scripts/ ./scripts/
COPY gunicorn.conf.py .
COPY alembic.ini .
COPY alembic/ ./alembic/
COPY docker-entrypoint.sh .
RUN chmod +x docker-entrypoint.sh

# Create non-root user
RUN addgroup --system sageai && adduser --system --group sageai
USER sageai

EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD curl -f http://localhost:${PORT:-8000}/health || exit 1

ENTRYPOINT ["./docker-entrypoint.sh"]
CMD ["gunicorn", "app.main:app", "-c", "gunicorn.conf.py"]
