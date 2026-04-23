FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
COPY shared/ ./shared/
RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt
COPY . .
CMD ["python", "publisher/main.py"]