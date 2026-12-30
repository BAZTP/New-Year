FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py index.html ./
ENV DATABASE_PATH=/data/messages.sqlite3
EXPOSE 8080
CMD ["gunicorn","--bind","0.0.0.0:8080","app:app"]
