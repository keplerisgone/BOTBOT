FROM python:3.11-slim

WORKDIR /app

# 시스템 기본(타임존/인증서)
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates tzdata \
    && rm -rf /var/lib/apt/lists/*

# 앱 복사
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# 런타임 디렉토리
RUN mkdir -p /app/var/chats /app/var/logs

# 비루트 사용자(보안)
RUN useradd -m botuser
USER botuser

CMD ["python", "main.py"]
