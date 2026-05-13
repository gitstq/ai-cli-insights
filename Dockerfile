# AI CLI Insights Dockerfile
FROM python:3.11-slim

LABEL maintainer="gitstq"
LABEL description="AI CLI Insights - Analyze your AI assistant command line usage patterns"

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY pyproject.toml .
COPY ai_cli_insights/ ./ai_cli_insights/
COPY README.md .
COPY LICENSE .

# Install the package
RUN pip install --no-cache-dir -e .

# Create directory for logs
RUN mkdir -p /root/.claude /root/.gemini /root/.config

# Set entry point
ENTRYPOINT ["aicli"]
CMD ["--help"]
