FROM python:3-slim

ENV PYTHONUTF8=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY lab/ ./lab/
COPY main.py .

CMD ["python", "main.py"]