# Use a lightweight Python base image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install uv for faster package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Copy project files
COPY pyproject.toml uv.lock ./
COPY src ./src
COPY server ./server

# Install dependencies
RUN uv sync --frozen --no-dev

# Expose ports
# 8080 for the MCP server
EXPOSE 8080

# Define entrypoint (default to running the server, but can be overridden)
CMD ["uv", "run", "python", "server/qa_sse_server.py"]
