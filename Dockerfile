# 1. Base image
FROM python:3.11-slim

# 2. Pracovní adresář
WORKDIR /app

# 3. Instalace závislostí
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Zkopíruj projekt
COPY . .

# 5. Port pro Streamlit
EXPOSE 8501

# 6. Spusť Streamlit
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
CMD ["streamlit", "run", "frontend/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
