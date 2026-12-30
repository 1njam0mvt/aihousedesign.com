# AI House Design — Flask app (aihousesdesign.com)
# ---------------------------------------------------------------------------
# ADDITIONAL deploy path (Render). The live site still runs on Vercel
# (see house-design-hub/vercel.json); this image does not replace it.
#
# Build context is the app directory, house-design-hub/ — the Dockerfile
# lives next to app.py, so COPY paths stay short:
#   docker build -t ai-house-design house-design-hub/
#
# Startup facts (verified against house-design-hub/ on main, 2026-12-30):
# - README.md production command: gunicorn -w 2 -b 0.0.0.0:8000 app:app
# - app.py: `app = Flask(__name__)` and
#   `app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))`
# - Health endpoint: GET /healthz -> "ok" (app.py)
# - No Python version is pinned anywhere in the repo (.python-version /
#   runtime.txt do not exist), so python:3.12-slim is used.

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=8000

WORKDIR /app

# Dependencies first: this layer is cached until requirements.txt changes.
# (flask, gunicorn, psycopg[binary], requests, pillow, ezdwg, ezdxf,
#  pypdfium2 — see requirements.txt. No system packages are needed:
#  the wheels bundle their own binaries.)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Then the app code: app.py, core/, templates/, static/, i18n files, ...
COPY . .

# Run as a non-root user; gunicorn binds an unprivileged port (8000).
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000

# Uses the app's real health endpoint. No curl in the slim image, so the
# check uses Python's stdlib urllib instead. $PORT expands in the shell
# form of HEALTHCHECK CMD.
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -c "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:%s/healthz' % os.environ.get('PORT', '8000'), timeout=4)"

# Production command from house-design-hub/README.md, honouring the PORT
# Render injects at runtime (Render sets PORT itself; 8000 is the fallback
# when it is unset, e.g. local `docker run`). Shell form so $PORT expands.
CMD ["sh", "-c", "exec gunicorn -w 2 -b 0.0.0.0:${PORT:-8000} app:app"]
