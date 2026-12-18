# Faz 6: Bankacılık mevzuatı sohbet asistanı (API + React arayüzü, CPU).

# --- 1. aşama: React arayüzünü derle -------------------------------------------------------
FROM node:24-slim AS arayuz
WORKDIR /arayuz
COPY arayuz/package.json arayuz/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY arayuz/ ./
RUN npm run build

# --- 2. aşama: Python uygulaması ------------------------------------------------------------
FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONUTF8=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HF_HOME=/home/app/.cache/huggingface \
    TIKTOKEN_CACHE_DIR=/opt/tiktoken

RUN useradd --create-home --uid 1000 app
WORKDIR /app

# torch'un CPU sürümü (CUDA'lı sürüm imajı birkaç GB büyütür)
COPY uygulama/requirements.txt /tmp/requirements.txt
RUN pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu \
 && pip install -r /tmp/requirements.txt \
 && python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"

# Yalnızca uygulamanın okuduğu dosyalar (ölçülen hattın parçaları + dondurulmuş veri)
COPY deneyler/faz3_baseline.py deneyler/faz5_rag.py deneyler/
COPY deneyler/faz4/ara.py deneyler/faz4/
# Hazır chunk vektörleri: yeni bir embedding_onbellek volume'u ilk açılışta bunlarla dolar, kodlama atlanır.
# Chunk dosyası değişirse parmak izi tutmaz ve vektörler yeniden hesaplanır.
COPY deneyler/faz4/onbellek/ deneyler/faz4/onbellek/
COPY teslim_kenan/chunks/chunks_son_hal/chunks_fikra.jsonl teslim_kenan/chunks/chunks_son_hal/
COPY surumler/v1.0/korpus/eren/belgeler.json surumler/v1.0/korpus/eren/
COPY surumler/v1.0/korpus/kenan/belgeler.json surumler/v1.0/korpus/kenan/
COPY uygulama/ uygulama/
COPY --from=arayuz /arayuz/dist arayuz/dist/

# Volume bağlanacak klasörler, app kullanıcısına ait olsun
RUN mkdir -p /app/veri /app/deneyler/faz4/onbellek /home/app/.cache/huggingface \
 && chown -R app:app /app/veri /app/deneyler/faz4/onbellek /home/app/.cache

USER app
EXPOSE 8000

# İlk açılışta embedding modeli (~2,2 GB) indirilir ve 1.684 chunk kodlanır; bu yüzden start-period uzun.
HEALTHCHECK --interval=30s --timeout=5s --start-period=20m --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/saglik', timeout=4)"

CMD ["uvicorn", "uygulama.api:app", "--host", "0.0.0.0", "--port", "8000"]
