FROM python:3-slim-trixie

# The manager stores its persistent state in the Compose-mounted directory.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/var/lib/secret-manager

WORKDIR /app

# Install the manager's runtime dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code only; do not bake secrets into the image.
COPY app/ ./app/

# Create the data directory and run the service as an unprivileged user.
RUN mkdir -p "${DATA_DIR}" \
    && groupadd --system app \
    && useradd --system --gid app --home-dir /nonexistent app \
    && chown -R app:app /app "${DATA_DIR}"

# Matches the port exposed by the Compose service.
EXPOSE 8080

# Compose passes either "serve" or "initialize" as the command argument.
ENTRYPOINT ["python", "-m", "app"]
CMD ["serve"]

USER app
