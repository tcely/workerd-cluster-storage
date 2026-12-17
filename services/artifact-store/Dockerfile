FROM python:3-slim-trixie

# DATA_DIR is also supplied by Compose; this is the default.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/data

WORKDIR /app

# Install the store's runtime dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code only; credentials must be obtained at runtime.
COPY app/ ./app/

# Prepare the Compose-mounted asset directory for the non-root service user.
RUN mkdir -p "${DATA_DIR}" \
    && groupadd --system app \
    && useradd --system --gid app --home-dir /nonexistent app \
    && chown -R app:app /app "${DATA_DIR}"

# Matches the port exposed by the Compose service.
EXPOSE 9000

# Compose passes either "serve" or "initialize".
ENTRYPOINT ["python", "-m", "app"]
CMD ["serve"]

USER app
