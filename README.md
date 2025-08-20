# ⚙️ 초경량 디스코드 봇 템플릿 (BotBot Template)

기본적으로는 **기능이 없는 최소 봇**이며, 예시 Cog(`cogs/cog_example.py`)만 포함됩니다.  
원하는 기능은 **직접 Cog를 추가**해 확장하세요.

---

## ✅ 이 템플릿이 제공하는 것
- 최소 실행 구조 (`main.py` + `cogs/cog_example.py`)
- `.env.example` 기반 환경변수 로딩 (토큰 등 민감정보는 직접 입력)
- 로컬/도커 실행 가이드
- (선택) `var/` 경로에 로그/런타임 파일 보관

> ℹ️ 실제 기능은 포함되어 있지 않습니다.  
> 템플릿을 복제한 후 **직접 Cog를 추가**하세요.

---

## 🔧 준비물
- Python 3.11+
- Discord 봇 토큰
- (선택) Docker

`.env.example`을 복사해 `.env`를 만들고 값을 채우세요:
```bash
cp .env.example .env
```

.env 예시:
```
DISCORD_BOT_TOKEN=여기에_디스코드_봇_토큰
```

---

## 로컬 실행 

```
# 1) 가상환경(선택) & 의존성 설치
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2) .env 생성 및 토큰 입력
cp .env.example .env && nano .env

# 3) 실행
python main.py
```

## Docker 실행

```
# 1) 이미지 빌드
docker build -t botbot:latest .

# 2) .env 준비
cp .env.example .env && nano .env

# 3) 컨테이너 실행 (로컬 .env 주입 + var 디렉토리 마운트)
docker run --rm \
  --env-file .env \
  -v "$(pwd)/var:/app/var" \
  botbot:latest
```
