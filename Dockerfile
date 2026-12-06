FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-docker.txt .

RUN pip install --no-cache-dir -r requirements-docker.txt

COPY . .

EXPOSE 8501

CMD ["sh", "-c", "streamlit run frontend.py --server.address=0.0.0.0 --server.port=8501 & sleep 3 && python -c \"import webbrowser; webbrowser.open('http://localhost:8501')\" && wait"]