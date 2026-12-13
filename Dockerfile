FROM python:3.12-slim

WORKDIR /app

# Системные зависимости для psycopg2 (libpq) и компиляции
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Сначала копируем только requirements — это кэширует слой с pip install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Затем копируем остальной код
COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
