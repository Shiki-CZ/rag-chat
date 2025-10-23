# Frontend Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Kopíruj requirements z backendu (máš je jednotné)
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopíruj frontend aplikaci
COPY frontend/ .

# Exponuj port Streamlit
EXPOSE 8501

# Spusť Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
