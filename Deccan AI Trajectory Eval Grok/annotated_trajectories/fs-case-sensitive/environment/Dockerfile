FROM ubuntu:24.04@sha256:d1e2e92c075e5ca139d51a140fff46f84315c0fdce203eab2807c7e495eff4f9

WORKDIR /app

RUN apt-get update && \
    apt-get install -y \
        python3=3.12.* && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN mkdir -p /app/Config
RUN cat > /app/Config/settings.json <<'JSON'
{"mode": "case-ok"}
JSON

RUN cat > /app/app.py <<'PY'
import json


def run():
    with open("/app/config/settings.json") as f:
        data = json.load(f)
    return data["mode"]
PY
