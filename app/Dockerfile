# The public demo's image (workflow/docs/demo.md): the UI built
# with tsc, then the Python server with the demo seed. Never app/data/
# (.dockerignore). Demo settings and secrets come from fly.toml and
# `fly secrets`, not from this file.

# 1. UI: TypeScript -> screen/ui/dist/
FROM node:22-slim AS ui
WORKDIR /ui
COPY screen/ui/package.json screen/ui/package-lock.json ./
RUN npm ci
COPY screen/ui/tsconfig.json ./
COPY screen/ui/src ./src
RUN npx tsc

# 2. Server: the roles it runs, not tools/
FROM python:3.14-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py ./
COPY center ./center
COPY desk ./desk
COPY faculties ./faculties
COPY doors ./doors
COPY screen/__init__.py ./screen/
COPY screen/demo ./screen/demo
COPY demo_seed ./demo_seed
COPY screen/ui/index.html ./screen/ui/
COPY screen/ui/css ./screen/ui/css
COPY screen/ui/settings ./screen/ui/settings
COPY screen/ui/demo ./screen/ui/demo
COPY --from=ui /ui/dist ./screen/ui/dist

# The server only reads /app; sandboxes are written under /tmp.
RUN useradd --create-home demo
USER demo

EXPOSE 8080
CMD ["python", "-m", "server"]
