FROM python:3-slim-trixie

# Compose supplies LISTEN_ADDR and the manager, store, and cluster-log URLs.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install the broker's runtime dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code only; the broker should fetch secrets at runtime.
COPY app/ ./app/

# Run as an unprivileged user.
RUN groupadd --system app \
    && useradd --system --gid app --home-dir /nonexistent app \
    && chown -R app:app /app

# Matches the port exposed by the Compose service.
EXPOSE 8081

# Compose passes either "serve" or "initialize".
ENTRYPOINT ["python", "-m", "app"]
CMD ["serve"]

USER app
