FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    CI=true

RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium chromium-driver ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p screenshots allure-results

CMD ["pytest", "-v", "--alluredir=allure-results"]
