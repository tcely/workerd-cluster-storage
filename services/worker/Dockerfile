FROM node:22-slim

WORKDIR /app

# Install lockfile-pinned dependencies, including workerd.
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

# Copy the workerd configuration and compiled Worker code.
COPY worker.capnp ./
COPY .wrangler/dist/ ./.wrangler/dist/

# Translate Compose's ["serve"] command into "workerd serve worker.capnp".
RUN printf '%s\n' \
    '#!/bin/sh' \
    'set -eu' \
    'case "${1:-}" in' \
    '  serve) shift; exec /app/node_modules/.bin/workerd serve /app/worker.capnp "$@";;' \
    '  *) echo "Unsupported worker command: ${1:-<empty>}" >&2; exit 2;;' \
    'esac' \
    > /app/docker-entrypoint.sh \
    && chmod 755 /app/docker-entrypoint.sh \
    && groupadd --system worker \
    && useradd --system --gid worker --home-dir /nonexistent worker \
    && chown -R worker:worker /app

# Must match the address and port configured in worker.capnp.
EXPOSE 8787

# Compose passes ["serve"]; the entrypoint supplies the config filename.
ENTRYPOINT ["/app/docker-entrypoint.sh"]
CMD ["serve"]

USER worker
