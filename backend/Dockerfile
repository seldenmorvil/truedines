FROM python:3.11-slim

WORKDIR /app

COPY app/requirements.txt ./
# RUN apt update && apt install -y sqlite3 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app

# change user inside docker
ARG USER_ID
ARG GROUP_ID
RUN addgroup --gid ${GROUP_ID} appuser && \
    adduser --disabled-password --gecos '' --uid ${USER_ID} --gid ${GROUP_ID} appuser
USER appuser

ENV PYTHONPATH=/app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
