# Use Python 3.14 slim
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# ---------------------------
# Install system dependencies for mysqlclient & build tools
# ---------------------------
# Switch Debian mirrors to HTTPS to avoid HTTP blocks in some networks (Debian now uses deb822 sources)
RUN (test -f /etc/apt/sources.list.d/debian.sources && sed -i -e 's|http://|https://|g' /etc/apt/sources.list.d/debian.sources || true) \
    && (test -f /etc/apt/sources.list && sed -i -e 's|http://deb.debian.org|https://deb.debian.org|g' /etc/apt/sources.list || true) \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       default-libmysqlclient-dev \
       pkg-config \
       curl \
       libssl-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# ---------------------------
# Install uv package manager
# ---------------------------
RUN pip install uv
ENV PATH="/root/.local/bin:${PATH}"

# ---------------------------
# Copy project files (code only, .venv is not copied/mounted in dev)
# ---------------------------
COPY . .

# ---------------------------
# Install Python dependencies
# ---------------------------
RUN uv sync --no-cache --refresh

# ---------------------------
# Create empty folders for container static files and venv
# Prevent overwriting local .venv & static files when mounted
# ---------------------------
RUN mkdir -p /app/.venv /app/staticfiles

# ---------------------------
# Expose Django dev port
# ---------------------------
EXPOSE 8000

# ---------------------------
# Environment variables for development
# ---------------------------
ENV DJANGO_ENV=development
ENV ENV_FILE=.env.local

# ---------------------------
# Command for local development with live reload
# ---------------------------
CMD ["uv", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"]