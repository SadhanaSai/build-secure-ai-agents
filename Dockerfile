FROM python:3.12-slim

# Don't write .pyc files, and flush logs straight to stdout
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first so this layer is cached between code changes
COPY pyproject.toml .
COPY agent/ agent/
COPY api/ api/
RUN pip install --no-cache-dir .

# Run as a non-root user so a compromised app can't modify the container
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
