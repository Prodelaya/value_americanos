# Dockerfile - Production Build
#
# Build:
#   docker build -t value-betting .
#
# Run:
#   docker run --env-file .env value-betting
#
# TODO: Implementar en Fase 8.1

FROM python:3.11-slim

# Install system dependencies for Playwright
RUN apt-get update && apt-get install -y \
    libnss3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY pyproject.toml .
RUN pip install --no-cache-dir .

# Install Playwright browsers
RUN playwright install chromium

# Copy application code
COPY src/ src/
COPY scripts/ scripts/

# Run the application
CMD ["python", "-m", "src.main"]
