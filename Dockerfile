FROM python:3.12-slim
LABEL org.opencontainers.image.title="henlo_jb" \
      org.opencontainers.image.description="HENlo web server for PlayStation Vita" \
      org.opencontainers.image.source="https://github.com/techroy23/henlo_jb"
ENV PORT=3000 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY server_py3.py index.html favicon.ico watermark.png ./
COPY go/ ./go/
RUN useradd --no-create-home --shell /usr/sbin/nologin henlo \
    && test -f index.html && test -f go/index.html
USER henlo
EXPOSE 3000
CMD ["python3", "/app/server_py3.py"]
