FROM python:3.10-slim

WORKDIR /app

COPY pyproject.toml .
COPY prime_pack ./prime_pack

RUN pip install --no-cache-dir .

ENTRYPOINT ["prime-pack"]