FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.6 /uv /uvx /bin/
RUN apt-get update && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-eng tesseract-ocr-vie && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace/NVT-Server
ENV UV_LINK_MODE=copy PATH="/workspace/NVT-Server/.venv/bin:$PATH"
COPY NVT-Server/pyproject.toml NVT-Server/uv.lock NVT-Server/README.md ./
COPY NVT-Server/src ./src
COPY NVT-Skd/pyproject.toml NVT-Skd/README.md /workspace/NVT-Skd/
COPY NVT-Skd/src /workspace/NVT-Skd/src
COPY NVT-Core/pyproject.toml NVT-Core/README.md /workspace/NVT-Core/
COPY NVT-Core/src /workspace/NVT-Core/src
COPY NVT-Lib-local/LICENSE NVT-Lib-local/pyproject.toml NVT-Lib-local/README.md /workspace/NVT-Lib-local/
COPY NVT-Lib-local/src /workspace/NVT-Lib-local/src
ARG MINERU_GPU=0
ARG OCR_ENABLE_PADDLE=0
ARG EMBEDDINGS=0
RUN --mount=type=cache,target=/root/.cache/uv \
    set -- --locked --no-dev; \
    if [ "$MINERU_GPU" = 1 ]; then set -- "$@" --extra gpu; fi; \
    if [ "$OCR_ENABLE_PADDLE" = 1 ]; then set -- "$@" --extra paddle; fi; \
    if [ "$EMBEDDINGS" = 1 ]; then set -- "$@" --extra embeddings; fi; \
    uv sync "$@"
CMD ["uvicorn", "nvt_ops.main:app"]
